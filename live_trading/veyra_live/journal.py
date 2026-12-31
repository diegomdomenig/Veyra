"""The record of everything decided and sent, in one SQLite file. After a restart the state comes from here
and from the broker, never from memory.

Only facts are stored: decisions, lots (one exit of one decision) with the shares they want and until when, orders with
the broker's latest word on them, and which lots an order was for. What a lot holds is computed from the fills each time.
An order may serve lots that enter and lots that leave: a share of it in the lot's own direction enters, one against it leaves.
"""

from __future__ import annotations

import json
import sqlite3
from collections import defaultdict
from collections.abc import Iterable
from contextlib import contextmanager
from dataclasses import dataclass
from datetime import UTC, date, datetime, timedelta
from pathlib import Path

from . import model
from .broker import DEAD, Order, State
from .model import Decision
from .settings import ETFS

STOCK, HEDGE = "stock", "hedge"  # what an order is for
SPLIT, FIX, CROSS = "split", "fix", "cross"  # not orders: shares a split changed, that left without an order of ours, or
# that one trade took over from another inside our book

SCHEMA = """
create table if not exists decisions(
  id text primary key, trade text, symbol text, security_id text, session text, side int, t int,
  entry text, hedge text, inputs text, made_at text, status text, why text, size text);
create table if not exists lots(
  id text primary key, decision text references decisions(id), label text, symbol text, side int,
  hedge text, ratio real, exit_session text, exit_at int, want int, entry text, until text, lim real, worth real,
  closed_at text);
create table if not exists orders(
  id text primary key, session text, purpose text, symbol text, side int, qty int, kind text,
  ref_price real, made_at text, status text, filled int default 0, price real, broker_id text,
  filled_at text, updated_at text, error text, reduce int default 0, lim real, seconds real);
create table if not exists parts(
  order_id text references orders(id), lot text references lots(id), qty int, primary key(order_id, lot));
create index if not exists parts_lot on parts(lot);
create index if not exists orders_status on orders(status);
create index if not exists lots_open on lots(closed_at);
create table if not exists hedges(
  lot text primary key references lots(id), etf text, price real, made_at text);
create table if not exists done(session text, what text, at text, primary key(session, what));
create table if not exists log(at text, level text, what text, detail text);
"""
VERSION = 2  # of these tables: to be raised when one changes
WAITING = "waiting"  # written down, no answer from the broker yet
SETTLED = timedelta(seconds=15)  # after an order has ended, a last fill of it may still be reported


@dataclass(frozen=True)
class Way:
    """What is left of an order of a lot."""

    kind: str  # market / open / close
    qty: int
    made_at: datetime
    order: str = ""


@dataclass(frozen=True)
class Lot:
    id: str
    decision: str
    label: str
    symbol: str
    side: int
    hedge: str  # "": none
    ratio: float  # dollars of hedge for a dollar of stock
    exit_session: date
    exit_at: int | None  # minutes after 09:30 (-5: the opening auction); None: the closing auction
    want: int  # shares it was meant to have
    entry: str  # open / market / close
    until: datetime  # after that it buys no more
    limit: float | None
    worth: float  # dollars of profit expected of it, by which orders are sent first
    bought: int  # shares filled on the way in (whatever the side)
    left: int  # shares still held
    coming: tuple[Way, ...]
    going: tuple[Way, ...]
    price: float | None  # average entry

    @property
    def entering(self) -> int:
        return sum(w.qty for w in self.coming)

    @property
    def leaving(self) -> int:
        return sum(w.qty for w in self.going)


def share_out(total: int, wants: list[int]) -> list[int]:
    """``total`` shares over orders of ``wants`` shares, in proportion, in whole shares. The same input
    always gives the same split."""
    n = sum(wants)
    if not 0 <= total <= n:
        raise ValueError(f"{total} filled of {n}")
    if not n:
        return [0] * len(wants)
    out = [total * w // n for w in wants]
    rest = sorted(range(len(wants)), key=lambda i: (-(total * wants[i] % n), i))
    for i in rest[: total - sum(out)]:
        out[i] += 1
    return out


class Journal:
    def __init__(self, path: Path | str):
        if path != ":memory:":
            Path(path).parent.mkdir(parents=True, exist_ok=True)
        self.db = sqlite3.connect(path, isolation_level=None)
        self.db.row_factory = sqlite3.Row
        self.db.execute("pragma journal_mode=wal")
        self.db.execute("pragma synchronous=full")
        there = self._all("select 1 from sqlite_master where type='table' and name='orders'")
        if there and (v := self._all("pragma user_version")[0][0]) != VERSION:
            self.db.close()
            raise RuntimeError(f"{path} is a journal of version {v}, this program writes {VERSION}: close its positions, move it away")
        if not there:  # else nothing is written: a full disk must not keep us from what is held
            self.db.executescript(SCHEMA + f"pragma user_version={VERSION};")

    def _all(self, q: str, *a) -> list[sqlite3.Row]:
        return self.db.execute(q, a).fetchall()

    @contextmanager
    def together(self):
        """All that is written inside, or nothing."""
        if self.db.in_transaction:
            yield
            return
        self.db.execute("begin immediate")
        try:
            yield
        except BaseException:
            self.db.execute("rollback")
            raise
        self.db.execute("commit")

    def log(self, level: str, what: str, **detail) -> None:
        self.db.execute("insert into log values(?,?,?,?)",
                        (model.now().isoformat(), level, what, json.dumps(detail, default=str)))  # fmt: skip

    # ------------------------------------------------------------------- once a day

    def did(self, session: date, what: str) -> bool:
        return bool(self._all("select 1 from done where session=? and what=?", session.isoformat(), what))

    def do(self, session: date, what: str, at: datetime | None = None) -> None:
        self.db.execute("insert or ignore into done values(?,?,?)",
                        (session.isoformat(), what, (at or model.now()).isoformat()))  # fmt: skip

    def when(self, session: date, what: str) -> datetime | None:
        r = self._all("select at from done where session=? and what=?", session.isoformat(), what)
        return datetime.fromisoformat(r[0]["at"]) if r else None

    # ------------------------------------------------------------------- decisions and lots

    def known(self, decision_id: str) -> bool:
        return bool(self._all("select 1 from decisions where id=?", decision_id))

    def decide(self, d: Decision, status: str, why: str = "", exits: Iterable[date] = (), wants: Iterable[int] = (),
               until: datetime | None = None, worth: Iterable[float] = (), size: dict | None = None) -> None:  # fmt: skip
        """Write a decision down, with its lots when it is to be traded (``exits``, ``wants``, ``worth``: a session, the
        shares and the expected profit per exit). ``size``: how the shares came about."""
        trade = status == "traded"
        with self.together():
            self.db.execute("insert into decisions values(?,?,?,?,?,?,?,?,?,?,?,?,?,?)", (
                d.id, d.trade, d.symbol, d.security_id, d.session.isoformat(), d.side, d.t, d.entry, d.hedge,
                json.dumps(d.inputs, default=str), model.now().isoformat(), status, why, json.dumps(size or {}, default=str)))  # fmt: skip
            for e, day, n, w in zip(d.exits, exits, wants, worth, strict=True) if trade else ():
                if n > 0:
                    self.db.execute("insert into lots values(?,?,?,?,?,?,?,?,?,?,?,?,?,?,null)", (
                        f"{d.id}/{e.label}", d.id, e.label, d.symbol, d.side, d.hedge, d.ratio, day.isoformat(), e.at, n,
                        d.entry, until.astimezone(UTC).isoformat(), d.limit, w))  # fmt: skip

    def give_up(self, lots: Iterable[str]) -> None:
        """These lots buy no more."""
        at = model.now().isoformat()
        self.db.executemany("update lots set until=min(until,?) where id=?", [(at, k) for k in lots])

    def leave_now(self, lot: str, session: date, minute: int) -> None:
        """Its exit is an event, and that has come."""
        self.db.execute("update lots set exit_session=?, exit_at=? where id=?", (session.isoformat(), minute, lot))

    def tidy(self, before: date) -> None:
        """Put aside the lots of earlier sessions that are finished: nothing held, nothing on its way.
        They are not read again, so a round takes the same time after a year as on the first day."""
        live = {x.id for x in self.lots()}
        done = [(model.now().isoformat(), r["id"]) for r in self._all(
            "select l.id from lots l join decisions d on d.id=l.decision where closed_at is null and d.session<?",
            before.isoformat())
            if r["id"] not in live]  # fmt: skip
        if done:
            self.db.executemany("update lots set closed_at=? where id=?", done)

    def lots(self) -> list[Lot]:
        """Every lot with shares held or on their way, or that may still buy."""
        at = model.now()
        n = defaultdict(lambda: dict(bought=0, sold=0, coming=[], going=[], cost=0.0))
        got_: dict[str, tuple[sqlite3.Row, list[sqlite3.Row]]] = {}
        # all parts of an order are needed to share its fills out, so of closed lots too
        for r in self._all(
            "select o.id, o.purpose, o.status, o.filled, o.price, o.kind, o.made_at, o.updated_at, o.ref_price, p.lot, p.qty,"
            " o.side=l.side grows from orders o join parts p on p.order_id=o.id join lots l on l.id=p.lot"
            " where o.id in (select order_id from parts join lots on lots.id=parts.lot"
            " where lots.closed_at is null) order by o.made_at, o.id, p.lot"):  # fmt: skip
            got_.setdefault(r["id"], (r, []))[1].append(r)
        for o, parts in got_.values():
            got = share_out(o["filled"], [p["qty"] for p in parts])
            over = o["status"] == "filled" or (o["status"] in DEAD and not (
                o["status"] != "rejected" and at - datetime.fromisoformat(o["updated_at"]) < SETTLED))  # fmt: skip
            for p, f in zip(parts, got, strict=True):
                x, way = n[p["lot"]], 0 if over else p["qty"] - f
                rest = [Way(o["kind"], way, datetime.fromisoformat(o["made_at"]), o["id"])] if way else []
                if o["purpose"] == SPLIT:  # the dollars paid stay the same
                    x["bought"] += f if p["grows"] else -f
                elif o["purpose"] == FIX:
                    x["sold"] += -f if p["grows"] else f
                elif p["grows"]:
                    x["bought"] += f
                    x["coming"] += rest
                    x["cost"] += f * (o["price"] or o["ref_price"])  # a fill can be reported before its price
                else:
                    x["sold"] += f
                    x["going"] += rest
        out = []
        for r in self._all("select * from lots where closed_at is null order by id"):
            x, until = n[r["id"]], datetime.fromisoformat(r["until"])
            left = x["bought"] - x["sold"]
            if left or x["coming"] or x["going"] or (at < until and x["bought"] < r["want"]):
                out.append(Lot(r["id"], r["decision"], r["label"], r["symbol"], r["side"], r["hedge"], r["ratio"],
                               date.fromisoformat(r["exit_session"]), r["exit_at"], r["want"], r["entry"], until, r["lim"],
                               r["worth"], x["bought"], left, tuple(x["coming"]), tuple(x["going"]),
                               x["cost"] / x["bought"] if x["bought"] else None))  # fmt: skip
        return out

    # ------------------------------------------------------------------- orders

    def order(self, o: Order, session: date, purpose: str, parts: dict[str, int] | None = None) -> bool:
        """Write an order down before it is sent. False: it was written down before."""
        if parts and sum(parts.values()) != o.qty:
            raise ValueError(f"{o.id}: the parts are not {o.qty} shares")
        with self.together():
            c = self.db.execute(
                "insert or ignore into orders(id, session, purpose, symbol, side, qty, kind, ref_price, made_at, status,"
                " reduce, lim) values(?,?,?,?,?,?,?,?,?,?,?,?)",
                (o.id, session.isoformat(), purpose, o.symbol, o.side, o.qty, o.kind, o.price,
                 model.now().isoformat(), WAITING, o.reduce, o.limit))  # fmt: skip
            if not c.rowcount:
                return False
            for lot, q in (parts or {}).items():
                self.db.execute("insert into parts values(?,?,?)", (o.id, lot, q))
        return True

    def heard(self, s: State) -> bool:
        """The broker's latest word on an order of ours. True if it says something new."""
        c = self.db.execute(
            "update orders set status=?, filled=?, price=?, broker_id=?, filled_at=?, updated_at=?"
            " where id=? and (status<>? or filled<>? or price is not ?) and filled<=?",  # an older word is not news
            (s.status, s.filled, s.price, s.broker_id, s.filled_at, model.now().isoformat(), s.id, s.status, s.filled,
             s.price, s.filled))  # fmt: skip
        return c.rowcount > 0

    def took(self, order_id: str, seconds: float) -> None:
        """How long the broker needed to take the order."""
        self.db.execute("update orders set seconds=? where id=?", (round(seconds, 3), order_id))

    def cross(self, id_: str, session: date, symbol: str, buys: dict[str, int], sells: dict[str, int], price: float) -> None:
        """Shares that one trade takes over from another at ``price``: a buy and a sale that the broker never sees."""
        with self.together():
            for side, parts in ((1, buys), (-1, sells)):
                o = Order(f"{id_}{'b' if side > 0 else 's'}", symbol, side, sum(parts.values()), "cross", price)
                if self.order(o, session, CROSS, parts):
                    self.db.execute("update orders set status='filled', filled=qty, price=ref_price where id=?", (o.id,))

    def failed(self, order_id: str, why: str) -> None:
        """The order was refused: it will never trade."""
        self.db.execute("update orders set status='rejected', error=?, updated_at=? where id=?",
                        (why[:500], model.now().isoformat(), order_id))  # fmt: skip

    def _enter(self, id_: str, session: date, purpose: str, symbol: str, extra: int) -> bool:
        """A change of our shares that no order of ours made, as an order that is filled: book and lots
        follow. ``extra``: signed. False: it was entered before."""
        lots = [x for x in self.lots() if x.symbol == symbol and x.left]
        left = [abs(x.left) for x in lots]  # below zero after a fill that was counted twice
        times, rest = divmod(abs(extra), sum(left) or 1)
        parts = {x.id: times * abs(x.left) + r for x, r in zip(lots, share_out(rest, left) if lots else (), strict=True)}
        o = Order(id_, symbol, 1 if extra > 0 else -1, abs(extra))
        with self.together():
            if not self.order(o, session, purpose, {k: v for k, v in parts.items() if v}):
                return False
            self.db.execute("update orders set status='filled', filled=qty where id=?", (id_,))
        return True

    def split(self, day: date, session: date, symbol: str, ratio: float, extra: int) -> bool:
        """A stock split of ``day`` changed what we hold by ``extra`` shares."""
        with self.together():
            if not self._enter(f"split-{day:%Y%m%d}-{symbol}", session, SPLIT, symbol, extra):
                return False
            self.db.execute("update hedges set price=price/? where etf=?", (ratio, symbol))
        return True

    def adopt(self, session: date, real: dict[str, int]) -> tuple[list[str], list[str]]:
        """Follow the broker where it holds less than we believe (closed by hand, by a merger, by
        ``kill --flatten``) and in the ETFs. Returns what was done, and what needs a hand: stock that
        no trade of ours explains is not taken over."""
        done, not_ours = [], []
        for s, ours in sorted({**dict.fromkeys(real, 0), **self.book()}.items()):
            theirs = real.get(s, 0)
            if theirs == ours:
                continue
            if s in ETFS or (abs(theirs) < abs(ours) and theirs * ours >= 0):
                self._enter(f"fix-{model.now():%Y%m%d%H%M%S%f}-{s}", session, FIX, s, theirs - ours)
                done.append(f"{s}: {ours} -> {theirs}")
            else:
                not_ours.append(f"{s}: ours {ours}, the broker's {theirs}")
        return done, not_ours

    def open_orders(self) -> list[sqlite3.Row]:
        q = ",".join("?" * (len(DEAD) + 1))
        return self._all(f"select * from orders where status not in ({q})", "filled", *sorted(DEAD))

    def recent(self, since: datetime) -> list[sqlite3.Row]:
        """Every order made since then, and older ones that are still open."""
        q = ",".join("?" * (len(DEAD) + 1))
        return self._all(f"select * from orders where purpose not in (?,?,?) and (made_at>=? or status not in ({q}))",
                         SPLIT, FIX, CROSS, since.astimezone(UTC).isoformat(), "filled", *sorted(DEAD))  # fmt: skip

    def orders(self, session: date) -> list[sqlite3.Row]:
        return self._all("select * from orders where session=? order by made_at", session.isoformat())

    def failures(self, session: date) -> dict[tuple[str, str], tuple[int, datetime]]:
        """By lot and kind of order: how many of today's orders were refused, and when the last was."""
        return {(r["lot"], r["kind"]): (r["n"], datetime.fromisoformat(r["at"])) for r in self._all(
            "select lot, kind, count(*) n, max(updated_at) at from orders join parts on order_id=id"
            " where session=? and status='rejected' group by lot, kind", session.isoformat())}  # fmt: skip

    def strict(self, order_id: str) -> bool:
        """The trade itself has a limit: that it does not fill is a right result."""
        return bool(self._all("select 1 from parts join lots on lots.id=lot where order_id=? and lim is not null", order_id))

    def decided_at(self, lot: str) -> float | None:
        """The price on which the lot was decided."""
        r = self._all("select size from decisions d join lots l on l.decision=d.id where l.id=?", lot)
        return json.loads(r[0]["size"]).get("price") if r else None

    def parts(self, order_id: str) -> dict[str, int]:
        return {p["lot"]: p["qty"] for p in self._all("select * from parts where order_id=?", order_id)}

    def book(self) -> dict[str, int]:
        """What we should hold, by our own fills."""
        return {r["symbol"]: r["n"] for r in self._all(
            "select symbol, sum(side*filled) n from orders group by symbol having n<>0")}  # fmt: skip

    # ------------------------------------------------------------------- hedges

    def hedge(self, lot: str, etf: str, price: float) -> None:
        """At which price of the ETF a lot was hedged: from then on so many of its shares stand against each share held."""
        self.db.execute("insert or ignore into hedges values(?,?,?,?)", (lot, etf, price, model.now().isoformat()))

    def hedges(self) -> dict[str, float]:
        """That price, by lot, of the lots that are open."""
        return {r["lot"]: r["price"] for r in self._all(
            "select lot, price from hedges join lots on lots.id=lot where closed_at is null")}  # fmt: skip
