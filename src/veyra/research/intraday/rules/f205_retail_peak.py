"""F205 (round 4; PF14): retail attention in a running stock has peaked: without new buyers it should sag."""

import numpy as np

from veyra.research.intraday import r3_data as RD

from . import Spec, Variant, hold, partial, sector
from . import _levels as L
from . import _r4flow as X


def peaked(D, count="retail", peak=8.0, fade=0.3, up=2.0, side=1, news=None, top=2000):
    """From 10:30 to 15:00, the first time the 15-minute rate of ``count`` trades is under ``fade`` of its
    peak of the session (over ``peak`` times normal) in a stock up ``up`` daily deviations and within
    a quarter of its range from the high: sold. ``side`` -1: the mirror after a fall."""
    n, hist = [], 20
    best, done, out = np.zeros((D.D, D.N)), np.zeros((D.D, D.N), bool), []
    ok = D.top(top) & ~D.early[:, None]
    for b in L.walk(D, 0, 65):
        if count == "retail":
            y = np.concatenate([X.front(D, "rn", hist, b.k), np.asarray(D.flow["rn"][:, b.k])])
            m = RD._roll(y, hist, 10)[hist:]
            y = y[hist:]
        else:
            y, m = np.asarray(D.b.trades[:, b.k], np.float64), np.asarray(D.tr20[:, b.k], np.float64)
        n.append((np.nan_to_num(y), np.nan_to_num(m)))
        a, c = (sum(q[i] for q in n[-3:]) for i in (0, 1))
        with np.errstate(invalid="ignore", divide="ignore"):
            rate = np.where(c >= 6, a / c, np.nan)
            r = side * D.ret(None, b.t) / D.pre["sigma"]
            loc = (b.hi - D.price(b.t)) if side > 0 else (D.price(b.t) - b.lo)
            now = ok & ~done & (best > peak) & (rate < fade * best) & (r > up)
            now &= loc < 0.25 * (b.hi - b.lo)
        best = np.fmax(best, np.where(len(n) >= 3, rate, np.nan))
        if b.t < 60 or b.t > 330:
            continue
        d, j = np.nonzero(now)
        q = L.split_news(D, d, j, b.t, news)
        d, j = d[q], j[q]
        done[d, j] = True
        out.append(D.frame(d, j, b.t, np.full(d.size, -side)))
    return L.concat(D, out)


S = sector
VARIANTS = [
    Variant("PF14", "main: retail rate under 30% of its peak, to the close", S(peaked), Spec()),
    Variant("PF14", "all trades instead of retail (control)", S(partial(peaked, count="all")), Spec()),
    Variant("PF14", "60 minutes", S(peaked), hold(60)),
    Variant("PF14", "no news", S(partial(peaked, news=False)), Spec()),
    Variant("PF14", "mirror after a fall, bought", S(partial(peaked, side=-1)), Spec()),
]  # fmt: skip
