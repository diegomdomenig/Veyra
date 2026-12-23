"""How many dollars a trade gets: the backtest's rule (``r3_book.sizes``, ``strategy_mvo.weighted``) as pure functions."""

from __future__ import annotations

import math
from collections import defaultdict
from collections.abc import Iterable, Mapping
from dataclasses import dataclass

from .settings import Sizing

SIGMA = 0.03  # daily volatility of a stock of which none is known


@dataclass(frozen=True)
class Ask:
    lot: str
    symbol: str
    side: int
    dollars: float  # wanted
    counts: float = 1.0  # share of its dollars that it will probably fill


def wanted(s: Sizing, sigma: float, share: float, weight: float) -> float:
    """Dollars of one exit of a trade: the unit, less for a wild stock, times the exit's share and the trade's weight."""
    v = sigma if math.isfinite(sigma) and sigma > 0 else SIGMA
    return min(s.unit * min(max(s.vol / v, s.least / s.unit), 1.0) * share * weight, s.unit)


def shared(asks: Iterable[Ask], held: Mapping[tuple[str, int], float], room: float, name: float) -> dict[str, float]:
    """Dollars by lot when all ``asks`` of a moment are cut to what is left: first in each stock and side to ``name``, then all
    alike to ``room``. ``held``: dollars held or on order by stock and side."""
    asks = list(asks)
    by: dict[tuple[str, int], list[Ask]] = defaultdict(list)
    for a in asks:
        by[a.symbol, a.side].append(a)
    out = {}
    for k, group in by.items():
        total, top = sum(a.dollars for a in group), max(name - held.get(k, 0.0), 0.0)
        out |= {a.lot: a.dollars * (min(1.0, top / total) if total else 0.0) for a in group}
    total = sum(out[a.lot] * a.counts for a in asks)
    f = min(1.0, max(room, 0.0) / total) if total else 1.0
    return {k: v * f for k, v in out.items()}
