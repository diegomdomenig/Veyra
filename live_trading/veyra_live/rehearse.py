"""Whole past sessions through the real strategy, engine, guard, sender and journal: an offline check of the machinery.

``uv run python -m veyra_live.rehearse --from 2020-03-02 --sessions 5 [--latency 3] [--capital 1000000] [--chaos 0.05] [--seed 1]``
from ``live_trading/`` runs sessions of 2012-2021 with their real filings, news, links and minute prices against the
simulated broker. Time is virtual, but it passes as it would live: an order takes ``--latency`` seconds to be answered,
``outbox.AT_ONCE`` of them go at a time, and Alpaca's limit of requests a minute counts.

``--chaos``: the share of requests that go wrong (answers lost before or after the order arrived, refusals, failed
reads, partial fills); the program is also started again at random moments, prices stop for up to half an hour, and once
in a few sessions the program is off for hours. After each session it checks that

- nothing the rules decide was missed (without chaos), and every order for the opening left in time;
- the broker's positions equal our fills, and our fills equal the lots;
- what was due to leave has left (in chaos: by the end of the next session that the program sees through);
- the ETFs held stand against the stocks held;
- no rule and no step of the engine broke, and (without chaos) no trade waited for anything.

Profits are neither computed nor shown. Exit code 1 if a check fails.

What it cannot show, because the simulated broker and market are kinder: the account's value never moves, so the loss limit of a day
does not act; every stock can be shorted; auctions fill whole at one price, whatever the size; prices and feeds are never late;
``run.py`` and the real Alpaca client are not part of it.
"""

from __future__ import annotations

import argparse
import logging
import math
import pickle
import random
import re
import sys
import tempfile
import time
from bisect import bisect_left
from collections import Counter, deque
from collections.abc import Iterator
from dataclasses import replace
from datetime import UTC, date, datetime, timedelta
from datetime import time as clock_time
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import polars as pl

from . import (
    build_flow,
    engine,
    facts,
    facts_store,
    guard,
    model,
    outbox,
    replay,
    replay_facts,
    replay_market,
    replay_peers,
    scan,
)
from .broker import CLOSE, MARKET, OPEN, Asset, BrokerError, Order, Rejected, State, Unknown, Unsent
from .decide_news import SSR
from .engine import Engine
from .facts_tables import Tables
from .flow import Flow
from .guard import Guard
from .journal import Journal
from .links import Links, grouped
from .market import Market
from .model import Norm
from .outbox import AT_ONCE, Outbox
from .prices import OpeningPrice
from .settings import ETFS, LIVE, NY, Limits, Sizing
from .sim import Sim
from .strategy import Strategy

EVERY = 5.0  # seconds between rounds, as live
FILED, WRITTEN = timedelta(seconds=40), timedelta(seconds=5)  # until a filing, an article is with us
READ = timedelta(seconds=90)  # and until a release or a report is read
NOW = [datetime(2012, 1, 1, tzinfo=NY)]  # the virtual time


def ny(d: date, h: int, m: int = 0) -> datetime:
    return datetime(d.year, d.month, d.day, h, m, tzinfo=NY)


# --------------------------------------------------------------------------- the world of a past session


class Feed:
    """The filings or the news as they come in."""

    def __init__(self, events: list, at: str, lag: timedelta) -> None:
        self._events, self._at, self._lag = sorted(events, key=lambda e: getattr(e, at)), at, lag

    @property
    def fresh_at(self) -> datetime:
        return NOW[0] - self._lag

    def fresh(self, source: str) -> datetime:
        return self.fresh_at

    def events(self, since: datetime | None = None) -> list:
        return [e for e in self._events if (not since or getattr(e, self._at) > since) and getattr(e, self._at) <= self.fresh_at]

    def check(self, at: datetime) -> str:
        return ""

    def close(self) -> None: ...


class Papers:
    """The releases and reports that are read by now."""

    unread = frozenset()

    def __init__(self, releases: list, reports: list) -> None:
        self._releases, self._reports = releases, reports

    fresh_at = property(lambda s: NOW[0] - READ)
    releases = property(lambda s: [r for r in s._releases if r.at <= s.fresh_at])
    reports = property(lambda s: [r for r in s._reports if r.at <= s.fresh_at])

    def check(self, at: datetime) -> str:
        return ""

    def close(self) -> None: ...


class Eye(replay_market.Past):
    """The scanner of the session's market: it looks once a minute, when it is asked what it has seen."""

    def __init__(self, market: Past, names: dict[str, Norm]) -> None:
        super().__init__(market.y, market.s, names)
        self._live, self._done = market, -1

    @property
    def seen(self):
        m = min(math.floor((NOW[0] - self._bell - scan.LATE) / scan.MINUTE), scan.LAST)
        if m >= scan.FIRST and (m > self._done or self._asked) and not self._live.off:
            self.look_at, self._reader.picture = m, self._look(None, self._reader.picture)
            self._done = m if not self._reader.picture.failing else -1
        return self._reader.picture.seen

    def check(self, at: datetime) -> str:
        return ""

    def close(self) -> None: ...


class Past(Market):
    """The prices of a session at the virtual time."""

    def __init__(self, names: dict[str, Norm], y: replay.Year, s: date, last: dict[str, float]) -> None:
        super().__init__(names)
        self.y, self.s, self._pre = y, s, last
        self.out: tuple[datetime, datetime] | None = None  # no answers between these
        self._j = {n.symbol: y._j[n.security_id] for n in names.values()}
        i = y.d[s]
        px = np.array(y.m.px[i])
        for k in range(1, px.shape[1]):
            px[:, k] = np.where(np.isfinite(px[:, k]), px[:, k], px[:, k - 1])
        self._px, self._vol, self._low = px, np.nan_to_num(np.array(y.m.volume[i])), y.m.low[i]

    @property
    def off(self) -> bool:
        return bool(self.out and self.out[0] <= NOW[0] <= self.out[1])

    def _up(self) -> None:
        if self.off:
            raise ConnectionError("no prices")

    def _minute(self) -> int:
        return int((NOW[0] - ny(self.s, 9, 30)).total_seconds() // 60)

    def price(self, symbol: str) -> float:
        """Of the last minute that is over; before the first trade, the previous close."""
        k = min(self._minute() - 1, self._px.shape[1] - 1)
        p = self._px[self._j[symbol], k] if k >= 0 else math.nan
        return float(p) if math.isfinite(p) else self.norm[symbol].ref

    def opening(self, symbols, session, until=-5):
        self._up()
        return {s: OpeningPrice(self._pre[self.norm[s].security_id], NOW[0], math.nan) for s in symbols}

    def latest(self, symbols):
        try:
            self._up()
        except ConnectionError as e:
            self.warning = str(e)
            return {}
        self.warning = ""
        return {s: (self.price(s), NOW[0]) for s in symbols}

    def opened(self, symbol):
        p = self._px[self._j[symbol], 0] if self._minute() >= 1 else math.nan
        return float(p) if math.isfinite(p) else None

    def recent_volume(self, symbol, at):
        self._up()
        k = max(min(self._minute(), 390), 1)
        return float(self._vol[self._j[symbol], max(k - 30, 0) : k].mean())

    def barred(self, symbol):
        n, low = self.norm[symbol], self._low[self._j[symbol], : max(self._minute(), 0)]
        return n.ssr_prev or bool(np.isfinite(low).any() and np.nanmin(low) <= SSR * n.ref)

    def snapshot(self, age=0.0, within=0.0):
        self._up()
        return SimpleNamespace(names={s: SimpleNamespace(before=n.ref) for s, n in self.norm.items()})


class Day:
    """All that the program is given for one session."""

    def __init__(self, y: replay.Year, s: date, m, last: dict, evening: dict, insiders: tuple, stories: list,
                 tables: Tables, papers: Papers, traded: Flow, weight: dict[str, float]) -> None:  # fmt: skip
        etf = {n.security_id: replace(n, symbol=t, ticker=t) for t, n in y.etf[s].items()}
        self.y, self.s, self.weight, self.links, self.tables, self.papers = y, s, weight, m.links, tables, papers
        self.names, self.flow = {k: n for k, n in m.names.items() if k not in etf} | etf, traded
        by_cik, bought = insiders
        self.by_cik = {c: [n for n in x if n.security_id in self.names] for c, x in by_cik.items()}
        for c, x in self.by_cik.items():
            for n in x:
                self.names[n.security_id] = replace(self.names[n.security_id], cik=c)
        self.filings, self.stories = Feed(bought, "accepted", FILED), Feed(stories, "at", WRITTEN)
        self.evening = {k: v for k, v in evening.items() if k in self.names}
        self.market = Past(self.names, y, s, last)

    def program(self, sim: Sim, path: Path, cal: dict, said: list, how: argparse.Namespace) -> Engine:
        """A fresh start: nothing but the journal and the broker survive."""
        j = Journal(path)
        j.db.execute("pragma synchronous=off")  # no power cuts here
        days = [d for d in cal if d <= self.s]
        rules = Strategy(self.names, self.by_cik, self.s, days, self.market, self.weight, self.filings, self.stories,
                         SimpleNamespace(of=lambda close: self.evening, close=lambda: None), self.links, self.tables, self.papers, self.flow,
                         None if self.y.by_day[self.s]["early"].any() else Eye(self.market, self.names))  # fmt: skip
        limits = Limits(how.capital)
        g = Guard(sim, limits)
        return Engine(g, j, rules, self.market, {n.symbol: n for n in self.names.values()}, self.s, cal, said.append,
                      Sizing(how.capital), limits, outbox=Lanes(g, how.latency, limits))  # fmt: skip


def filings(first: date, last: date) -> tuple[list, list]:
    """Research's releases and reports as the live store keeps them. Reading them all takes minutes, so they are kept."""
    kept = LIVE / "replay_events" / "papers.pickle"  # our own file
    if not kept.exists():
        kept.parent.mkdir(parents=True, exist_ok=True)
        kept.write_bytes(pickle.dumps((replay_facts.releases(), replay_facts.reports())))
    a, z = ny(first, 0), ny(last, 23)
    return tuple([r for r in x if a - back <= r.at <= z] for x, back in zip(
        pickle.loads(kept.read_bytes()), (facts_store.RELEASES, facts_store.REPORTS), strict=True))  # fmt: skip


class Traders:
    """Who trades each stock, and the threshold lists, as ``build_flow.py`` makes them."""

    def __init__(self, first: date, last: date, ids: pl.Series) -> None:
        self._listed = replay_market.threshold_lists()
        self._count = build_flow.counts(build_flow.SINCE, last, ids)
        self._volume = build_flow.volumes(max(first - timedelta(days=40), date(replay.FIRST, 1, 1)), last)

    def of(self, s: date, cal: list[date]) -> Flow:
        x = build_flow.shares(s, cal[-build_flow.WINDOW :], self._count, self._volume)
        return Flow(dict(x.iter_rows()), self._listed.get(s, frozenset()))


def days(first: date, n: int, text: str = "tnic3") -> Iterator[Day]:
    """The sessions from ``first`` on, all in one year."""
    y, cal = replay_market.Year(first.year), replay_peers.calendar()
    todo = [s for s in y.sessions if s >= first][:n]
    a = cal.index(todo[0])
    from_ = max(cal[max(a - 7, 0)], date(replay.FIRST, 1, 1))
    told = [e for y_ in (first.year - 1, first.year) for e in replay_facts.articles(y_)]
    told_at, who = [e.at for e in told], replay_facts.who
    near = [e for e in told if ny(from_, 0) <= e.at <= ny(todo[-1], 23)]
    ev = replay_peers.events(from_, todo[-1]) + [e for e in replay.news_events(from_, todo[-1]) if e.kind not in replay_peers.OWN]
    ev += facts.dividend_events(near, who, replay_facts.paid()) + facts.coverage_events(near, who)
    ev.sort(key=lambda e: e.at)
    at = [e.at for e in ev]
    papers = filings(todo[0], todo[-1])
    buys, ciks = replay.insider_inputs(y)
    known, px = replay_peers.lists(first.year, text), replay_peers.Prices(y)
    more = pl.scan_parquet([p for k in (first.year - 1, first.year) if (p := replay.R3 / "days" / f"{k}.parquet").exists()])
    usual = pl.col("close_vol").shift(1).rolling_median(20, min_samples=10).over("security_id", order_by="date")
    more = more.select("date", "security_id", "mcap", close_vol20=usual).filter(pl.col("date") >= first).collect()
    table = y.table.join(more, on=["date", "security_id"]).partition_by("date", as_dict=True)
    traders = Traders(todo[0], todo[-1], y.table.filter("member", pl.col("date").is_in(todo))["security_id"].unique())
    for i, s in enumerate(todo, a):
        fund = y.names(s)
        names = {r["security_id"]: replace(replay.norm(r), **{k: math.nan if r[k] is None else r[k] for k in ("mcap", "close_vol20")})
                 for r in table[(s,)].iter_rows(named=True)}  # fmt: skip
        names |= {k: replace(names[k], sic=f.sic, fund=f.fund, beta_fund=f.beta_fund) for k, f in fund.items() if k in names}
        m = SimpleNamespace(names=names, links=Links(s, *grouped(known.rows(s))))
        near = ev[bisect_left(at, ny(cal[max(i - 7, 0)], 12)) : bisect_left(at, ny(s, 20))]
        back = cal[max(i - facts.BACK - 1, 0) : i + 1]
        had = facts.brokers(told[bisect_left(told_at, ny(back[0], 12)) : bisect_left(told_at, ny(s, 0))], who, back) if len(back) > facts.BACK + 1 else None
        tables = Tables(replay_facts.pins(y, s), had, papers=True)
        yield Day(y, s, m, *px.of(s), (ciks[s], buys[s]), near, tables, Papers(*papers), traders.of(s, cal[max(i - 30, 0) : i]), {})


# --------------------------------------------------------------------------- the broker


class Lanes(Outbox):
    """The sender in virtual time: ``AT_ONCE`` orders at once, each ``latency`` seconds on its way there."""

    def __init__(self, broker: Guard, latency: float, limits: Limits) -> None:
        super().__init__(broker, limits.requests, limits.keep, threads=0)
        self._latency, self._free = latency, [NOW[0]] * AT_ONCE
        self.lost: list[Order] = []

    def until(self, end: datetime) -> None:
        """Send what can be sent before ``end``."""
        while min(self._free) < end:
            k = self._free.index(min(self._free))
            NOW[0] = max(self._free[k], NOW[0])
            with self._go:
                n = len(self._done)
                i = self._next()
                self.lost += [r.order for r in list(self._done)[n:]]
            if i is None:
                self._free[k] = NOW[0] + timedelta(seconds=0.5)
                continue
            NOW[0] += timedelta(seconds=self._latency)  # there: a late order is refused
            self._free[k] = NOW[0]
            self._send(i)
            NOW[0] -= timedelta(seconds=self._latency)
        NOW[0] = end


class Flaky(Sim):
    """The simulated broker, which counts requests like Alpaca and can have a bad day. An order at the market fills some
    seconds late."""

    chaos, rng = 0.0, random.Random(0)

    def __init__(self, *a, **kw) -> None:
        super().__init__(*a, **kw)
        self._requests: deque[datetime] = deque()

    @property
    def used(self) -> int:
        while self._requests and NOW[0] - self._requests[0] > timedelta(seconds=60):
            self._requests.popleft()
        return len(self._requests)

    @used.setter
    def used(self, n: int) -> None: ...

    def _bad(self) -> bool:
        return self.rng.random() < self.chaos

    def _read(self) -> None:
        self._requests.append(NOW[0])
        if self._bad() and self._bad():  # the real client tries three times
            raise BrokerError("no answer")

    def submit(self, order: Order) -> State:
        self._requests.append(NOW[0])
        if self.used > 200:
            raise Unsent("429: too many requests")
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


# --------------------------------------------------------------------------- a session


BROKEN = re.compile(r"\b(?!Broker|Connection|Operational)[A-Z][A-Za-z]*Error\b")  # of our code, not of the broker's bad day
WAITED = re.compile(r"trades (of the session )?wait|no order in|no prices|failed:")


def rounds(s: date, busy: bool) -> Iterator[datetime]:
    """Every five seconds, as live, when orders go out; in between three such rounds and a pause."""
    at, end = ny(s, 9, 20), ny(s, 16, 8)
    while at < end:
        t = at.time()
        quick = clock_time(9, 25) <= t < clock_time(9, 36) or clock_time(15, 40) <= t < clock_time(15, 50)
        yield from (at + timedelta(seconds=EVERY) * k for k in range(1 if quick else 3))
        at += timedelta(seconds=EVERY if quick else 20 if busy or t >= clock_time(15, 50) else 60)


def bare(j: Journal, day: Day, capital: float) -> dict[str, float]:
    """Dollars by which an ETF held differs from what the stocks held ask for."""
    goal: Counter[str] = Counter()
    have, book = j.hedges(), j.book()
    for x in j.lots():
        if x.hedge and x.left and x.price:
            goal[x.hedge] -= x.side * x.ratio * x.left * x.price / have.get(x.id, day.market.price(x.hedge))
    # what the closing auction did not fill waits until the next morning
    # (from the journal's table: a lot of which nothing was bought is none of ``lots``)
    left = {o["symbol"] for o in j.orders(day.s) if o["kind"] == CLOSE and o["filled"] < o["qty"] and o["status"] in ("canceled", "expired")}
    left |= {r["hedge"] for r in j._all("select symbol, hedge from lots where hedge is not null") if r["symbol"] in left}
    off = {k: (book.get(k, 0) - goal[k]) * day.market.price(k) for k in {*goal, *(k for k in book if k in ETFS)} - left}
    return {k: round(v) for k, v in off.items() if abs(v) > 0.005 * capital + 2 * day.market.price(k)}


def session(day: Day, sim: Flaky, path: Path, cal: dict, how: argparse.Namespace, rng: random.Random, last_seen: date) -> tuple[list[str], str]:
    """Run it. Returns what is wrong, and a line about it."""
    s, said, wrong, slow = day.s, [], [], [0.0, 0.0]
    sim.known = {n.symbol: Asset(n.symbol, True, True) for n in day.names.values()}
    off = None
    if how.chaos and rng.random() < 0.7:
        a = ny(s, 9, 20) + timedelta(minutes=rng.uniform(0, 390))
        day.market.out = a, a + timedelta(minutes=rng.uniform(2, 30))
    if how.chaos and rng.random() < 0.3:
        a = ny(s, 9, 20) + timedelta(minutes=rng.uniform(0, 390))
        off = a, a + timedelta(minutes=rng.uniform(10, 240))
    e, starts, lost = None, 0, []
    todo = [*rounds(s, how.chaos > 0)]
    for at, after in zip(todo, [*todo[1:], todo[-1] + timedelta(seconds=5)], strict=True):
        NOW[0] = at
        if off and off[0] <= at <= off[1]:
            e = None
            continue
        if e is None or rng.random() < how.chaos / 20:
            e, starts = day.program(sim, path, cal, said, how), starts + 1
        t = time.perf_counter()
        e.step(at)
        k = at.time() < clock_time(9, 28)
        slow[k] = max(slow[k], time.perf_counter() - t)
        e.out.until(after)
        lost += e.out.lost
        e.out.lost = []
    dark, sim.chaos, day.market.out = e is None, 0.0, None  # the checks, with a broker that answers
    if dark:
        e = day.program(sim, path, cal, said, how)
    e.step(NOW[0])
    j = e.j
    status = Counter(r["status"] for r in j._all("select status from decisions where session=?", s.isoformat()))
    held, book, lots = {k: q.qty for k, q in sim.positions().items()}, j.book(), j.lots()
    if held != book:
        wrong.append(f"broker and book differ: { {k: (held.get(k, 0), book.get(k, 0)) for k in {*held, *book} if held.get(k, 0) != book.get(k, 0)} }")
    by: Counter[str] = Counter()
    for x in lots:
        by[x.symbol] += x.side * x.left
    if {k: v for k, v in by.items() if v} != {k: v for k, v in book.items() if k not in ETFS}:
        wrong.append("lots and book differ")
    if odd := Counter(x[:200] for x in said if BROKEN.search(x) or (not how.chaos and WAITED.search(x))):
        wrong.append(f"told: {dict(odd.most_common(5))}")
    due = last_seen if how.chaos else s
    if late := [x.id for x in lots if x.left and x.exit_session <= due]:
        wrong.append(f"should have left: {late[:5]} ({len(late)})")
    if not dark and (loose := bare(j, day, how.capital)):
        wrong.append(f"hedges off by {loose}")
    opening = [o for o in j.orders(s) if o["kind"] == OPEN]
    if not how.chaos and e.close.time() >= clock_time(16):
        if status["missed"]:
            wrong.append(f"missed: {[r['id'] for r in j._all('select id from decisions where session=? and status=?', s.isoformat(), 'missed')][:5]}")
        if n := sum(o["status"] == "rejected" for o in opening):
            wrong.append(f"{n} of {len(opening)} opening orders were not sent in time or refused")
    trades = Counter(r["trade"] for r in j._all(
        "select trade from decisions where session=? and status='traded'", s.isoformat()))  # fmt: skip
    skips = Counter(f"{r['trade']}: {re.sub(r'[(].*', '', r['why']).strip()}" for r in j._all(
        "select trade, why from decisions where session=? and status in ('skipped', 'missed')", s.isoformat()))  # fmt: skip
    sent = [datetime.fromisoformat(x.submitted) for x in sim.all.values() if x.kind == OPEN and x.submitted[:10] == str(s)]
    kinds = Counter(re.sub(r"[0-9]+", "#", x.split(":")[0])[:50] for x in said).most_common(6)
    line = (f"{s} {dict(status)} {dict(sorted(trades.items()))}, not traded {dict(skips.most_common(8))}, {len(opening)} opening orders"
            + (f" from {min(sent):%H:%M:%S} to {max(sent):%H:%M:%S}" if sent else "") + f", {len(j.orders(s))} in all, {len(lost)} too late, "
            f"{len(held)} positions left, {starts} starts, {len(said)} alerts {dict(kinds)}, slowest round {slow[1] * 1000:.0f} ms "
            f"before the open, {slow[0] * 1000:.0f} ms after")  # fmt: skip
    sim.chaos = how.chaos
    return wrong, line + (", off at the close" if dark else ", off for a while" if off else "")


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--from", dest="first", type=date.fromisoformat, required=True)
    p.add_argument("--sessions", type=int, default=5)
    p.add_argument("--latency", type=float, default=2.0, help="seconds until Alpaca has an order")
    p.add_argument("--capital", type=float, default=Sizing.capital)
    p.add_argument("--chaos", type=float, default=0.0)
    p.add_argument("--seed", type=int, default=1)
    a = p.parse_args()
    if not replay.FIRST <= a.first.year <= replay.LAST:
        p.error("sessions of one year of 2012-2021")
    logging.disable(logging.CRITICAL)
    sys.stdout.reconfigure(line_buffering=True)
    t0 = time.perf_counter()
    model.now = guard.now = scan.now = lambda: NOW[0].astimezone(UTC)
    guard.AGAIN = guard.MONEY_OLD = outbox.AGAIN = 0.0  # they count real seconds
    tmp = Path(tempfile.mkdtemp(prefix="rehearse"))
    guard.KILL = engine.KILL = tmp / "KILL"
    rng, bad, last_seen, here = random.Random(a.seed), 0, date.min, []
    every, prices = replay_peers.calendar(), {}
    sim = None
    for day in days(a.first, a.sessions):
        if sim is None:
            i = every.index(day.s)
            short = set(day.y.table.filter("early")["date"].to_list())
            cal = {d: ny(d, 13 if d in short else 16) for d in every[max(i - 45, 0) : i + a.sessions + 15]}
            sim = Flaky(lambda x: prices["now"].price(x), cal, lambda: NOW[0], capital=a.capital)
            sim.chaos, sim.rng = a.chaos, rng
            print(f"loaded in {time.perf_counter() - t0:.0f} s")
        prices["now"], t1 = day.market, time.perf_counter()
        wrong, line = session(day, sim, tmp / "journal.sqlite", cal, a, rng, last_seen)
        if "off at the close" not in line:
            last_seen = day.s
        print(line, f"({time.perf_counter() - t1:.0f} s)")
        for x in wrong:
            print("   FAILED:", x)
        bad += len(wrong)
        here.append(day.s)
    print("all checks passed" if not bad else f"{bad} checks FAILED")
    return bool(bad)


if __name__ == "__main__":
    sys.exit(main())
