"""F29: a stock that has used up its normal range by midday, or that ends an accelerating move in
the day's largest volume bar, gives part of it back."""

import numpy as np

from . import Spec, Variant, at, hold, partial, ratio
from . import _levels as L


def spent(D, over=1.8, t=180, news=False):
    """At 12:30: the day's range over ``over`` average true ranges, the price in the extreme fifth on
    the side of the move, the last half hour's volume below the day's pace: against it."""
    k = t // 5
    hi, lo = np.fmax.reduce(D.b.high[:, :k], axis=1), np.fmin.reduce(D.b.low[:, :k], axis=1)
    p, v = D.price(t), np.asarray(D.b.volume[:, :k], np.float64)
    loc, r = ratio(p - lo, hi - lo), D.ret(None, t)
    with np.errstate(invalid="ignore"):
        x = np.where((loc > 0.8) & (r > 0), -1, np.where((loc < 0.2) & (r < 0), 1, 0))
        x = x * (ratio(hi - lo, D.pre["ref"]) > over * L.atr(D))
        x = x * (np.nansum(v[:, -6:], axis=1) / 6 < np.nansum(v, axis=1) / k) * D.top(1000)
    d, j = np.nonzero(x)
    q = L.split_news(D, d, j, t, news)
    return D.frame(d[q], j[q], t, x[d[q], j[q]])


def climax(D, times=4.0, lower=True, only=0, news=None):
    """A bucket after 10:00 that makes the day's high on the day's largest volume (the first 15
    minutes aside) and over ``times`` its normal, after three rising 5-minute gains, and closes in
    the lower half of its range: short. Mirror for lows. The first of a name and side."""
    seen = {1: np.zeros((D.D, D.N), bool), -1: np.zeros((D.D, D.N), bool)}
    big, out = np.zeros((D.D, D.N)), []
    px = D.px.astype(np.float64)
    for b in L.walk(D, 3, 68):
        if b.k >= 6:
            r = [ratio(px[:, b.k - i], px[:, b.k - i - 1]) - 1 for i in (3, 2, 1)]
            mid = (b.h + b.l) / 2
            for s in (1, -1):
                if only and s != only:
                    continue
                with np.errstate(invalid="ignore"):
                    x = (b.h > b.hi0) if s > 0 else (b.l < b.lo0)
                    x &= (b.v > big) & (b.rv > times) & D.top(1000) & ~seen[s]
                    x &= (s * r[0] > 0) & (s * r[1] > s * r[0]) & (s * r[2] > s * r[1])
                    if lower:
                        x &= s * (b.c - mid) < 0
                d, j = np.nonzero(x)
                q = L.split_news(D, d, j, b.t, news)
                d, j = d[q], j[q]
                seen[s][d, j] = True
                out.append(
                    D.frame(d, j, b.t, np.full(d.size, -s), stop=(b.h if s > 0 else b.l)[d, j])
                )
        big = np.fmax(big, b.v)
    return L.concat(D, out)


VARIANTS = [
    Variant("TS55", "main: 1.8 ranges by 12:30, to 15:00", spent, at(330)),
    Variant("TS55", "1.5 ranges", partial(spent, over=1.5), at(330)),
    Variant("TS55", "2.5 ranges", partial(spent, over=2.5), at(330)),
    Variant("TS55", "to the close", spent, Spec()),
    Variant("TS55", "with news, faded (control)", partial(spent, news=True), at(330)),
    Variant("TS56", "main: 45 minutes", climax, hold(45)),
    Variant("TS56", "to the close", climax, Spec()),
    Variant("TS56", "close anywhere in the bar", partial(climax, lower=False), hold(45)),
    Variant("TS56", "selling climaxes, bought", partial(climax, only=-1), hold(45)),
    Variant("TS56", "no news", partial(climax, news=False), hold(45)),
]
