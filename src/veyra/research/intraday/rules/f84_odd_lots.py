"""F84: one-sided odd-lot trading is the footprint of informed algorithms; or, lately, of retail.

Odd lots are on the tape since December 2013: 2014 on."""

import numpy as np

from . import Spec, Variant, demean, extremes, hold, partial, ratio
from . import _flow_more as F
from . import _levels as L


def _imb(D, a, t, w=0):
    b, s = (F.window(D, f, a, t, w) for f in ("odd_b", "odd_s"))
    return np.where(b + s > 0, ratio(b - s, np.where(b + s > 0, b + s, 1)), np.nan)


def rank(D, diff=True, times=range(30, 331, 60), w=30, price=0.0, least=100, q=0.05):
    """Each hour from 10:00: odd-lot imbalance of the last 30 minutes less that of round lots, against the sector,
    among names with 100 odd-lot trades: top 5% bought, bottom 5% sold."""
    out = []
    if D.year < 2014:
        return D.frame([], [], 0, [])
    for t in times:
        s = _imb(D, t - w, t)
        if diff:
            x, v = D.ofi(t - w, t)
            s = s - np.where(v > 0, ratio(x, np.where(v > 0, v, 1)), np.nan)
        with np.errstate(invalid="ignore"):
            ok = D.top(1000) & (F.window(D, "odd_n", t - w, t) >= least) & (D.pre["pc"] > price)
            ok &= ~D.early[:, None]
        g = extremes(demean(np.where(ok, s, np.nan), D.sector), q)
        d, j = np.nonzero(g)
        out.append(D.frame(d, j, t, g[d, j]))
    return L.concat(D, out)


def burst(D, z=2.0, price=50.0, side=1, since=2014, times=range(60, 331, 30)):
    """Every half hour, the first time of a name: the odd-lot share of trades over the 95th percentile of 60 sessions at
    that hour and odd-lot imbalance beyond 2 deviations: with it."""
    seen, out = np.zeros((D.D, D.N), bool), []
    if D.year < since:
        return D.frame([], [], 0, [])
    for t in times:
        a, w = t - 30, 60
        h = F.zscore(_imb(D, a, t, w), w)
        with np.errstate(invalid="ignore"):
            ok = D.top(1000) & (D.pre["pc"] > price) & (np.abs(h) > z) & ~seen & ~D.early[:, None]
            m = ratio(F.window(D, "odd_n", a, t, w), F.bars(D, "trades", a, t, w))
            ok &= m[w:] > F.past_quantile(m, w, 0.95, ok)
        d, j = np.nonzero(ok)
        seen[d, j] = True
        out.append(D.frame(d, j, t, side * np.sign(h[d, j])))
    return L.concat(D, out)


def H(m):
    return hold(m, hedge=None)


VARIANTS = [
    Variant("FL73", "main: odd less round lots, 60 minutes", rank, H(60)),
    Variant("FL73", "odd lots alone", partial(rank, diff=False), H(60)),
    Variant("FL73", "30 minutes", rank, H(30)),
    Variant("FL73", "120 minutes", rank, H(120)),
    Variant(
        "FL73", "once, 13:00 to close", partial(rank, times=(210,), least=50), Spec(hedge=None)
    ),
    Variant("FL73", "over $100", partial(rank, price=100.0), H(60)),
    Variant("TS73", "main: share and imbalance unusual, 60 minutes", burst, hold(60)),
    Variant("TS73", "to the close", burst, Spec()),
    Variant("TS73", "over $200", partial(burst, price=200.0), hold(60)),
    Variant("TS73", "2019 on, faded to the close", partial(burst, side=-1, since=2019), Spec()),
]
