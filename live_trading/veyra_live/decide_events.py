"""The rules of five event trades, as pure functions: inputs in, decisions out. Nothing is loaded here.

They follow the variants of ``r3_confirm.PLAN_2`` and ``r6_book.NEW`` in ``src/veyra/research/intraday/rules/`` exactly:

=====  =====================  =======================  ==================  =======================================
EV34   :func:`dividends`      ``f114_dividends``       09:25, then 5 min   "raises of 10%, first dividends, cuts; 3 sessions"
EV129  :func:`coverage`       ``f144_which_calls``     09:25               "at hold or sell, short, 3 sessions"
UD-03  :func:`pinned`         ``f426_fair_open``       09:25, limit        "pinned targets 12 bp under the fair start"
LW-01  :func:`last_word`      ``f454_last_word``       15:40, the auction  "results or a call today, close to open"
FI-13  :func:`late_table`     ``f451_quiet_filings``   15:40, the auction  "both fifths, no table in the release"
=====  =====================  =======================  ==================  =======================================

As in ``decide_news.py``, missing is not "none": what a rule was not told and needs is in ``Decided.missing``, and news
that does not cover the whole window raises ``Stale``. ``days``: sessions in a row that end with the one traded;
``names``: its norms by security id; ``etf``: those of the ETFs by ticker.

Every decision has ``edge`` in its inputs: what the trade earned gross on 2012-2021, in bp, by which orders are
sent in order of value. ``replay_events.py`` compares the decisions with the research engine's trades.
"""

from __future__ import annotations

import math
from collections import Counter
from collections.abc import Collection, Iterable, Mapping, Sequence
from datetime import date, datetime

from .decide import _hedged
from .decide_news import Decided, Need, News, _known, _lacks, _of, _over, _sign
from .facts_pinned import Pin
from .facts_releases import Release
from .model import LAST_OPEN, Decision, Exit, NewsEvent, Norm, minute_known

UNIVERSE = 2000
RAISED = 0.10  # EV34: a raise counts from here
FIRST_DAY, LAST_DAY = 10, 330  # EV34: news of the session from 09:40 to 15:00
WAIT, GRID = 5, 5  # EV34 enters so many minutes after the news, on the next multiple of five
FEW = 3  # EV129: at most so many brokers on the name, and so many new coverages by one broker that morning
SMALL = 300  # EV129: not the largest names
UNDER = 12 / 1e4  # UD-03: so far below the fair start is the limit

AT_CLOSE = 370  # 15:40: LW-01 and FI-13 decide for the closing auction
TODAY = -600  # LW-01: results and calls from 23:30 of the evening before on are today's
STARTED = 360  # LW-01: a call that starts later than 15:30 has not said much yet
MOVED = 1.0  # LW-01: daily volatilities, at least
READ = 365  # FI-13: a report of the last five minutes before the decision is too late
FIFTH = 0.2  # FI-13: the lowest and the highest fifth

EV34 = (Exit("EV34", 1.0, 3),)
EV129 = (Exit("EV129", 1.0, 3),)
UD03 = (Exit("UD-03", 1.0, 0),)
LW01 = (Exit("LW-01", 1.0, 1, LAST_OPEN),)
FI13 = (Exit("FI-13", 1.0, 3),)
EDGE = {"EV34": 42.5, "EV129": 67.6, "UD-03": 12.6, "LW-01": 13.1, "FI-13": 59.6}


def _first(events: Iterable[tuple[int, NewsEvent]], names: Mapping[str, Norm], lo: int = 0,
           hi: int = UNIVERSE) -> list[tuple[Norm, int, NewsEvent]]:  # fmt: skip
    """The first event of each member ranked from ``lo`` to below ``hi``."""
    seen: dict[str, tuple[int, NewsEvent]] = {}
    for t, e in events:
        seen.setdefault(e.security_id, (t, e))
    x = [(names[k], *v) for k, v in seen.items() if k in names]
    return [q for q in x if q[0].member and lo <= q[0].rank < hi]


def _big(e: NewsEvent) -> bool:
    return e.kind == "dividend" and (e.tag in ("init", "cut") or (e.tag == "raise" and e.value >= RAISED))


def dividends(days: Sequence[date], news: News, names: Mapping[str, Norm], at: int) -> list[Decision]:
    """EV34, whatever is due by minute ``at``: with a first dividend, a raise of at least 10% or a cut. News from
    the previous close to 09:25 enters at 09:30 at the market, not in the auction (``t`` = -5, ``entry`` "market");
    news of the session at least five minutes later. What becomes known from 09:26 to 09:39 is left out, as in
    research. One decision per name, the first; the caller acts on those it has not seen."""
    told = [q for q in _known(days, news, max(at - WAIT, LAST_OPEN)) if _big(q[1])]
    night = _first((q for q in told if q[0] <= LAST_OPEN), names)
    done = {n.security_id for n, _, _ in night}
    day = _first((q for q in told if FIRST_DAY <= q[0] <= LAST_DAY), names)
    x = [(n, LAST_OPEN, e) for n, _, e in night]
    x += [(n, -(-(t + WAIT) // GRID) * GRID, e) for n, t, e in day if n.security_id not in done]
    return [
        Decision("EV34", n.security_id, n.symbol, days[-1], e.side, t, "market", n.sector or "SPY", EV34,
                 _of(e, change=e.value, edge=EDGE["EV34"]))
        for n, t, e in x if t <= at
    ]  # fmt: skip


def coverage(days: Sequence[date], news: News, names: Mapping[str, Norm], brokers: Mapping[str, Collection[str]],
             until: int = LAST_OPEN) -> list[Decision]:  # fmt: skip
    """EV129 at 09:25: short where a broker began coverage at hold or sell since the previous close, if at most
    three brokers had said anything on it in the 252 sessions before (``brokers``, by security) and this one began
    on at most three of ``names`` since that close. Only ``names`` count there, members or not: a stock
    outside the universe does not make a batch, as in research.

    ``until``: the minute by which an item has to be known. Coverage known after 09:25 counts too, for names that had none
    by then. It can make a batch of a broker's earlier ones, but what was decided at 09:25 stays: it is in the auction."""
    new = [q for q in _known(days, news, until) if q[1].kind == "coverage" and q[1].security_id in names]
    new.sort(key=lambda q: (q[0], int(q[1].ref)))

    def few(told: list[tuple[int, NewsEvent]]) -> list[tuple[Norm, int, NewsEvent]]:
        n_by = Counter(e.tag for _, e in told)
        return _first((q for q in told if n_by[q[1].tag] <= FEW), names, SMALL)

    first = few([q for q in new if q[0] <= LAST_OPEN])
    done = {n.security_id for n, _, _ in first}
    out = []
    for n, t, e in first + [q for q in few(new) if q[1] > LAST_OPEN and q[0].security_id not in done]:
        had = len(brokers.get(n.security_id, ()))
        if had <= FEW and e.flag and e.side <= 0:
            late = {"late": True} if t > LAST_OPEN else {}
            out.append(Decision("EV129", n.security_id, n.symbol, days[-1], -1, max(t, LAST_OPEN), "open", n.sector or "SPY",
                                EV129, _of(e, level=e.side, brokers=had, edge=EDGE["EV129"], **late)))  # fmt: skip
    return out


def pinned(days: Sequence[date], news: News, names: Mapping[str, Norm], pins: Mapping[str, Pin],
           last: Mapping[str, float], until: int = LAST_OPEN) -> Decided:  # fmt: skip
    """UD-03 at 09:25: a limit order for the opening auction 12 bp below the fair start of each stock pinned to a bid. The
    fair start lies halfway between the last close and the average of yesterday's last half hour, so that a high last
    print is no dip; without that half hour (yesterday closed at 13:00) there is no order. Nor is there one after any
    article or 8-K since the previous close (``until``: read up to this minute, later than research), or when the last pre-market price (``last``; NaN: none, no objection) is below the
    limit. No hedge, out in the closing auction. ``pins``: today's table (``facts_pinned.load``), by security."""
    told = {e.security_id for _, e in _known(days, news, until) if e.kind in ("article", "8-K")}
    out = Decided([], set())
    for i, pin in pins.items():
        n = names.get(i)
        if n is None or not (n.member and 0 <= n.rank < UNIVERSE) or i in told:
            continue
        limit = n.pc * (1 + pin.lean / 2) * (1 - UNDER)
        if not math.isfinite(limit):
            continue
        if n.symbol not in last:
            out.missing.add(Need("last", n.symbol))
        elif not last[n.symbol] < limit:
            inputs = {"why": pin.why, "s10": pin.s10, "lean": pin.lean, "last": last[n.symbol], "edge": EDGE["UD-03"]}
            out.trades.append(Decision("UD-03", i, n.symbol, days[-1], 1, LAST_OPEN, "open", "", UD03, inputs, limit))
    return out


def _started(calls: Iterable[Release], day: date) -> tuple[int, Release] | None:
    """The last call that has started today by 15:30 and whose time the company had filed before, and its minute. Only
    where the text prints the day and the time zone."""
    zero = datetime(day.year, day.month, day.day, 9, 30)
    out = []
    for r in calls:
        if r.start and r.sure:
            t = math.ceil((r.start - zero).total_seconds() / 60)
            filed = minute_known(r.at.replace(second=0, microsecond=0), day) + 1  # as research counts it here
            if TODAY <= t <= STARTED and filed < t:
                out.append((t, r))
    return max(out, key=lambda q: q[0], default=None)


def _move(n: Norm, etf: Mapping[str, Norm], price: Mapping[str, float]) -> float:
    """The return since the previous close less beta x that of the sector ETF, or of SPY where that is not known."""

    def ret(x: Norm) -> float:
        return _over(price[x.symbol] + x.dps, x.ref) - 1

    if n.sector and math.isfinite(m := _hedged(ret(n), n.beta_sec, ret(etf[n.sector]))):
        return m
    return _hedged(ret(n), n.beta, ret(etf["SPY"]))


def last_word(days: Sequence[date], news: News, names: Mapping[str, Norm], etf: Mapping[str, Norm],
              calls: Mapping[str, Sequence[Release]], current: Mapping[str, float]) -> Decided:  # fmt: skip
    """LW-01 at 15:40: with the day's move of a company that has spoken today, from the closing to the next opening auction.
    Spoken: its first results since the previous close came after 23:30, or a call on results has started. The move is at
    least one daily volatility. ``calls``: the releases of the last 60 days, by security; ``current``: the last prices of the
    regular session before 15:40, by symbol (NaN: not traded, no trade). Not on a day that ends at 13:00."""
    out, day = Decided([], set()), days[-1]
    first: dict[str, tuple[int, NewsEvent]] = {}
    for t, e in _known(days, news, AT_CLOSE):
        if e.kind == "release" or (e.kind == "8-K" and e.flag):
            first.setdefault(e.security_id, (t, e))
    for i in dict.fromkeys((*first, *calls)):
        n, (t, e), call = names.get(i), first.get(i, (TODAY - 1, None)), _started(calls.get(i, ()), day)
        if n is None or not (n.member and 0 <= n.rank < UNIVERSE) or (t < TODAY and call is None):
            continue
        if lacks := _lacks("current", current, n, etf):
            out.missing.update(lacks)
            continue
        z = _over(_move(n, etf, current), n.sigma)
        if abs(z) >= MOVED:
            said = _of(e) if t >= TODAY else {"ref": call[1].accn, "kind": "call", "published": call[1].at.isoformat()}
            said |= {"call": call and call[1].start.isoformat(), "z": z, "edge": EDGE["LW-01"]}
            out.trades.append(Decision("LW-01", i, n.symbol, day, _sign(z), AT_CLOSE, "close", n.sector or "SPY", LW01, said))
    return out


def late_table(days: Sequence[date], news: News, names: Mapping[str, Norm]) -> list[Decision]:
    """FI-13 at 15:40: a 10-Q or 10-K of this session, known from 09:31 to 15:35, that brings the cash flow statement which the
    results release did not have. Short where the cash came in worse than in four fifths of the last 250 reports, long where it
    came in better; from the closing auction to the third close after it (``facts_reports.late_events``)."""
    out = []
    for n, _, e in _first((q for q in _known(days, news, READ) if q[1].kind == "report" and q[0] >= 1), names):
        if not e.flag and not FIFTH < e.value < 1 - FIFTH:
            out.append(Decision("FI-13", n.security_id, n.symbol, days[-1], -1 if e.value <= FIFTH else 1, AT_CLOSE, "close",
                                n.sector or "SPY", FI13, _of(e, place=e.value, edge=EDGE["FI-13"])))  # fmt: skip
    return out
