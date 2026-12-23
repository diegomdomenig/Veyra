"""The loop: once every few seconds, look at the time and the state and do what is due.

Nothing is remembered between two rounds except in the journal, so a restart at any minute goes on where
the last round stopped. Every step may run twice without harm: an order's id follows from what it is for,
and the journal and the broker both take an id once.
"""

from __future__ import annotations

import logging
import math
from collections import defaultdict
from collections.abc import Callable, Iterable
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, time, timedelta
from typing import Protocol

from . import decide
from .broker import CLOSE, MARKET, OPEN, Asset, Broker, Order, Rejected, State
from .guard import Refused
from .journal import HEDGE, IN, OUT, WAITING, Journal, Lot
from .model import Decision, InsiderBuy, Norm
from .settings import ETFS, KILL, NY, SIZING, TIMES, Sizing

log = logging.getLogger(__name__)

FEED_AGE = timedelta(minutes=3)  # filings older than this: no new trades
PRICE_AGE = timedelta(minutes=5)  # SPY's last price, as a sign that prices arrive
PATIENCE = 10  # minutes after which an event of the session is too old to trade
RESEND = timedelta(minutes=3)  # an entry that never reached the broker is given up after this
AT_ONCE = 8  # orders sent at the same time
ASSETS_AGE = timedelta(hours=1)  # what can be shorted is asked again after this
NOTHING = Asset("", False, False)
SMALL = 500.0  # dollars of hedge not worth an order
MARGIN = 0.98  # of the room under a limit is used, so that a price move does not break it
GIVE_UP = time(9, 27)  # until then a failed pre-market request is repeated
WRONG_GAP = -0.25  # 2012-2021 had none below -0.15: a spinoff's first day or a split the norms missed
REPEAT = timedelta(minutes=5)  # the same alert is not repeated within this


class Feed(Protocol):
    def poll(self) -> None: ...
    def events(self, since: datetime) -> list[InsiderBuy]: ...  # accepted after ``since``
    @property
    def fresh_at(self) -> datetime | None: ...  # when it last knew everything


class Prices(Protocol):
    """A name whose request failed is missing; one without a trade has a NaN price."""

    def premarket_last(self, symbols: list[str], session: date) -> dict[str, tuple[float, datetime]]: ...
    def latest(self, symbols: list[str]) -> dict[str, tuple[float, datetime]]: ...
    def recent_volume(self, symbol: str, at: datetime) -> float: ...  # shares a minute lately


def window(previous: date) -> datetime:
    """Filings accepted after this belong to the session that follows ``previous``: an item counts one
    minute after its acceptance, and the day is over at 16:00."""
    return datetime(previous.year, previous.month, previous.day, 15, 59, tzinfo=NY)


def split(n: int, shares: list[float]) -> list[int]:
    """``n`` shares in the proportions ``shares``, whole, the first ones getting what is left."""
    out = [math.floor(n * s / sum(shares)) for s in shares]
    for i in range(n - sum(out)):
        out[i] += 1
    return out


class Engine:
    def __init__(self, broker: Broker, journal: Journal, feed: Feed, prices: Prices, norms: dict[str, Norm],
                 names: dict[str, list[Norm]],
                 session: date, sessions: dict[date, datetime], alert: Callable[[str], None],
                 sizing: Sizing = SIZING, splits: Iterable[tuple[date, str, float]] = ()):  # fmt: skip
        """``splits``: day, symbol and new shares per old one, of the stock splits since the oldest lot."""
        self.b, self.j, self.feed, self.px, self.alert, self.size = broker, journal, feed, prices, alert, sizing
        self.session, self.close = session, sessions[session]
        self.days = sorted(sessions)
        i = self.days.index(session)
        prev = self.days[i - 1]
        self.since = window(prev)
        self.early = self.close.time() < datetime(2000, 1, 1, 16).time()
        self.etf = {s: n for n in norms.values() if (s := n.symbol) in ETFS}
        self.names = names  # by issuer CIK; a company can have several
        self.norm = {n.symbol: n for n in norms.values()}
        self.splits = list(splits)
        self.off = 0  # rounds in a row in which the broker held something else than our book
        self.halted = ""  # why no new trades are opened
        self.tag = f"{session:%Y%m%d}"
        self.at = self.since  # the time of the round
        self._said: dict[str, datetime] = {}
        self.j.tidy(session)
        self._pool = ThreadPoolExecutor(AT_ONCE, "orders")
        self._assets: dict[str, Asset] = {}
        self._assets_at: datetime | None = None

    # ------------------------------------------------------------------- the round

    def step(self, at: datetime) -> None:
        """One round at time ``at``. A step that fails is reported and does not stop the others."""
        at = at.astimezone(NY)
        t = (at - datetime(at.year, at.month, at.day, 9, 30, tzinfo=NY)).total_seconds() / 60
        clock, self.at = at.time(), at
        go = not KILL.exists()
        if not go:
            self.say("the kill switch is on: watching only")
        for name, due, do in (
            ("orders", True, self.hear),
            ("filings", at < self.close, lambda _: self.feed.poll()),
            ("tradable stocks", go, self.look_up),
            ("reconcile", True, self.reconcile),
            ("opening", go and TIMES.decide_open <= clock and t < 0 and not self.early, self.opening),
            ("opening fallback", go and t >= 1 and at < self.close, self.after_open),
            ("session events", go and 5 <= t <= decide.LAST_DAY + PATIENCE and not self.early, self.day),
            ("late exits", go and t >= 5 and at < self.close, self.late_exits),
            ("closing", go and self._closing_time(at) and at < self.close, self.closing),
            ("hedges", go and t >= 1 and at < self.close, self.hedge),
        ):
            if not due:
                continue
            try:
                do(at)
            except Exception as e:  # noqa: BLE001 - the rest of the round must still run
                log.exception("%s", name)
                self.say(f"{name} failed: {type(e).__name__}: {e}", name)

    def _closing_time(self, at: datetime) -> bool:
        if self.early:  # no closing auction orders on such a day: out at the market
            return at >= self.close - timedelta(minutes=10)
        return at.time() >= TIMES.send_close

    def say(self, text: str, key: str = "") -> None:
        """Alert, but the same thing (``key``) only every few minutes."""
        key = key or text
        if key in self._said and self.at - self._said[key] < REPEAT:
            return
        self._said[key] = self.at
        self.j.log("alert", text)
        self.alert(text)

    # ------------------------------------------------------------------- orders

    def look_up(self, at: datetime) -> None:
        """The list of what can be traded and shorted, asked for before it is needed."""
        if self._assets_at is None or at - self._assets_at > ASSETS_AGE:
            self._assets, self._assets_at = self.b.assets(), at

    def send(self, orders: list[tuple[Order, str, dict[str, int]]]) -> None:
        """Write all orders down, then send them side by side. (order, what it is for, shares by lot)"""
        new = [o for o, purpose, parts in orders
               if self.j.order(o, self.session, purpose, {k: v for k, v in parts.items() if v})]  # fmt: skip
        self._submit(new)

    def _submit(self, orders: list[Order]) -> None:
        def one(o: Order) -> State | Exception:
            try:
                return self.b.submit(o)
            except Exception as e:  # noqa: BLE001 - told apart below, in the journal's thread
                return e

        for o, r in zip(orders, self._pool.map(one, orders), strict=True):
            if isinstance(r, State):
                self.j.heard(r)
                self.j.log("info", "sent", id=o.id, symbol=o.symbol, side=o.side, qty=o.qty, kind=o.kind)
            elif isinstance(r, Rejected | Refused):
                self.j.failed(o.id, f"{type(r).__name__}: {r}")
                self.say(f"order {o.id} not placed: {r}")
            else:  # Unsent, Unknown or a surprise: stays "waiting", and ``hear`` settles it
                self.say(f"no answer for order {o.id}: {type(r).__name__}: {r}")

    def hear(self, at: datetime) -> None:
        """The broker's latest word on every order of ours that is not over."""
        mine = self.j.open_orders()
        if not mine:
            return
        first = min(datetime.fromisoformat(r["made_at"]) for r in mine) - timedelta(minutes=5)
        got, again = {s.id: s for s in self.b.orders(first)}, []
        for r in mine:
            s = got.get(r["id"]) or (self.b.find(r["id"]) if r["status"] == WAITING else None)
            if s:
                if self.j.heard(s) and s.over:
                    self.j.log("info", "over", id=s.id, status=s.status, filled=s.filled, price=s.price)
                    if s.filled < s.qty:
                        self.say(f"{s.id}: {s.status} with {s.filled} of {s.qty} shares filled")
            elif r["status"] == WAITING:  # it never got there
                o = Order(r["id"], r["symbol"], r["side"], r["qty"], r["kind"], r["ref_price"])
                age = at - datetime.fromisoformat(r["made_at"])
                late = {OPEN: at.time() > TIMES.last_open_order, CLOSE: at.time() > TIMES.last_close_order,
                        MARKET: r["purpose"] == IN and age > RESEND}[o.kind]  # fmt: skip
                if late:
                    self.j.failed(o.id, "never reached the broker")
                    self.say(f"{o.id} never reached the broker")
                else:
                    again.append(o)
            else:
                self.say(f"the broker does not list our order {r['id']}")
        self._submit(again)

    def reconcile(self, at: datetime) -> None:
        """Do the broker's positions equal our fills? Twice wrong in a row stops new trades."""
        book, real = self.j.book(), {s: p.qty for s, p in self.b.positions().items()}
        bad = {s: (book.get(s, 0), real.get(s, 0)) for s in {*book, *real} if book.get(s, 0) != real.get(s, 0)}
        for day, s, ratio in self.splits:
            if s in bad and bad[s][0] and abs(bad[s][1] - bad[s][0] * ratio) <= 2:  # fractions are paid out
                ours, theirs = bad[s]
                if self.j.split(day, self.session, s, ratio, theirs - ours):
                    self.say(f"{s} split {ratio:g} for 1: {ours} shares are {theirs} now")
                    del bad[s]
        self.off = self.off + 1 if bad else 0
        if self.off == 2:
            self.halted = "positions differ from our book"
            self.say(f"positions differ (ours, broker's): {bad}; no new trades")
        elif not bad and self.halted == "positions differ from our book":
            self.halted = ""
            self.say("positions agree again")

    # ------------------------------------------------------------------- new trades

    def trouble(self, at: datetime) -> str:
        """Why no new trade may be opened now ("" if none)."""
        if self.halted:
            return self.halted
        f = self.feed.fresh_at
        if f is None or at - f > FEED_AGE:
            return f"filings are stale (last complete at {f})"
        spy = self.px.latest(["SPY"]).get("SPY")
        if spy is None or at - spy[1] > PRICE_AGE:
            return f"prices are stale (SPY at {spy and spy[1]})"
        return ""

    def opening(self, at: datetime) -> None:
        """09:25: decide everything for the opening auction, once."""
        if self.j.did(self.session, "opening"):
            return
        why, late = self.trouble(at), at.time() > TIMES.last_open_order
        if late:
            why = why or "too late for the opening auction"
            self.say(f"no opening trades: {why}")
        elif why:
            return self.say(f"opening trades wait: {why}", "opening waits")
        ev = self.feed.events(self.since)
        cik = {e.issuer_cik for e in ev if e.value >= decide.LEAST}
        want = [n.symbol for c in cik for n in self.names.get(c, ()) if n.member]
        last = self.px.premarket_last([*want, *ETFS], self.session) if want else {}
        if lost := {*want, *(ETFS if want else ())} - set(last):  # not the same as "no trade": ask again
            if at.time() < GIVE_UP:
                return self.say(f"no answer on pre-market prices of {sorted(lost)}: asking again", "pre-market")
            self.say(f"left out, their pre-market price is unknown: {sorted(lost)}")
        ds = decide.insider_open(self.session, ev, self.names, self.etf, {s: p for s, (p, _) in last.items()})
        ds = [d for d in ds if not lost & {d.symbol, self.norm[d.symbol].sector or "SPY"}]
        for d in [d for d in ds if d.inputs["gap"] < WRONG_GAP]:
            self.j.decide(d, "skipped", "reference price looks wrong")
            self.say(f"{d.id} skipped: a gap of {d.inputs['gap']:.0%} looks like a wrong reference price")
        ds = [d for d in ds if not d.inputs["gap"] < WRONG_GAP]
        if late:  # written down all the same
            for d in ds:
                self.j.decide(d, "missed", why)
            return self.j.do(self.session, "opening")
        now_px = self.px.latest([d.symbol for d in ds]) if ds else {}
        price = {}
        for d in ds:
            seen = (last[d.symbol][0], now_px.get(d.symbol, (math.nan,))[0], self.norm[d.symbol].ref)
            price[d.symbol] = next(p for p in seen if math.isfinite(p))
        cap = {d.symbol: self.size.auction_share * self.norm[d.symbol].open_vol20 for d in ds}
        self.enter(ds, price, cap, OPEN)
        self.j.do(self.session, "opening")

    def after_open(self, at: datetime) -> None:
        """An opening order the broker refused is bought at the market instead, once."""
        if self.j.did(self.session, "fallback"):
            return
        self.send([
            (Order(o["id"] + "-mkt", o["symbol"], o["side"], o["qty"], MARKET, o["ref_price"]), IN, self.j.parts(o["id"]))
            for o in self.j.orders(self.session)
            if o["kind"] == OPEN and o["purpose"] == IN and (o["error"] or "").startswith("Rejected")
        ])  # fmt: skip
        self.j.do(self.session, "fallback")

    def day(self, at: datetime) -> None:
        """Events of the session, each at its minute."""
        t = (at - datetime(at.year, at.month, at.day, 9, 30, tzinfo=NY)).total_seconds() / 60
        ds = decide.insider_day(self.session, self.feed.events(self.since), self.names)
        ds = [d for d in ds if d.t <= t and not self.j.known(d.id)]
        for d in [d for d in ds if t - d.t > PATIENCE]:
            self.j.decide(d, "missed", f"seen {t - d.t:.0f} minutes late")
            self.say(f"{d.id} missed: seen {t - d.t:.0f} minutes late")
        ds = [d for d in ds if t - d.t <= PATIENCE]
        if not ds:
            return
        if why := self.trouble(at):
            return self.say(f"{len(ds)} trades wait: {why}", "day waits")
        got = self.px.latest([d.symbol for d in ds])
        price = {d.symbol: got.get(d.symbol, (math.nan,))[0] for d in ds}
        cap = {d.symbol: self.size.minute_share * 3 * self.px.recent_volume(d.symbol, at) for d in ds}
        self.enter(ds, price, cap, MARKET)

    def enter(self, ds: list[Decision], price: dict[str, float], cap: dict[str, float], kind: str) -> None:
        """Size the decisions of one moment and send one order per name. ``cap``: shares."""
        held: dict[tuple[str, int], float] = defaultdict(float)
        for x in self.j.lots():
            p = max(x.price or 0.0, price.get(x.symbol) or 0.0) or self.norm[x.symbol].ref
            held[x.symbol, x.side] += (x.left + x.entering) * p
        want: dict[str, float] = {}
        for d in ds:
            room = MARGIN * self.size.name - held[d.symbol, d.side] - sum(
                want[q.id] for q in ds if q.id in want and (q.symbol, q.side) == (d.symbol, d.side))  # fmt: skip
            want[d.id] = min(self.size.unit, max(room, 0.0))
        total = sum(want.values())
        f = min(1.0, max(MARGIN * self.size.book - sum(held.values()), 0.0) / total) if total else 0.0
        batch: dict[tuple[str, int], dict[str, int]] = defaultdict(dict)
        for d in ds:
            p, c = price[d.symbol], cap[d.symbol]
            why, a = "", self._assets.get(d.symbol, NOTHING)
            if not a.tradable or (d.side < 0 and not a.shortable):
                why = "not easy to borrow" if a.tradable else "not tradable"
            elif not (math.isfinite(p) and p > 0):
                why = "no price"
            elif not math.isfinite(c):
                why = "normal volume unknown"
            elif any(s == d.symbol and k != d.side for s, k in batch) or held[d.symbol, -d.side]:
                why = "opposite position"  # the news trades will need more than this
            n = 0 if why else math.floor(min(want[d.id] * f / p, c))
            if n < 1:
                self.j.decide(d, "skipped", why or f"no room or volume (${want[d.id] * f:,.0f}, {c:,.0f} shares)")
                continue
            i = self.days.index(self.session)
            self.j.decide(d, "traded", "", [self.days[i + e.days] for e in d.exits])
            for e, q in zip(d.exits, split(n, [e.share for e in d.exits]), strict=True):
                batch[d.symbol, d.side][f"{d.id}/{e.label}"] = q
        t = "open" if kind == OPEN else f"t{max((d.t for d in ds), default=0)}"
        self.send([
            (Order(f"{self.tag}-{t}-{s}", s, side, sum(parts.values()), kind, price[s]), IN, parts)
            for (s, side), parts in batch.items()
        ])  # fmt: skip

    # ------------------------------------------------------------------- hedges

    def hedge(self, at: datetime, kind: str = MARKET) -> None:
        """Equal dollars the other way for every lot held; one order per ETF, at most once a minute."""
        have, lots = self.j.hedges(), {x.id: x for x in self.j.lots()}
        gap = {}
        for x in lots.values():
            h = have.get(x.id)
            usd = x.bought * (x.price or 0.0)
            done = abs(h["qty"]) * h["price"] if h else 0.0
            if x.left and not self.j.released(x.id) and usd - done > 1.0:
                gap[x.id] = usd
        target: dict[str, float] = defaultdict(float)
        etfs = {lots[k].hedge for k in gap} | {h["etf"] for h in have.values()}
        book, way = self.j.book(), defaultdict(int)
        for o in self.j.open_orders():
            way[o["symbol"]] += o["side"] * (o["qty"] - o["filled"])
        etfs |= {s for s in book if s in ETFS}
        if not etfs:
            return
        px = {s: p for s, (p, _) in self.px.latest(sorted(etfs)).items()}
        for k, usd in gap.items():
            x = lots[k]
            if p := px.get(x.hedge):
                self.j.hedge(k, x.hedge, -x.side * usd / p, p)
        for h in self.j.hedges().values():
            target[h["etf"]] += h["qty"]
        out = []
        for s in sorted(etfs):
            goal, now_ = round(target[s]), book.get(s, 0)
            if way[s] and kind == MARKET:
                continue  # wait for what is on its way
            n = goal - now_ - way[s]
            if now_ * goal < 0:
                n = -now_  # through zero in two orders
            if not n or s not in px or (goal and abs(n) * px[s] < SMALL):
                continue
            t = "close" if kind == CLOSE else f"{at:%H%M}"
            out.append((Order(f"{self.tag}-hedge{t}-{s}", s, 1 if n > 0 else -1, abs(n), kind, px[s]), HEDGE, {}))
        self.send(out)

    # ------------------------------------------------------------------- exits

    def _due(self) -> list[Lot]:
        return [x for x in self.j.lots() if x.exit_session <= self.session]

    def exit(self, lots: list[Lot], kind: str, tag: str) -> None:
        by: dict[tuple[str, int], dict[str, int]] = defaultdict(dict)
        for x in lots:
            if x.left - x.leaving > 0:
                by[x.symbol, -x.side][x.id] = x.left - x.leaving
        if not by:
            return
        px, out = self.px.latest(sorted({s for s, _ in by})), []
        for (s, side), parts in by.items():
            p = px.get(s, (self.norm[s].ref if s in self.norm else 1.0,))[0]
            k = f"{self.tag}-{tag}-{s}-"
            n, last = self.j.tries(k)  # a refused exit is tried again under a new number, a minute later
            if last and self.at - last < timedelta(minutes=1):
                continue
            out.append((Order(f"{k}{n}", s, side, sum(parts.values()), kind, p), OUT, parts))
        self.send(out)

    def closing(self, at: datetime) -> None:
        """What leaves today goes into the closing auction with its hedges; once that is shut, or refuses,
        to the market."""
        due = self._due()
        for o in self.j.open_orders():  # nothing may still come in against what goes out
            if o["purpose"] == IN and o["kind"] == MARKET:
                self.b.cancel(self.b.find(o["id"]))
        auction = not self.early and at.time() <= TIMES.last_close_order
        if auction and not self.j.did(self.session, "closing"):
            self.exit(due, CLOSE, "close")
            for x in due:
                self.j.release(x.id)
            self.hedge(at, CLOSE)
            self.j.do(self.session, "closing")
            return
        if not auction:
            for x in due:
                self.j.release(x.id)
        self.exit(due, MARKET, "closemkt")

    def late_exits(self, at: datetime) -> None:
        """Positions that should have left on an earlier session."""
        old = [x for x in self.j.lots() if x.exit_session < self.session and x.left > x.leaving]
        if old:
            self.say(f"{len(old)} positions should have been closed before today: closing them now", "late exits")
            for x in old:
                self.j.release(x.id)
            self.exit(old, MARKET, "late")
