"""The news rule, as a pure function: inputs in, decisions out. Nothing is loaded here.

It follows its variant of ``r3_confirm.PLAN`` in ``src/veyra/research/intraday/rules/`` exactly:

========  ===============================  =======================  =====  ===================
EV39      :func:`guidance`                 ``f124_guidance``        09:25  "overnight, open to next close"
========  ===============================  =======================  =====  ===================

**Missing is not "none".** An input is a mapping by symbol. An answer that says "nothing there" is in it
(a NaN price) and the rule treats it as the research does, as no trade. A symbol that is *not* in it was never
asked for or failed: no decision is taken on that name, and ``Decided.missing`` says what is needed. So the
caller starts with empty mappings, fetches what is missing, and calls again until nothing is; what still
fails at the deadline is an alert. News that does not cover the whole window raises :class:`Stale`.

**News of the last minutes.** The research knows nothing published after 09:24. With a later ``until`` an item of
these minutes is decided on too, and marked ``late`` in the inputs, so that these trades can be judged apart.

``replay.py`` compares the decisions with the research engine's trades.
"""

from __future__ import annotations

import math
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass
from datetime import date, datetime
from typing import NamedTuple

from .decide import expected_gap
from .model import LAST_OPEN, Decision, Exit, NewsEvent, Norm, minute_known, whole_until

UNIVERSE = 2000
REPORTED = 5  # sessions after results in which guidance is no news
NIGHTS = 1.0  # EV39: least gap over a normal night
SSR = 0.9 * (1 + 1e-6)  # Rule 201: this share of the previous close or less

EV39 = (Exit("EV39", 1.0, 1),)


class Stale(RuntimeError):
    """The news does not cover the time a rule looks at."""


@dataclass(frozen=True)
class News:
    """Events: all there are of those published from ``since`` to ``to``, and maybe others. ``to`` is
    when the feed last knew everything (``Health.last_poll``), so a feed that fails makes it old."""

    events: Sequence[NewsEvent]
    since: datetime
    to: datetime


class Need(NamedTuple):
    """An input that is not there: ``symbol`` in the mapping ``what``."""

    what: str  # last, current; norm: the ETF has no norms
    symbol: str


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
    to = whole_until(news.to, s) if t <= LAST_OPEN else minute_known(news.to, s)  # later minutes are taken as far as they are read
    if minute_known(news.since, s) > lo or to < t:
        raise Stale(f"news from {news.since} to {news.to} is not enough for minute {t} of {s}")
    x = [(minute_known(e.at, s), e) for e in news.events]
    return sorted((q for q in x if lo < q[0] <= t), key=lambda q: (q[0], q[1].ref))


def _first(events: Iterable[tuple[int, NewsEvent]], names: Mapping[str, Norm]) -> list[tuple[Norm, int, NewsEvent]]:
    """The first event of each member of the universe."""
    seen: dict[str, tuple[int, NewsEvent]] = {}
    for t, e in events:
        seen.setdefault(e.security_id, (t, e))
    x = [(names[k], *v) for k, v in seen.items() if k in names]
    return [q for q in x if q[0].member and 0 <= q[0].rank < UNIVERSE]


def _over(a: float, b: float) -> float:
    """a / b as numpy has it: a zero norm gives an infinite ratio, not an error."""
    if b:
        return a / b
    return math.copysign(math.inf, a) if a else math.nan


def _lacks(what: str, x: Mapping[str, float], n: Norm, etf: Mapping[str, Norm]) -> list[Need]:
    """What ``x`` does not say of a name and the ETFs it is compared with."""
    hedges = [s for s in (n.sector, "SPY") if s]
    if lost := [Need("norm", s) for s in hedges if s not in etf]:
        return lost
    return [Need(what, q.symbol) for q in (n, *(etf[s] for s in hedges)) if q.symbol not in x]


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


# --------------------------------------------------------------------------- the rule


def guidance(days: Sequence[date], news: News, names: Mapping[str, Norm], etf: Mapping[str, Norm],
             last: Mapping[str, float], until: int = LAST_OPEN, current: Mapping[str, float] | None = None,
             ) -> Decided:  # fmt: skip
    """EV39 at 09:25: a guidance story since the previous close, no results since then (nor an 8-K with
    item 2.02) or in the five sessions before: with an expected gap of at least one normal
    night. ``days``: sessions in a row that end with the one traded, at least 7; ``names``: its norms by
    security id; ``etf``: those of the ETFs by ticker. ``news`` must reach back over those sessions (results only,
    the rest since the previous close). ``last``: the last pre-market price from 04:00 to 09:25 (NaN: no trade).

    ``until``: the minute after 09:30 by which an item has to be known, one minute after it was published. A story
    known after 09:25 is judged by ``current``, prices from after it: the last ones before 09:25 do not know it."""
    ev, new, out = _known(days, news, until, REPORTED), _closed(days), Decided([], set())
    results = {e.security_id for t, e in ev
               if e.kind == "release" or (e.kind == "8-K" and e.flag and t > new)}  # fmt: skip
    told = (q for q in ev if q[0] > new and q[1].kind == "story" and q[1].tag == "guidance")
    for n, t, e in _first(told, names):
        if n.security_id in results:
            continue
        late = t > LAST_OPEN
        what, price = ("current", current or {}) if late else ("last", last)
        if lacks := _lacks(what, price, n, etf):
            out.missing.update(lacks)
            continue
        z = _over(expected_gap(n, price, etf), n.sig_on)
        if abs(z) >= NIGHTS:
            mark = {"late": True} if late else {}
            out.trades.append(Decision("EV39", n.security_id, n.symbol, days[-1], _sign(z), max(t, LAST_OPEN),
                                       "open", n.sector or "SPY", EV39, _of(e, z=z, **mark)))  # fmt: skip
    return out
