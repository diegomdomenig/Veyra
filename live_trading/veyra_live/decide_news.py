"""The news rules, as pure functions: inputs in, decisions out. Nothing is loaded here.

They follow the variants of ``r3_confirm.PLAN`` in ``src/veyra/research/intraday/rules/`` exactly:

========  ===============================  =======================  =====  ===================
EV122     :func:`ratings`                  ``f142_rating_changes``  09:25  "ranks 1001-2000"
EV39      :func:`guidance`                 ``f124_guidance``        09:25  "overnight, open to next close"
EV12      :func:`quiet_news`               ``f103_premarket_news``  09:45  "to the close"
LL58      :func:`fade`                     ``f02_gap``              09:35  "main: daily z2.5 heavy auction, 10:30"
========  ===============================  =======================  =====  ===================

**Missing is not "none".** An input is a mapping by symbol. An answer that says "nothing there" is in it
(a NaN price, ``Opened()``, 0 dollars) and the rules treat it as the research does, mostly as no
trade. A symbol that is *not* in it was never asked for or failed: no decision is taken on that name, and
``Decided.missing`` says what is needed. So the caller starts with empty mappings, fetches what
is missing, and calls again until nothing is; what still fails at the deadline is an alert. News that does
not cover the whole window raises :class:`Stale`.

``replay.py`` compares the decisions with the research engine's trades.
"""

from __future__ import annotations

import math
from collections.abc import Callable, Iterable, Mapping, Sequence
from dataclasses import dataclass
from datetime import date, datetime
from typing import NamedTuple

from .decide import _hedged, expected_gap
from .model import LAST_OPEN, Decision, Exit, NewsEvent, Norm, minute_known

FADE_AT, QUIET_AT = 5, 15  # 09:35, 09:45
PRE = -330  # 04:00, the start of the pre-market
EVENING = -810  # 20:00 of the calendar day before
RATED = 1000, 2000  # EV122's ranks
UNIVERSE, LARGE = 2000, 1000
REPORTED = 5  # sessions after results in which guidance is no news
NIGHTS = 1.0  # EV39: least gap over a normal night
NEWS_NIGHTS = 1.5  # EV12: the same
QUIET = 0.002  # EV12: pre-market dollars after the news over a normal day's, below
DAYS = 2.5  # LL58: gap over a normal day, above
HEAVY = 1.5  # LL58: least opening auction over its median
SSR = 0.9 * (1 + 1e-6)  # Rule 201: this share of the previous close or less


@dataclass(frozen=True)
class ExitAt(Exit):
    """Leaves at the market from minute ``at`` after 09:30, not in the closing auction."""

    at: int


EV122 = (Exit("EV122", 1.0, 0),)
EV39 = (Exit("EV39", 1.0, 1),)
EV12 = (Exit("EV12", 1.0, 0),)
LL58 = (ExitAt("LL58", 1.0, 0, 60),)


class Stale(RuntimeError):
    """The news does not cover the time a rule looks at."""


@dataclass(frozen=True)
class News:
    """Events: all there are of those published from ``since`` to ``to``, and maybe others. ``to`` is
    when the feed last knew everything (``Health.last_poll``), so a feed that fails makes it old."""

    events: Sequence[NewsEvent]
    since: datetime
    to: datetime


@dataclass(frozen=True)
class Opened:
    """How a name opened. The default says: asked, and not open yet."""

    price: float = math.nan  # of the opening auction; without one, the session's first trade
    t: int = (
        10_000  # minutes after 09:30 from which it is known: of the print, rounded up, at least 1
    )
    shares: float = math.nan  # in the auction
    auction: bool = False  # ``price`` is the auction's


class Need(NamedTuple):
    """An input that is not there: ``symbol`` in the mapping ``what`` (``dollars``: from minute ``t``)."""

    what: str  # last, dollars, opened, price; norm: the ETF has no norms
    symbol: str
    t: int = 0


class Decided(NamedTuple):
    trades: list[Decision]
    missing: set[Need]


# --------------------------------------------------------------------------- shared steps


def _closed(days: Sequence[date], back: int = 0) -> int:
    """16:00 of the session ``back`` before the previous one, in minutes after 09:30 of ``days[-1]``."""
    return 390 - 1440 * (days[-1] - days[-2 - back]).days


def _known(days: Sequence[date], news: News, t: int, back: int = 0) -> list[tuple[int, NewsEvent]]:
    """(minute, event) of what became known after that 16:00 and by minute ``t``, in order. Of two in one
    minute the smaller ``ref`` (as text) is first, like in the research."""
    s, lo = days[-1], _closed(days, back)
    if minute_known(news.since, s) > lo or minute_known(news.to, s) < t:
        raise Stale(f"news from {news.since} to {news.to} is not enough for minute {t} of {s}")
    x = [(minute_known(e.at, s), e) for e in news.events]
    return sorted((q for q in x if lo < q[0] <= t), key=lambda q: (q[0], q[1].ref))


def _first(events: Iterable[tuple[int, NewsEvent]], names: Mapping[str, Norm], lo: int, hi: int,
           ) -> list[tuple[Norm, int, NewsEvent]]:  # fmt: skip
    """The first event of each member with a rank in [lo, hi)."""
    seen: dict[str, tuple[int, NewsEvent]] = {}
    for t, e in events:
        seen.setdefault(e.security_id, (t, e))
    x = [(names[k], *v) for k, v in seen.items() if k in names]
    return [q for q in x if q[0].member and lo <= q[0].rank < hi]


def _over(a: float, b: float) -> float:
    """a / b as numpy has it: a zero norm gives an infinite ratio, not an error."""
    if b:
        return a / b
    return math.copysign(math.inf, a) if a else math.nan


def _lacks(what: str, x: Mapping[str, object], n: Norm, etf: Mapping[str, Norm], sector: bool = True,
           ) -> list[Need]:  # fmt: skip
    """What ``x`` does not say of a name and the ETFs it is compared with."""
    hedges = [s for s in (n.sector if sector else None, "SPY") if s]
    if lost := [Need("norm", s) for s in hedges if s not in etf]:
        return lost
    return [Need(what, q.symbol) for q in (n, *(etf[s] for s in hedges)) if q.symbol not in x]


def _rest(n: Norm, ret: Callable[[Norm], float], etf: Mapping[str, Norm], sector: bool) -> float:
    """``ret`` of a name less beta x its sector ETF's (SPY's if that is unknown, or not ``sector``)."""
    if sector and n.sector:
        g = _hedged(ret(n), n.beta_sec, ret(etf[n.sector]))
        if math.isfinite(g):
            return g
    return _hedged(ret(n), n.beta, ret(etf["SPY"]))


def _night(opened: Mapping[str, Opened], t: int) -> Callable[[Norm], float]:
    """The return from the previous close to the opening price, dividend included, if known at ``t``."""

    def ret(n: Norm) -> float:
        o = opened[n.symbol]
        return _over(o.price + n.dps, n.ref) - 1 if o.t <= t else math.nan

    return ret


def _sign(x: float) -> int:
    return 1 if x > 0 else -1


def _of(e: NewsEvent, **kw) -> dict:
    return {"ref": e.ref, "kind": e.kind, "tag": e.tag, "published": e.at.isoformat(),
            "seen": e.seen.isoformat() if e.seen else None, **kw}  # fmt: skip


def barred(d: Decision, n: Norm, low: float) -> bool:
    """Rule 201 on a short: the name fell 10% on the day before, or today before the decision (``low``: the
    lowest price of the regular minutes before ``d.t``, NaN if none). The research engine leaves
    these out after the rule has decided; so should the caller, as a skipped decision."""
    return d.side < 0 and (n.ssr_prev or (d.t > 0 and low <= SSR * n.ref))


# --------------------------------------------------------------------------- the rules
#
# ``days``: sessions in a row that end with the one traded (at least 2, for ``guidance`` 7);
# ``names``: its norms by security id; ``etf``: those of the ETFs by ticker.


def ratings(days: Sequence[date], news: News, names: Mapping[str, Norm], etf: Mapping[str, Norm],
            last: Mapping[str, float]) -> Decided:  # fmt: skip
    """EV122 at 09:25: with the first rating change since the previous close, if the expected gap has its
    sign and no results came out in that time. ``last``: the last pre-market price from 04:00 to
    09:25 (NaN: no trade, and then none here)."""
    ev, out = _known(days, news, LAST_OPEN), Decided([], set())
    results = {e.security_id for _, e in ev if e.kind == "release"}
    for n, _, e in _first((q for q in ev if q[1].kind == "rating" and q[1].side), names, *RATED):
        if n.security_id in results:
            continue
        if lacks := _lacks("last", last, n, etf):
            out.missing.update(lacks)
            continue
        g = expected_gap(n, last, etf)
        if g * e.side > 0:
            out.trades.append(Decision("EV122", n.security_id, n.symbol, days[-1], e.side, LAST_OPEN,
                                       "open", n.sector or "SPY", EV122, _of(e, gap=g)))  # fmt: skip
    return out


def guidance(days: Sequence[date], news: News, names: Mapping[str, Norm], etf: Mapping[str, Norm],
             last: Mapping[str, float]) -> Decided:  # fmt: skip
    """EV39 at 09:25: a guidance story since the previous close, no results since then (nor an 8-K with
    item 2.02) or in the five sessions before: with an expected gap of at least one normal
    night. ``news`` must reach back over those sessions (results only, the rest since the previous close);
    ``last`` as in :func:`ratings`."""
    ev, new, out = _known(days, news, LAST_OPEN, REPORTED), _closed(days), Decided([], set())
    results = {e.security_id for t, e in ev
               if e.kind == "release" or (e.kind == "8-K" and e.flag and t > new)}  # fmt: skip
    told = (q for q in ev if q[0] > new and q[1].kind == "story" and q[1].tag == "guidance")
    for n, _, e in _first(told, names, 0, UNIVERSE):
        if n.security_id in results:
            continue
        if lacks := _lacks("last", last, n, etf):
            out.missing.update(lacks)
            continue
        z = _over(expected_gap(n, last, etf), n.sig_on)
        if abs(z) >= NIGHTS:
            out.trades.append(Decision("EV39", n.security_id, n.symbol, days[-1], _sign(z), LAST_OPEN,
                                       "open", n.sector or "SPY", EV39, _of(e, z=z)))  # fmt: skip
    return out


def quiet_news(days: Sequence[date], news: News, names: Mapping[str, Norm], etf: Mapping[str, Norm],
               dollars: Mapping[tuple[str, int], float], opened: Mapping[str, Opened],
               price: Mapping[str, float]) -> Decided:  # fmt: skip
    """EV12 at 09:45: a first story or an 8-K since 20:00 that the pre-market hardly traded, a gap of at
    least 1.5 normal nights at the open and a first quarter of an hour that goes on in its direction.

    ``dollars``: by (symbol, minute), the dollars traded from that minute to 09:25, 0 if none; the minute is
    the start of the 5 minutes in which the news became known. They can be asked for from 09:25 on.
    ``price``: the last trade before 09:45, NaN if none."""
    ev, out = _known(days, news, LAST_OPEN), Decided([], set())
    fresh = (q for q in ev if q[0] >= EVENING
             and (q[1].kind == "8-K" or (q[1].kind == "story" and q[1].flag)))  # fmt: skip
    night = _night(opened, QUIET_AT)

    def since(n: Norm) -> float:
        o = opened[n.symbol]
        return _over(price[n.symbol], o.price) - 1 if o.t <= QUIET_AT else math.nan

    for n, t, e in _first(fresh, names, 0, UNIVERSE):
        key = n.symbol, max(t - PRE, 0) // 5 * 5 + PRE
        if key[1] < LAST_OPEN and key not in dollars:
            out.missing.add(Need("dollars", *key))
            continue
        part = _over(dollars[key] if key[1] < LAST_OPEN else 0.0, n.adv)
        if not part < QUIET:
            continue
        if lacks := _lacks("opened", opened, n, etf, False) + _lacks("price", price, n, etf, False):
            out.missing.update(lacks)
            continue
        z = _over(_rest(n, night, etf, False), n.sig_on)
        if abs(z) >= NEWS_NIGHTS and _rest(n, since, etf, False) * z > 0:
            out.trades.append(Decision("EV12", n.security_id, n.symbol, days[-1], _sign(z), QUIET_AT,
                                       "market", "SPY", EV12, _of(e, z=z, part=part)))  # fmt: skip
    return out


def fade(days: Sequence[date], news: News, names: Mapping[str, Norm], etf: Mapping[str, Norm],
         opened: Mapping[str, Opened]) -> Decided:  # fmt: skip
    """LL58 at 09:35: against a gap over 2.5 normal days of one of the 1,000 most traded names, if its opening
    auction was at least 1.5 times normal and there is no news on it since the previous close: no article
    of any kind (lists of movers too) and no 8-K, amended ones included."""
    ev, out = _known(days, news, FADE_AT), Decided([], set())
    # "article" is any article or 8-K, amended ones too; the other kinds count even without theirs
    told = {e.security_id for _, e in ev if e.kind != "release"}
    night = _night(opened, FADE_AT)
    for n in names.values():
        if not (n.member and 0 <= n.rank < LARGE) or n.security_id in told:
            continue
        if lacks := _lacks("opened", opened, n, etf):
            out.missing.update(lacks)
            continue
        o = opened[n.symbol]
        size = _over(o.shares, n.open_vol20)
        if not (o.auction and o.t <= FADE_AT and HEAVY <= size < math.inf):
            continue
        z = _over(_rest(n, night, etf, True), n.sigma)
        if abs(z) > DAYS:
            out.trades.append(Decision("LL58", n.security_id, n.symbol, days[-1], -_sign(z), FADE_AT,
                                       "market", n.sector or "SPY", LL58, {"z": z, "size": size}))  # fmt: skip
    return out
