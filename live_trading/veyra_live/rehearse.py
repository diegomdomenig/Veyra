"""Whole past sessions through the real loop, guard and journal: an offline check of the machinery.

``python -m veyra_live.rehearse --from 2020-03-02 --sessions 5 [--news] [--chaos 0.05] [--seed 1]`` runs sessions of
2012-2021 with their real filings and minute prices and the simulated broker. ``--chaos``: the share of
requests that go wrong (answers lost before or after the order arrived, refusals, failed reads, partial
fills), the program is restarted at random moments, prices stop for up to half an hour, and once in a few
sessions the program is off for hours. Market orders always fill some seconds late. After each session it
checks that

- every decision of the rules is in the journal, once, and nothing else is (unless it was off at the end);
- the broker's positions equal our fills, and our fills equal the lots;
- what was due to leave has left (in chaos: by the end of the next session that the program sees through),
  and no position is larger than its limit;
- the ETFs held stand against the stocks held.

Profits are neither computed nor shown. Exit code 1 if a check fails.
"""

from __future__ import annotations

import argparse
import logging
import math
import random
import sys
import tempfile
import time
from collections import Counter, defaultdict
from dataclasses import replace
from datetime import UTC, date, datetime, timedelta
from datetime import time as time_
from pathlib import Path

import numpy as np
import polars as pl

from . import decide, engine, guard, model, replay
from . import decide_news as DN
from .broker import CLOSE, MARKET, Asset, BrokerError, Order, Rejected, State, Unknown, Unsent
from .desk import Desk
from .engine import Engine
from .guard import Guard
from .journal import Journal
from .settings import ETFS, LIMITS, NY
from .sim import Sim


class Recorder:
    """Stands in for ``decide`` while ``replay`` prepares a year, and keeps what it would be given."""

    def __init__(self) -> None:
        self.days: dict[date, tuple] = {}

    def insider_open(self, s, events, names, etf, last):
        self.days[s] = (events, names, etf)
        return ()

    def insider_day(self, *a):
        return ()


class News:
    """The news and market answers of a session for ``desk.Desk``, as they would come in live."""

    def __init__(self, day: Day, events: list, clock) -> None:
        self.day, self.events_, self.clock = day, events, clock

    @property
    def fresh_at(self) -> datetime:
        return self.clock()

    def events(self, since=None):
        return [e for e in self.events_ if e.at <= self.clock() - timedelta(seconds=5) and (not since or e.at > since)]

    def revised(self):
        return set()

    def _ask(self, what: str, keys):
        self.day._up()
        return {k: self.day.y.answer(self.day.s, DN.Need(what, *(k if isinstance(k, tuple) else (self._id(k),))))
                for k in keys if self.day.rng.random() >= self.day.chaos}  # fmt: skip

    def _id(self, symbol: str) -> str:
        return self.day.etf_id.get(symbol, symbol)  # the id stands in for the symbol of a stock

    def last(self, symbols):
        return self._ask("last", symbols)

    def dollars(self, keys):
        return self._ask("dollars", keys)

    def opened(self, symbols):
        x = self._ask("opened", symbols)
        return {k: v if v.t <= self.day.minute() else DN.Opened() for k, v in x.items()}

    def openings(self):
        n = [x.symbol for x in self.day.norms.values() if x.member and 0 <= x.rank < DN.LARGE]
        return self.opened([*n, *self.day.etf_id])

    def before(self, symbols, minute):
        return self._ask("price", symbols)

    def low(self, symbols, minute):
        d = self.day
        d._up()
        x = {s: d.y.m.low[d.y.d[d.s], d.y._j[s], :minute] for s in symbols}
        return {s: float(np.nanmin(v)) if np.isfinite(v).any() else math.nan for s, v in x.items()}


def program(sim: Sim, j: Journal, day: Day, cal: dict, clock, said: list, news: tuple | None) -> Engine:
    """A fresh start: nothing but the journal survives."""
    desk = None
    if news:
        ev, _, back, _ = news
        n = News(day, ev, clock)
        desk = Desk(n, n, day.norms, {t: replace(x, symbol=t, ticker=t) for t, x in day.etf.items()}, back)
    limits = replace(LIMITS, orders_per_minute=10**6)  # the guard counts real minutes
    return Engine(Guard(sim, limits, fresh=0.0), j, day, day, day.norms, day.names, day.s, cal, said.append,
                  desk=desk)  # fmt: skip


class Flaky(Sim):
    """The simulated broker on a bad day."""

    chaos, rng = 0.0, random.Random(0)

    def _bad(self) -> bool:
        return self.rng.random() < self.chaos

    def _read(self) -> None:
        if self._bad() and self._bad():  # the real client tries three times
            raise BrokerError("no answer")

    def submit(self, order: Order) -> State:
        if order.id not in self.all and self._bad():
            how = self.rng.randrange(4)
            if how == 0:
                raise Rejected("refused by chance")
            if how == 1:
                raise Unsent("lost on the way there")
            s = super().submit(order)
            raise (Unknown if how == 2 else Unsent)(f"lost on the way back ({s.status})")
        return super().submit(order)

    def _trade(self) -> None:
        at = self._clock()
        wait = {k: s for k, s in self.all.items() if not s.over and s.kind == MARKET
                and (at - datetime.fromisoformat(s.submitted)).total_seconds() < 1 + int(k.encode().hex(), 16) % 9}  # fmt: skip
        for k in wait:
            del self.all[k]
        before = {k: s for k, s in self.all.items() if not s.over}
        super()._trade()
        self.all.update(wait)
        for k, old in before.items():
            s = self.all[k]
            if s.over and s.filled == s.qty and self._bad():
                n = self.rng.randrange(old.filled, s.qty + 1)  # the rest later, or never in an auction
                self.held[s.symbol] = self.held.get(s.symbol, 0) - s.side * (s.qty - n)
                end = "partially_filled" if s.kind == MARKET else "canceled"
                self.all[k] = replace(s, filled=n, status=end if n < s.qty else "filled")

    def positions(self):
        self._read()
        return super().positions()

    def orders(self, after):
        self._read()
        return super().orders(after)

    def account(self):
        self._read()
        return super().account()


class Day:
    """One session's filings and prices, as the loop asks for them."""

    chaos, rng = 0.0, random.Random(0)

    def __init__(self, y: replay.Year, s: date, given: tuple, clock) -> None:
        self.events_, self.names, self.etf = given
        self.names = dict(self.names)
        self.y, self.s, self.clock, i = y, s, clock, y.d[s]
        self.norms = {n.security_id: n for v in self.names.values() for n in v}
        self.norms |= {n.symbol: replace(n, symbol=t, ticker=t) for t, n in self.etf.items()}
        self.etf_id = {t: n.security_id for t, n in self.etf.items()}
        px = np.array(y.m.px[i])
        for k in range(1, px.shape[1]):
            px[:, k] = np.where(np.isfinite(px[:, k]), px[:, k], px[:, k - 1])
        self.out: tuple[datetime, datetime] | None = None  # no prices between these
        self.told: dict[str, float] = {}  # volumes a minute, as last answered
        self.px, self.vol = px, np.nan_to_num(np.array(y.m.volume[i]))

    def minute(self) -> int:
        at = self.clock().astimezone(NY)
        return at.hour * 60 + at.minute - 570

    def price(self, symbol: str) -> float:
        """Of the last minute that is over; before the first trade, the previous close."""
        k = self.minute() - 1
        p = self.px[self.y._j[self.etf_id.get(symbol, symbol)], min(k, 389)] if k >= 0 else math.nan
        if math.isfinite(p):
            return float(p)
        return next(n.ref for n in self.norms.values() if n.symbol == symbol)

    def poll(self) -> None: ...

    @property
    def fresh_at(self) -> datetime:
        return self.clock()

    def events(self, since: datetime):
        late = timedelta(seconds=40)  # what EDGAR and our reader need
        return [e for e in self.events_ if since < e.accepted <= self.clock() - late]

    def _up(self) -> None:
        if self.out and self.out[0] <= self.clock() <= self.out[1]:
            raise ConnectionError("no prices")

    def premarket_last(self, symbols, session):
        self._up()
        x = self.y.premarket(session, [n for n in self.norms.values() if n.symbol in set(symbols)])
        return {s: (x.get(s, math.nan), self.clock()) for s in symbols}

    def latest(self, symbols):
        self._up()
        return {s: (self.price(s), self.clock()) for s in symbols}

    def recent_volume(self, symbol, at):
        self._up()
        k = min(self.minute(), 390)
        v = self.vol[self.y._j[symbol], max(k - 30, 0) : k]
        self.told[symbol] = float(v.sum()) / max(v.size, 1)
        return self.told[symbol]


def bare(j: Journal, day: Day) -> set[str]:
    """ETFs whose shares are far from the stock they stand against, counted from the shares alone."""
    usd, gross = defaultdict(float), defaultdict(float)
    for x in j.lots():
        usd[x.hedge] += x.side * x.left * (x.price or 0.0)
        gross[x.hedge] += x.left * (x.price or 0.0)
    book = {k: v for k, v in j.book().items() if k in ETFS}
    return {k for k in {*usd, *book} if abs(usd[k] + book.get(k, 0) * day.price(k)) > 0.1 * gross[k] + 3_000}


def trades(j: Journal, s: date, day: Day, want: dict[str, int], close: datetime, calm: bool) -> list[str]:
    """What is wrong with the session's orders against the decisions (``want``: their sides) and the rules."""
    out, empty, n = [], [], 0
    parts = defaultdict(list)
    for r in j._all("select p.order_id, p.lot, p.qty, l.decision, l.exit_session, l.exit_at from parts p join lots l on l.id=p.lot"):
        parts[r["order_id"]].append(r)
    got: dict[str, list] = defaultdict(list)
    left: dict[str, datetime] = {}
    for o in j.orders(s):
        at = datetime.fromisoformat(o["made_at"]).astimezone(NY)
        for r in parts[o["id"]]:
            if o["purpose"] == "in":
                got[r["decision"]].append((o, r["qty"]))
            elif o["purpose"] == "out":
                left.setdefault(r["lot"], at)
                if r["exit_session"] > s.isoformat():
                    out.append(f"{r['lot']} left before its day")
                elif r["exit_session"] == s.isoformat():
                    due = close - timedelta(minutes=20)
                    if r["exit_at"] is not None:
                        due = at.replace(hour=9, minute=30, second=0, microsecond=0) + timedelta(minutes=r["exit_at"])
                    if at < due - timedelta(seconds=1):
                        out.append(f"{r['lot']} left at {at:%H:%M}, due at {due:%H:%M}")
    ds = [r for r in j._all("select * from decisions where session=?", s.isoformat())]
    traded = [r for r in ds if r["status"] == "traded"]
    symbols = Counter(r["symbol"] for r in traded)
    for d in ds:
        if d["id"] in want and d["side"] != want[d["id"]]:
            out.append(f"{d['id']} has the wrong side")
    for d in traded:
        n += 1
        x = got[d["id"]]
        if any(o["side"] != want.get(d["id"], d["side"]) for o, _ in x):
            out.append(f"{d['id']}: an order on the wrong side")
        if not any(o["filled"] for o, _ in x):
            empty.append(d["id"])
            continue
        first = x[0][0]["id"]
        q, p_ = sum(k for o, k in x if o["id"] == first), x[0][0]["ref_price"]
        cap = 0.05 * day.norms[d["symbol"]].open_vol20 if d["entry"] == "open" else 0.3 * day.told.get(d["symbol"], 0.0)
        if symbols[d["symbol"]] == 1 and len(traded) < 30 and q < 0.85 * min(math.floor(25_000 / p_), cap) - 1:
            out.append(f"{d['id']}: only {q} shares at ${p_:.2f}, up to {cap:,.0f} were possible")
        if q * p_ > 25_500:
            out.append(f"{d['id']}: ${q * p_:,.0f}")
    if len(empty) > (0 if calm else 2 + 0.5 * n):
        out.append(f"{len(empty)} of {n} trades have no shares: {empty[:5]}")
    if calm:
        for r in j._all("select l.id, l.exit_at from lots l join decisions d on d.id=l.decision where d.session=?"
                        " and l.exit_at is not null", s.isoformat()):  # fmt: skip
            due = datetime(s.year, s.month, s.day, 9, 30, tzinfo=NY) + timedelta(minutes=r["exit_at"])
            if r["id"] not in left or left[r["id"]] > due + timedelta(minutes=2):
                out.append(f"{r['id']} left at {left.get(r['id'])}, due at {due:%H:%M}")
    return out


def moments(s: date, rng: random.Random):
    """Close steps where the day is busy."""
    at, end = datetime(s.year, s.month, s.day, 9, 20, tzinfo=NY), datetime(s.year, s.month, s.day, 16, 6, tzinfo=NY)
    while at < end:
        yield at
        m = at.hour * 60 + at.minute
        busy = 564 <= m <= 580 or 938 <= m <= 962
        at += timedelta(seconds=rng.uniform(5, 15) if busy else rng.uniform(30, 60))


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--from", dest="first", type=date.fromisoformat, required=True)
    p.add_argument("--sessions", type=int, default=5)
    p.add_argument("--news", action="store_true", help="with EV122, EV39, EV12 and LL58")
    p.add_argument("--chaos", type=float, default=0.0)
    p.add_argument("--seed", type=int, default=1)
    a = p.parse_args()
    logging.disable(logging.CRITICAL)
    sys.stdout.reconfigure(line_buffering=True)
    all_days = replay.sessions()
    i = all_days.index(a.first)
    todo = all_days[i : i + a.sessions]
    if {d.year for d in todo} != {a.first.year} or not replay.FIRST <= a.first.year <= replay.LAST:
        p.error("sessions of one year of 2012-2021")
    y, rec = replay.Year(a.first.year), Recorder()
    replay.decide, real = rec, replay.decide
    try:
        list(replay.insider(y))
    finally:
        replay.decide = real
    told: dict[date, tuple] = {}  # events, norms and expected decisions of the news trades

    def settle(f, y_, s, back, news, names, etf):
        ds = real_settle(f, y_, s, back, news, names, etf)
        told.setdefault(s, ([], names, back, []))[3].extend(ds)
        if f is DN.guidance:  # the longest reach
            told[s][0].extend(news.events)
        return ds

    if a.news:
        whole, y.sessions, real_settle, replay.settle = y.sessions, todo, replay.settle, settle
        list(replay.news(y))
        y.sessions, replay.settle = whole, real_settle
    short = set(y.table.filter("early")["date"].to_list())
    cal = {d: datetime(d.year, d.month, d.day, 13 if d in short else 16, tzinfo=NY)
           for d in all_days[max(i - 5, 0) : i + a.sessions + 10]}  # fmt: skip
    rng = random.Random(a.seed)
    clock = [datetime(2012, 1, 1, tzinfo=NY)]
    model.now = guard.now = lambda: clock[0].astimezone(UTC)
    tmp = Path(tempfile.mkdtemp(prefix="rehearse"))
    guard.KILL = engine.KILL = tmp / "KILL"
    path, day = tmp / "journal.sqlite", None
    sim = Flaky(lambda s: day.price(s), cal, lambda: clock[0])
    sim.chaos, sim.rng = a.chaos, rng
    bad, last_seen = 0, date.min

    def fail(text: str) -> None:
        nonlocal bad
        bad += 1
        print("   FAILED:", text)

    for s in todo:
        t0, said, starts, rounds, slow = time.perf_counter(), [], 0, 0, 0.0
        day = Day(y, s, rec.days[s], lambda: clock[0])
        if a.news:
            _, members, _, expected = told[s]
            day.norms = {**members, **day.norms}
            day.chaos, day.rng = a.chaos / 5, rng
        for x in sim.held:  # held over from an earlier session: keep its norms known
            if x not in ETFS and x not in day.norms:
                r = y.table.row(by_predicate=(pl.col("date") == s) & (pl.col("security_id") == x), named=True)
                day.norms[x] = replay.norm(r)
        sim.known = {n.symbol: Asset(n.symbol, True, True) for n in day.norms.values()}

        e, open_ = None, datetime(s.year, s.month, s.day, 9, 20, tzinfo=NY)
        off, off_since, at_close = None, {}, cal[s]
        if a.chaos and rng.random() < 0.7:
            b = open_ + timedelta(minutes=rng.uniform(0, 390))
            day.out = (b, b + timedelta(minutes=rng.uniform(2, 30)))
        if a.chaos and rng.random() < 0.3:
            b = open_ + timedelta(minutes=rng.uniform(0, 390))
            off = (b, b + timedelta(minutes=rng.uniform(10, 240)))
        for at in moments(s, rng):
            clock[0] = at
            if off and off[0] <= at <= off[1]:
                e, off_since = None, {}
                continue
            if e is None or rng.random() < a.chaos / 5:
                j = Journal(path)
                j.db.execute("pragma synchronous=off")
                e = program(sim, j, day, cal, lambda: clock[0], said, told.get(s))
                starts += 1
            t1 = time.perf_counter()
            e.step(at)
            slow, rounds = max(slow, time.perf_counter() - t1), rounds + 1
            if time_(9, 36) <= at.time() < (at_close - timedelta(minutes=21)).time() and not (
                    day.out and day.out[0] <= at <= day.out[1] + timedelta(minutes=5)):  # fmt: skip
                off_since = {k: off_since.get(k, (at, rounds)) for k in bare(j, day)}  # live there is a round every 5 s
                if late := [k for k, (b, r) in off_since.items()
                            if at - b > timedelta(minutes=20 if a.chaos else 3) and rounds - r > (25 if a.chaos else 0)]:
                    fail(f"{at:%H:%M}: no proper hedge in {late} since {off_since[late[0]][0]:%H:%M}")
                    off_since = {}
        # ---- checks, with a broker that answers
        outage, sim.chaos, day.out = day.out, 0.0, None
        dark = e is None  # the program was off at the close
        if dark:
            e = program(sim, j, day, cal, lambda: clock[0], said, told.get(s))
        e.hear(at)
        got = {r["id"]: r for r in j._all("select * from decisions where session=?", s.isoformat())}
        if s not in short:
            ev = [x for x in day.events_ if x.accepted > e.since]
            last = {k: v for k, (v, _) in day.premarket_last([n.symbol for n in day.norms.values()], s).items()}
            want = decide.insider_open(s, ev, day.names, e.etf, last) + decide.insider_day(s, ev, day.names)
            if a.news:
                want += expected
            if dark:
                want = [d for d in want if d.id in got]
            if {d.id for d in want} != set(got):
                print("     ", sorted({d.id for d in want} ^ set(got))[:12])
                fail(f"decisions differ: missing {len({d.id for d in want} - set(got))}, extra {len(set(got) - {d.id for d in want})}")
            for text in trades(j, s, day, {d.id: d.side for d in want}, cal[s], not a.chaos):
                fail(text)
        held, book = {k: q.qty for k, q in sim.positions().items()}, j.book()
        if held != book:
            fail(f"broker and book differ: { {k: (held.get(k, 0), book.get(k, 0)) for k in {*held, *book} if held.get(k, 0) != book.get(k, 0)} }")
        lots, by = j.lots(), defaultdict(int)
        for x in lots:
            by[x.symbol] += x.side * x.left
            if x.exit_session <= (last_seen if a.chaos else s):
                fail(f"{x.id} should have left")
        if dict(by) != {k: v for k, v in book.items() if k not in ETFS}:
            fail("lots and book differ")
        gross = {k: abs(v) * day.price(k) for k, v in book.items() if k not in ETFS}
        if any(v > LIMITS.stock_position * 1.25 for v in gross.values()):
            fail(f"a position of ${max(gross.values()):,.0f}")
        stock = sum(x.side * x.left * (x.price or 0) for x in lots if not j.released(x.id))
        still = {x.id: x.left / x.bought for x in lots if x.bought}
        hedges = [(h["etf"], h["qty"] * still[k], h["price"]) for k, h in j.hedges().items() if k in still]
        etf = -sum(q * p_ for _, q, p_ in hedges)
        real_etf = {k: v for k, v in book.items() if k in ETFS}
        goal = Counter()
        for k, q, _ in hedges:
            goal[k] += q
        loose = {k: round(goal[k] - real_etf.get(k, 0), 1) for k in {*goal, *real_etf}
                 if abs(goal[k] - real_etf.get(k, 0)) * day.price(k) > engine.SMALL + day.price(k)}  # fmt: skip
        for o in j.orders(s):  # an auction that filled in part leaves the rest until the next morning
            if o["kind"] == CLOSE and o["filled"] < o["qty"] and o["status"] == "canceled":
                loose.pop(o["symbol"], None)
        if (abs(stock - etf) > 0.02 * sum(gross.values()) + 500 or loose) and not dark:  # off: hedged next morning
            fail(f"hedge: ${stock:,.0f} of stock against ${etf:,.0f}, ETF shares off {loose}")
            for k in loose:
                for o in j.orders(s):
                    if o["symbol"] == k:
                        print("     ", *(o[c] for c in ("id", "side", "qty", "filled", "status", "kind")))
        sim.chaos = a.chaos
        if not dark:
            last_seen = s
        note = (", off at the close" if dark else ", off for a while" if off else "") + (", no prices for a while" if outage else "")
        os = j.orders(s)
        by_trade = Counter(r["trade"] for r in got.values() if r["status"] == "traded")
        kinds = Counter(x.split(":")[0].split(" not placed")[0][:40] for x in said) if a.chaos == 0 else {}
        print(f"{s} {len(got):3} decisions {dict(Counter(r['status'] for r in got.values()))}, {dict(by_trade) if a.news else ''} {len(os):3} orders, "
              f"{len(held):3} positions left, {starts} starts, {len(said)} alerts {dict(kinds) or ''}, "
              f"slowest round {slow * 1000:.0f} ms, {rounds} rounds in {time.perf_counter() - t0:.1f} s{note}")  # fmt: skip
    print("all checks passed" if not bad else f"{bad} checks FAILED")
    return bool(bad)


if __name__ == "__main__":
    sys.exit(main())
