"""The rules, as pure functions: inputs in, decisions out. Nothing is loaded here.

They follow ``src/veyra/research/intraday/rules/f138_insider_buys.py`` (EV111 "open to close", EV110
"same close" and "filed in the session, 3 sessions") exactly, and ``replay.py`` compares them with the
research engine's trades.
"""

from __future__ import annotations

import math
from collections.abc import Iterable, Mapping
from datetime import date

from .model import LAST_OPEN, Decision, Exit, InsiderBuy, Norm, minute_known

LEAST = 50_000.0  # dollars bought
CHASED = 0.03  # expected gap above which EV111 leaves the name alone
FIRST_DAY, LAST_DAY = 5, 360  # 09:35 to 15:30
UNIVERSE = 2000

EV111 = (Exit("EV111", 1.0, 0),)
EV110 = (Exit("EV110", 0.5, 0), Exit("EV110 3d", 0.5, 3))


def _hedged(r: float, beta: float, r_etf: float) -> float:
    return r - (beta if math.isfinite(beta) else 1.0) * r_etf


def expected_gap(n: Norm, last: Mapping[str, float], etf: Mapping[str, Norm]) -> float:
    """The gap to expect at 09:25 less beta x its sector ETF's (SPY's where that is unknown), from the
    last pre-market prices ``last`` (by symbol; bars that end by 09:25). NaN without a price."""

    def gap(x: Norm | None) -> float:
        p = last.get(x.symbol, math.nan) if x else math.nan
        return p / x.pc - 1 if x and x.pc > 0 else math.nan

    r = gap(n)
    if n.sector:
        g = _hedged(r, n.beta_sec, gap(etf.get(n.sector)))
        if math.isfinite(g):
            return g
    return _hedged(r, n.beta, gap(etf.get("SPY")))


def _first(events: Iterable[InsiderBuy], names: Mapping[str, list[Norm]], session: date, lo: int, hi: int):
    """The first event of each name known in minutes [lo, hi]: (norm, event, minute)."""
    seen: dict[str, tuple[Norm, InsiderBuy, int]] = {}
    x = [(minute_known(e.accepted, session), e.accepted, e.accn, e) for e in events if e.value >= LEAST]
    for t, _, _, e in sorted((q for q in x if lo <= q[0] <= hi), key=lambda q: q[:3]):
        for n in names.get(e.issuer_cik, ()):  # every share class of the company
            seen.setdefault(n.security_id, (n, e, t))
    return [v for v in seen.values() if v[0].member and 0 <= v[0].rank < UNIVERSE]


def _inputs(e: InsiderBuy, **kw) -> dict:
    return {"accn": e.accn, "accepted": e.accepted.isoformat(), "dollars": e.value, "role": e.role,
            "seen": e.seen.isoformat() if e.seen else None, **kw}  # fmt: skip


def insider_open(session: date, events: Iterable[InsiderBuy], names: Mapping[str, list[Norm]],
                 etf: Mapping[str, Norm], last: Mapping[str, float], until: int = LAST_OPEN) -> list[Decision]:  # fmt: skip
    """EV111 at 09:25. ``events``: accepted since the previous 15:59 (:func:`engine.window`), no older
    ones, since their age is not checked here; ``names``: norms by issuer CIK. ``until``: the minute by which a filing has to be
    known. Those after 09:25, which research does not have, are marked ``late``."""
    out = []
    for n, e, t in _first(events, names, session, -100_000, until):
        g = expected_gap(n, last, etf)
        if (g if math.isfinite(g) else 0.0) > CHASED:  # no pre-market price: no gap expected
            continue
        late = {"late": True} if t > LAST_OPEN else {}
        out.append(Decision("EV111", n.security_id, n.symbol, session, 1, max(t, LAST_OPEN), "open",
                            n.sector or "SPY", EV111, _inputs(e, gap=g, **late)))  # fmt: skip
    return out


def insider_day(session: date, events: Iterable[InsiderBuy], names: Mapping[str, list[Norm]],
                ) -> list[Decision]:  # fmt: skip
    """EV110: every purchase of the session known so far, one decision per name. Its id does not
    depend on when this is called, so the caller acts on the new ones only."""
    return [
        Decision("EV110", n.security_id, n.symbol, session, 1, t, "market", n.sector or "SPY",
                 EV110, _inputs(e))
        for n, e, t in _first(events, names, session, FIRST_DAY, LAST_DAY)
    ]  # fmt: skip
