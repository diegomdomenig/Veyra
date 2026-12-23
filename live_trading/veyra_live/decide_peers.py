"""The three trades between linked companies, as pure functions: inputs in, decisions out. Nothing is loaded here.

They follow three variants in ``src/veyra/research/intraday/rules/`` exactly:

=====  ===================================  =======================================================
LL25   ``f67``, "evening reports, larger    A company reported last evening and has moved two daily volatilities:
       reporter"                            its ten nearest peers by text that are smaller, the same way.
LL21   ``f67``, "opening auction, blind"    One of the 300 most traded names moved 4% after hours yesterday and
                                            is still on that side: its ten nearest peers.
L-04   ``f301``, "main: limit at a third"   A company with news of its own has moved two daily volatilities: names
                                            linked to it in two lists, at a limit of a third of the implied move.
=====  ===================================  =======================================================

All are decided at 09:25 with the last pre-market prices, enter in the opening auction and leave in the closing auction. A
move is always less beta x SPY's. What a source implies for a peer is the slope of the peer on it x its move.
LL21 gives way to LL25 in the same stock on the same side.

**Missing is not "none"**, as in ``decide_news.py``: what is not in ``last``, ``current`` or ``evening`` was never asked for or failed.
It is in ``Decided.missing``, and peers of a source without a known price are not decided, for the price could turn
them round. A NaN is an answer: no trade before 09:25, so no source.

**Later news.** Research decides once, with what was public by 09:24. Asked again with a later ``until`` and the decisions
``made`` so far, :func:`decide` returns those unchanged and adds only new ones: an order for the opening auction cannot
be taken back. So a peer whose own news comes after its order keeps it, though with that news a minute earlier it would
have had none; one not decided yet gets none. A second source changes neither the limit nor the side of a
decision that is made. LL25 in a stock that LL21 has taken already on that side is left out. What rests on a source with news
after 09:24 is marked ``late`` and judged by ``current`` prices: research has no such trades.
"""

from __future__ import annotations

import math
from collections import defaultdict
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass, field
from datetime import date
from typing import NamedTuple

from .decide import _hedged
from .decide_news import Decided, Need, News, _closed, _known, _over, _sign
from .links import Link, Links
from .model import LAST_OPEN, Decision, Exit, NewsEvent, Norm

UNIVERSE = 2000
EVENING = -600  # 23:30 of the day before: results until then are last evening's
MOVED = 2.0  # daily volatilities: a source's move, at least
NIGHTS = 1.5  # L-04: normal nights, the same
IMPLIED = 0.25  # daily volatilities: what is implied for a peer, at least
SHARE = 1 / 3  # L-04: of the implied move, at which the limit stands
LARGE, AFTER_HOURS, ACTIVE = 300, 0.04, 8  # LL21: ranks, least move, 5-minute stretches with a trade
CLASSES = {0: "results last evening", 1: "results this morning", 2: "guidance", 3: "rating", 4: "FDA", 5: "deal",
           6: "other news"}  # fmt: skip
OWN = {"release", "story", "8-K", "rating", "offering", "13D", "article"}  # L-04: any of it and a peer is not quiet
# No live feed has offerings and 13Ds: 4 names a session among all stocks have one of them and nothing else

# Gross profit of a trade in bp on 2012-2021 by rank (below 500, below 1000, the rest), as research published it. For L-04
# by implied move, from 0.75 daily volatilities on and below (that is what the published totals leave), with the share
# of the orders that filled.
EDGE = {"LL25": (5.5, 23.2, 40.0), "LL21": (14.6, 30.9, 41.8)}
BIG = 0.75
EDGE_BIG, FILLS_BIG = (12.5, 28.5, 44.7), 0.89
EDGE_SMALL, FILLS_SMALL = (11.3, 17.6, 20.6), 0.72


class Evening(NamedTuple):
    """How a name traded from 16:00 to 20:00 of the previous session, as traded, not adjusted."""

    last: float  # NaN: no trade
    close: float  # the official one of that session
    active: int  # 5-minute stretches with a trade


@dataclass(frozen=True)
class Morning:
    """All that is known. ``days``: sessions in a row that end with the one traded, at least 3; ``news`` reaches back to
    16:00 of the session before the previous one (results; the rest since the previous close); ``names``: norms by
    security id; ``spy``: SPY's; ``last``: the last pre-market prices from 04:00 to 09:25 by symbol; ``evening``: by symbol;
    ``until``: the minute after 09:30 by which an item has to be known; ``current``: prices from after 09:25."""

    days: Sequence[date]
    news: News
    names: Mapping[str, Norm]
    spy: Norm
    links: Links
    last: Mapping[str, float]
    evening: Mapping[str, Evening]
    until: int = LAST_OPEN
    current: Mapping[str, float] = field(default_factory=dict)

    def gap(self, n: Norm, late: bool = False) -> float:
        """From the price a quiet night would give to the one expected at the open."""
        return _over((self.current if late else self.last).get(n.symbol, math.nan), n.pc) - 1

    def lacks(self, n: Norm, late: bool = False) -> set[Need]:
        """The prices without which the move of a source is not known."""
        what, x = ("current", self.current) if late else ("last", self.last)
        return {Need(what, q.symbol) for q in (n, self.spy) if q.symbol not in x}


class Source(NamedTuple):
    norm: Norm
    move: float  # less beta x SPY's
    why: str
    ref: str = ""
    known: int = LAST_OPEN  # minute

    @property
    def late(self) -> bool:
        return self.known > LAST_OPEN


class Implied(NamedTuple):
    source: Source
    link: Link
    move: float


def _moved(m: Morning, n: Norm, late: bool = False) -> float:
    return _hedged(m.gap(n, late), n.beta, m.gap(m.spy, late))


def _spread(sources: Iterable[Source], links: Mapping[str, tuple[Link, ...]]) -> dict[str, list[Implied]]:
    """What the sources imply by peer. Pairs that move against each other are left out."""
    out = defaultdict(list)
    for s in sources:
        for x in links.get(s.norm.security_id, ()):
            if x.beta > 0 and x.peer != s.norm.security_id:
                out[x.peer].append(Implied(s, x, x.beta * s.move))
    return out


def _tier(n: Norm) -> int:
    return (n.rank >= 500) + (n.rank >= 1000)


def _traded(n: Norm | None) -> bool:
    return n is not None and n.member and 0 <= n.rank < UNIVERSE


def _minute(x: Iterable[Implied]) -> int:
    """The minute of the decision: 09:25, or when the last news it rests on was known."""
    return max(LAST_OPEN, *(i.source.known for i in x))


def _of(x: Iterable[Implied], **kw) -> dict:
    """What a person needs to check a decision."""
    kw["from"] = [{"symbol": i.source.norm.symbol, "why": i.source.why, "ref": i.source.ref, "minute": i.source.known,
             "move": i.source.move, "beta": i.link.beta, "lists": list(i.link.kinds)} for i in x]  # fmt: skip
    return kw | ({"late": True} if any(i.source.late for i in x) else {})


def _simple(m: Morning, trade: str, implied: Mapping[str, list[Implied]], out: set[str]) -> list[Decision]:
    """LL25 and LL21: the peers not in ``out`` with the mean of what their sources imply."""
    ds = []
    for k, x in implied.items():
        n = m.names.get(k)
        if not _traded(n) or k in out:
            continue
        want = sum(i.move for i in x) / len(x)
        if abs(want) >= IMPLIED * n.sigma:
            ds.append(Decision(trade, k, n.symbol, m.days[-1], _sign(want), _minute(x), "open", n.sector or "SPY",
                               (Exit(trade, 1.0, 0),), _of(x, implied=want, sigma=n.sigma, edge=EDGE[trade][_tier(n)])))  # fmt: skip
    return ds


def _reports(m: Morning, told: Iterable[tuple[int, NewsEvent]], missing: set[Need]) -> list[Decision]:
    """LL25."""
    first: dict[str, tuple[int, NewsEvent]] = {}
    out, new = set(), _closed(m.days)
    for t, e in told:
        if e.kind == "release":
            out.add(e.security_id)  # now or in the session before
            if t > new:
                first.setdefault(e.security_id, (t, e))
    sources = []
    for k, (t, e) in first.items():
        n, near = m.names.get(k), m.links.text.get(k, ())
        if n is None or t >= EVENING or not near:
            continue
        if lacks := m.lacks(n):
            missing |= lacks
            out.update(x.peer for x in near)
            continue
        r = _moved(m, n)
        if abs(_over(r, n.sigma)) >= MOVED:
            sources.append(Source(n, r, "results last evening", e.ref, t))
            # a peer is out if one of those that moved is not larger, whatever their slope
            out.update(x.peer for x in near if not (x.peer in m.names and m.names[x.peer].mcap < n.mcap))
    return _simple(m, "LL25", _spread(sources, m.links.text), out)


def _after_hours(m: Morning, told: Iterable[tuple[int, NewsEvent]], missing: set[Need]) -> list[Decision]:
    """LL21."""
    new = _closed(m.days)
    out = {e.security_id for t, e in told if e.kind == "release" and t > new}
    sources = []
    for k, n in m.names.items():
        near = m.links.text.get(k, ())
        if not (n.member and 0 <= n.rank < LARGE and near):
            continue
        if n.symbol not in m.evening:
            missing.add(Need("evening", n.symbol))
            out.update(x.peer for x in near)
            continue
        q = m.evening[n.symbol]
        a = _over(q.last, q.close) - 1 if q.active >= ACTIVE else math.nan
        if not abs(a) >= AFTER_HOURS:
            continue
        if lacks := m.lacks(n):
            missing |= lacks
            out.update(x.peer for x in near)
            continue
        if (r := _moved(m, n)) * a > 0:
            sources.append(Source(n, r, f"{a:+.1%} after hours"))
    return _simple(m, "LL21", _spread(sources, m.links.text), out)


def _class(t: int, e: NewsEvent) -> int | None:
    """What kind of news a source of L-04 has; the lowest counts. None: no news for this trade."""
    if e.kind == "release" or (e.kind == "8-K" and e.flag):
        return 0 if t < EVENING else 1
    story = e.kind == "story" and e.tag != "earnings"
    if story and e.tag == "guidance":
        return 2
    if e.kind == "rating":
        return 3
    if story and e.tag == "fda":
        return 4
    if (story and e.tag == "m&a") or (e.kind in ("story", "8-K") and "1.01" in e.tag):
        return 5
    return 6 if (story and e.flag) or e.kind == "8-K" else None


def _linked(m: Morning, told: Iterable[tuple[int, NewsEvent]], missing: set[Need]) -> list[Decision]:
    """L-04."""
    first: dict[str, tuple[int, int, NewsEvent]] = {}
    out, new = set(), _closed(m.days)
    for t, e in told:
        if e.kind == "release" or (t > new and e.kind in OWN):
            out.add(e.security_id)
        if t > new and (c := _class(t, e)) is not None and (e.security_id not in first or c < first[e.security_id][0]):
            first[e.security_id] = c, t, e
    sources = []
    for k, (c, t, e) in first.items():
        n, near = m.names.get(k), m.links.both.get(k, ())
        if not _traded(n) or not near:
            continue
        late = t > LAST_OPEN
        if lacks := m.lacks(n, late):
            missing |= lacks
            out.update(x.peer for x in near)
            continue
        r = _moved(m, n, late)
        if abs(_over(r, n.sig_on)) >= NIGHTS and abs(_over(r, n.sigma)) >= MOVED:
            sources.append(Source(n, r, CLASSES[c], e.ref, t))
    ds = []
    for k, x in _spread(sources, m.links.both).items():
        n = m.names.get(k)
        if not _traded(n) or k in out or not n.sigma > 0:
            continue
        # each source counts as often as there are lists that have the pair
        y = sum(len(i.link.kinds) * i.move / n.sigma for i in x) / sum(len(i.link.kinds) for i in x)
        if not abs(y) >= IMPLIED:
            continue
        spy = m.gap(m.spy, any(i.source.late for i in x))
        limit = n.pc * (1 + (n.beta if math.isfinite(n.beta) else 1.0) * spy + SHARE * y * n.sigma)
        ratio = min(max(n.beta_sec if math.isfinite(n.beta_sec) else 1.0, 0.0), 3.0)
        edge, fills = (EDGE_BIG, FILLS_BIG) if abs(y) >= BIG else (EDGE_SMALL, FILLS_SMALL)
        inputs = _of(x, implied=y * n.sigma, sigma=n.sigma, pc=n.pc, beta=n.beta, spy=spy, edge=edge[_tier(n)] * fills)
        ds.append(Decision("L-04", k, n.symbol, m.days[-1], _sign(y), _minute(x), "open", n.sector or "SPY",
                           (Exit("L-04", 1.0, 0),), inputs, limit, ratio))  # fmt: skip
    return ds


def decide(m: Morning, made: Iterable[Decision] = ()) -> Decided:
    """All three trades: the decisions ``made`` before, unchanged, and the new ones; and which prices are
    still missing. ``edge`` in their inputs: gross bp an order may be expected to earn, for the order of sending."""
    if m.links.session != m.days[-1]:
        raise ValueError(f"links of {m.links.session} for the session {m.days[-1]}")
    made = list(made)
    told, missing = _known(m.days, m.news, m.until, 1), set()
    have = {(d.trade, d.security_id) for d in made}
    of = {k: {(d.security_id, d.side) for d in made if d.trade == k} for k in ("LL25", "LL21")}
    ll25 = [d for d in _reports(m, told, missing) if (d.security_id, d.side) not in of["LL21"]]
    of["LL25"] |= {(d.security_id, d.side) for d in ll25}
    ll21 = [d for d in _after_hours(m, told, missing) if (d.security_id, d.side) not in of["LL25"]]
    new = [d for d in (*ll25, *ll21, *_linked(m, told, missing)) if (d.trade, d.security_id) not in have]
    return Decided(made + new, missing)
