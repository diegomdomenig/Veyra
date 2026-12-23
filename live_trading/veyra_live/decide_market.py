"""The rules of three trades that go by prices alone, as pure functions: inputs in, decisions out. Nothing is loaded here.

They follow the variants of ``r5_book``'s judged list in ``src/veyra/research/intraday/rules/`` exactly:

=====  ================  ====================  ===================  ====================================================
SH-02  :func:`falls`     ``f403_who_sells``    6 min after a fall   "fourth or later, sector fund as hedge"
LD-12  :func:`risers`    ``_jumps6``           10:00 to 15:00       "risers since the open, lone and in a herd"
ST-02  :func:`deepest`   ``f458_who_trades``   09:25, the auction   "trade: twenty deepest gaps, household names"
=====  ================  ====================  ===================  ====================================================

As in ``decide_events.py``, missing is not "none". What a rule was not told and needs is in ``Decided.missing``: "open" (how
a name opened), "bars" (its minutes), "last" (its last pre-market price) or "news" (all news by the minute of the
decision). A picture of the market that has stood still raises ``Stale``. ``days``: sessions in a row that end with the
one traded; ``names``: its norms by security id.

**The picture** (:class:`Seen`) holds the minutes of the names that came near a level only. That a name is not in it says that
it did not, so ``scan.py`` finds them with the functions of this file, :func:`may_fall` and :func:`may_rise`: they never leave
out a name that the rules would take. All else follows from the minutes themselves, whenever they are read: a restart, or a
look that came late, gives the same decisions with the same times.

Every decision has ``edge`` in its inputs, by which orders are sent in order of value: what research wrote down as the
trade's gross gain on 2012-2017, in bp. ``replay_market.py`` compares the decisions with the engine's trades.
"""

from __future__ import annotations

import math
import statistics
from collections import defaultdict
from collections.abc import Collection, Iterable, Mapping, Sequence
from dataclasses import dataclass, field
from datetime import date
from typing import Protocol

from .decide_news import SSR, Decided, Need, News, Stale, _closed
from .links import Link
from .model import LAST_OPEN, Decision, Exit, NewsEvent, Norm, minute_known

GRID = 5  # minutes of a bar; LD-12 is decided on multiples of it
OLD = 3  # minutes by which the picture may be behind

FELL, OPENED = 0.92, 0.96  # SH-02: down to this share of the previous close, after opening above that one
FALL_FROM, WAIT, FALL_LAST = 15, 5, 330  # SH-02: first touch from 09:45; bought five minutes after its bar; until 15:00
DEAR = 10.0  # SH-02: above this price
HERD, LIQUID, WIDE = 3, 1000, 2000  # SH-02: so many of its industry fell before; ranks traded, ranks counted

RISE_FROM, RISE_LAST = 30, 330  # LD-12: from 10:00 to 15:00
ROSE, SIGMAS, CALM = 0.05, 3.0, 0.03  # LD-12: up so much, and so many daily volatilities, after opening within this
PEERS, LONE = 4, 0.25  # LD-12: peers with a price, at least; a lone riser's are up by less than this share of its rise

GAP, DEEPEST = 0.02, 20  # ST-02: down so much before the open; so many names
HOUSEHOLD = 0.85  # ST-02: from this place on, by the share of private investors in the volume of names of like size
SIZES = (0, 200), (200, 500), (500, 1000), (1000, 1500)

SHORTS, CHEAP = 1500, 5.0  # LD-12 and ST-02: ranks and least price
SH02, LD12, ST02 = ((Exit(k, 1.0, 0),) for k in ("SH-02", "LD-12", "ST-02"))
EDGE = {"SH-02": 57.5, "LD-12": 34.2, "ST-02": 49.9}


class Opened(Protocol):
    """``early.Opened``: how a name opened. One that has not says so with a NaN price and a late ``t``."""

    @property
    def price(self) -> float: ...
    @property
    def t(self) -> int: ...


@dataclass(frozen=True)
class Path:
    """A name's session so far, out of its minute bars."""

    until: int  # all minutes that start before this one (after 09:30) are in it
    low: tuple[float, ...]  # by minute, NaN without a trade
    price: tuple[float, ...]  # the last one after each five minutes; NaN before the first trade

    @classmethod
    def of(cls, bars: Iterable[tuple[int, float, float]], until: int) -> Path:
        """``bars``: (minute, low, close) in order; what starts at ``until`` or later is left out."""
        low, price, p = [math.nan] * until, [], math.nan
        close = dict[int, float]()
        for m, lo, c in bars:
            if 0 <= m < until:
                low[m], close[m] = lo, c
        for m in range(until):
            p = close.get(m, p)
            if m % GRID == GRID - 1:
                price.append(p)
        return cls(until, tuple(low), tuple(price))

    def at(self, t: int) -> float:
        """The last price before minute ``t``, a multiple of five."""
        return self.price[t // GRID - 1]

    def under(self, level: float) -> int | None:
        """The first minute with a trade at or under ``level``."""
        return next((m for m, x in enumerate(self.low) if x <= level), None)


@dataclass(frozen=True)
class Seen:
    """The regular session as far as it was seen, by security id."""

    until: int = 0  # every name that came near a level in a minute that starts before this one is in ``paths`` or ``blind``
    paths: Mapping[str, Path] = field(default_factory=dict)
    opens: Mapping[str, Opened] = field(default_factory=dict)
    blind: frozenset[str] = frozenset()  # they may have come near, but their minutes could not be read


# --------------------------------------------------------------------------- shared steps


def _over(n: Norm, price: float) -> float:
    return price / n.ref if n.ref > 0 else math.nan


def _member(n: Norm | None, ranks: int) -> bool:
    return n is not None and n.member and 0 <= n.rank < ranks


def _reach(seen: Seen, at: int, first: int, last: int) -> int:
    """The minute up to which can be decided now."""
    due = min(at, last)
    if due >= first and seen.until < due - OLD:
        raise Stale(f"the market was last seen whole at minute {seen.until}, it is {at}")
    return due


class _Quiet:
    """Was there any article or 8-K on a name since the previous close?"""

    def __init__(self, days: Sequence[date], news: News) -> None:
        s, since = days[-1], _closed(days)
        if minute_known(news.since, s) > since:
            raise Stale(f"news from {news.since} are not enough for {s}")
        self.to, self.items = minute_known(news.to, s), defaultdict(list)
        for e in news.events:
            if e.kind in ("article", "8-K") and (k := minute_known(e.at, s)) > since:
                self.items[e.security_id].append(k)

    def by(self, security_id: str, t: int) -> bool | None:
        """None: the news do not reach to minute ``t``."""
        if any(k <= t for k in self.items.get(security_id, ())):
            return False
        return True if self.to >= t else None


def _fund(n: Norm) -> tuple[str, float]:
    return n.fund or n.sector or "SPY", n.beta_fund if math.isfinite(n.beta_fund) else 1.0


def watched(n: Norm) -> bool:
    """Does SH-02 or LD-12 look at the name at all?"""
    return _falls(n) or (_member(n, SHORTS) and n.pc > CHEAP)


# --------------------------------------------------------------------------- SH-02


def _falls(n: Norm | None) -> bool:
    return _member(n, WIDE) and n.ref > DEAR


def may_fall(n: Norm, low: float) -> bool:
    """Does SH-02 count a name with this low?"""
    return _falls(n) and low <= FELL * n.ref


def touch(n: Norm, p: Path) -> int | None:
    """The minute in which it was first down 8%."""
    return p.under(FELL * n.ref)


def _industry(n: Norm) -> int:
    return int(n.sic or 0) // 10


def falls(days: Sequence[date], news: News, names: Mapping[str, Norm], seen: Seen, at: int) -> Decided:
    """SH-02, whatever is due by minute ``at``: buy a stock over $10 five minutes after the minute in which it first fell to 8%
    below the previous close, if three others of its industry (three digits, ranks to 2000, news or not) did so in an earlier
    minute of the session. It opened less than 4% down, there is no article or 8-K on it since the previous close, and the fall
    came after 09:45: a name that was there before does not count all day. Hedged with the sector's ETF, out at the close."""
    reach, out, quiet = _reach(seen, at, FALL_FROM + 1 + WAIT, FALL_LAST), Decided([], set()), _Quiet(days, news)
    herd: dict[int, list[tuple[int, str, bool]]] = defaultdict(list)  # by industry: minute, name, is it certain?
    for i, p in seen.paths.items():
        n = names.get(i)
        if not _falls(n) or (k := touch(n, p)) is None or k < FALL_FROM or not (g := _industry(n)):
            continue
        o = seen.opens.get(i)
        if o is None or (o.price > OPENED * n.ref and o.t <= k + 1):
            herd[g].append((k, i, o is not None))
    for i in seen.blind:
        if _falls(n := names.get(i)) and (g := _industry(n)):
            herd[g].append((-1, i, False))

    def lacks(i: str) -> Need:
        return Need("bars" if i in seen.blind else "open", names[i].symbol)

    for x in herd.values():
        for k, i, sure in x:
            n, t = names[i], k + 1 + WAIT
            if t > reach or n.rank >= LIQUID or seen.until < k:
                continue
            before = [(j, ok) for m, j, ok in x if j != i and (m < k or k < 0)]
            if len(before) < HERD:
                continue
            if not sure or sum(ok for _, ok in before) < HERD:
                out.missing.update(lacks(j) for j, ok in (*before, (i, sure)) if not ok)
                continue
            if (q := quiet.by(i, t)) is None:
                out.missing.add(Need("news", n.symbol))
            elif q:
                inputs = {"touched": k, "herd": len(before), "edge": EDGE["SH-02"]}
                out.trades.append(Decision("SH-02", i, n.symbol, days[-1], 1, t, "market", n.sector or "SPY", SH02, inputs,
                                           ratio=n.beta_sec if math.isfinite(n.beta_sec) else 1.0))  # fmt: skip
    return out


# --------------------------------------------------------------------------- LD-12


def _beta(n: Norm) -> float:
    return n.beta if math.isfinite(n.beta) else 1.0


def _shortable(n: Norm | None, listed: Collection[str]) -> bool:
    """``listed``: securities on Reg SHO's threshold list, which nobody lends."""
    return _member(n, SHORTS) and n.pc > CHEAP and n.security_id not in listed


def may_rise(n: Norm, high: float, low: float, spy: tuple[float, float]) -> bool:
    """Could LD-12 have taken it, with this high and low of the session and these least and largest returns of SPY since the
    open? It opened no lower than its low, and no lower than 3% down."""
    start = max(low, (1 - CALM) * n.ref - n.dps)
    least = min(_beta(n) * r for r in spy)
    return _member(n, SHORTS) and n.pc > CHEAP and not n.ssr_prev and high / start - 1 - least >= max(ROSE, SIGMAS * n.sigma)


def since_open(p: Path, o: Opened, t: int) -> float:
    """The return since the opening auction; NaN before it, or before the first trade."""
    return p.at(t) / o.price - 1 if o.t <= t and o.price > 0 else math.nan


def rise(n: Norm, p: Path, o: Opened, spy: tuple[Path, Opened], reach: int) -> tuple[float, float] | None:
    """The first time at which it is up by enough, and by how much more than beta x SPY. None: it may still come; at infinity: not
    in this session."""
    if not abs((o.price + n.dps) / n.ref - 1) <= CALM:
        return math.inf, math.nan
    shut = p.under(SSR * n.ref)  # no short from there on
    for t in range(RISE_FROM, reach + 1, GRID):
        if shut is not None and shut < t:
            return math.inf, math.nan
        x = since_open(p, o, t) - _beta(n) * since_open(*spy, t)
        if x >= ROSE and x >= SIGMAS * n.sigma:
            return t, x
    return None


def risers(days: Sequence[date], news: News, names: Mapping[str, Norm], spy: Norm, text: Mapping[str, Sequence[Link]],
           listed: Collection[str], seen: Seen, at: int) -> Decided:  # fmt: skip
    """LD-12, whatever is due by minute ``at``: short a stock when it is first up 5% and three daily volatilities since the opening
    auction, net of beta x SPY, on the five-minute grid from 10:00 to 15:00. It opened within 3% of the previous close, and there
    is no article or 8-K since; a name with one is done for the day all the same. At least four of its ten nearest by the text of
    the annual reports (``text``) must have a price: with their median the decision says whether it rises alone, and both
    kinds are traded. Hedged with the fund of its own industry, out at the next article or 8-K (:func:`leaving`) or the close."""
    reach, out, quiet = _reach(seen, at, RISE_FROM, RISE_LAST), Decided([], set()), _Quiet(days, news)
    if (reach := min(reach, seen.until) // GRID * GRID) < RISE_FROM:
        return out

    def lacks(n: Norm, t: int) -> list[Need]:
        p, o = seen.paths.get(n.security_id), seen.opens.get(n.security_id)
        return [Need(k, n.symbol) for k, no in (("bars", p is None or p.until < t), ("open", o is None)) if no]

    if lack := lacks(spy, reach):
        return Decided([], set(lack))
    index = seen.paths[spy.security_id], seen.opens[spy.security_id]
    for i, p in seen.paths.items():
        n = names.get(i)
        if not _shortable(n, listed) or n.ssr_prev:
            continue
        if (o := seen.opens.get(i)) is None:
            out.missing.add(Need("open", n.symbol))
            continue
        if (hit := rise(n, p, o, index, min(reach, p.until))) is None and p.until < reach:
            out.missing.add(Need("bars", n.symbol))
        t, x = hit or (math.inf, math.nan)
        if t > reach:
            continue
        if (q := quiet.by(i, t)) is None:
            out.missing.add(Need("news", n.symbol))
        if not q:
            continue
        near = [names[k.peer] for k in text.get(i, ()) if _member(names.get(k.peer), 10**6)]
        if len(near) < PEERS:
            continue
        if lack := [x for m in near for x in lacks(m, t)]:
            out.missing.update(lack)
            continue
        moves = (since_open(seen.paths[m.security_id], seen.opens[m.security_id], t) - _beta(m) * since_open(*index, t) for m in near)
        moves = [y for y in moves if math.isfinite(y)]
        if len(moves) < PEERS:
            continue
        (hedge, ratio), peers = _fund(n), statistics.median(moves)
        inputs = {"rose": x, "peers": peers, "lone": peers < LONE * x, "edge": EDGE["LD-12"]}
        out.trades.append(Decision("LD-12", i, n.symbol, days[-1], -1, t, "market", hedge, LD12, inputs, ratio=ratio))
    out.missing.update(Need("bars", names[i].symbol) for i in seen.blind if _shortable(names.get(i), listed))
    return out


class Held(Protocol):
    """``journal.Lot``."""

    id: str
    label: str
    symbol: str


def leaving(days: Sequence[date], events: Iterable[NewsEvent], names: Mapping[str, Norm], lots: Iterable[Held],
            at: int) -> set[str]:  # fmt: skip
    """The lots of LD-12 that leave now: there is an article or 8-K on the stock since the previous close. There was none by the
    decision, so it is a new one, or one that reached us late: a riser with news is not the trade. Old news can
    hide an item, but that holds nobody back: what is known decides, at any time."""
    since, s = _closed(days), days[-1]
    told = {e.security_id for e in events if e.kind in ("article", "8-K") and since < minute_known(e.at, s) <= at}
    told = {names[i].symbol for i in told if i in names}
    return {q.id for q in lots if q.label == "LD-12" and q.symbol in told}


# --------------------------------------------------------------------------- ST-02


def _places(names: Mapping[str, Norm], share: Mapping[str, float]) -> dict[str, float]:
    """The place of each name by ``share`` among those of like size that have it, from 0 to 1; equal ones share theirs."""
    out = {}
    for lo, hi in SIZES:
        x = sorted((share[i], i) for i, n in names.items() if _member(n, hi) and n.rank >= lo and math.isfinite(share.get(i, math.nan)))
        at = defaultdict(list)
        for k, (v, _) in enumerate(x):
            at[v].append(k)
        if len(x) > 1:
            out |= {i: statistics.fmean(at[v]) / (len(x) - 1) for v, i in x}
    return out


def deepest(days: Sequence[date], names: Mapping[str, Norm], last: Mapping[str, float], share: Mapping[str, float],
            listed: Collection[str]) -> Decided:  # fmt: skip
    """ST-02 at 09:25: short in the opening auction those of the twenty deepest gaps of the market, 2% down at least, that private
    investors trade more than nearly all names of their size do. News do not matter. ``last``: the last pre-market prices (NaN: no
    trade, no gap), of all that can be shorted; ``share``: ``flow.Flow.share``, the part of private investors in the volume of
    the last twenty sessions. Hedged with the fund of its own industry, out at the close.

    Names without an answer may all be deeper than the others. So only those who are among the twenty even then are decided:
    asked again with more prices, the rule adds names and takes none back."""
    able = sorted((i for i, n in names.items() if _shortable(n, listed)))
    out = Decided([], {Need("last", names[i].symbol) for i in able if names[i].symbol not in last})
    gaps = sorted((g, i) for i in able if (g := last.get(names[i].symbol, math.nan) / names[i].pc - 1) <= -GAP)
    place = _places(names, share)
    for k, (g, i) in enumerate(gaps[: max(DEEPEST - len(out.missing), 0)]):
        if place.get(i, 0.0) >= HOUSEHOLD:
            n, (hedge, ratio) = names[i], _fund(names[i])
            inputs = {"gap": g, "place": k + 1, "household": place[i], "last": last[n.symbol], "edge": EDGE["ST-02"]}
            out.trades.append(Decision("ST-02", i, n.symbol, days[-1], -1, LAST_OPEN, "open", hedge, ST02, inputs, ratio=ratio))
    return out
