"""F98: orders resting away from the price the sector implies are filled by whoever pays for
immediacy; the price comes back."""

import numpy as np
import polars as pl

from . import Spec, Variant, hold, partial, ratio


def bands(D, k=2.5, lo=200, top=1000, cancel=True, news=True, anchor=True):
    """Every 5 minutes 10:00-15:15: fair value = the last 30 minutes' average price moved by
    beta x the sector ETF's move since; a buy ``k`` residual volatilities (30 minutes) below it and
    a sell above it, good for 5 minutes. ``cancel``: none for 30 minutes after a jump of SPY."""
    ok = D.top(top, lo) & (D.sector >= 0)
    spy = D.etf["SPY"]
    out, stop = [], np.zeros(D.D, np.int64)
    sec = np.maximum(D.sector, 0)
    beta = np.nan_to_num(D.pre["beta_sec"], nan=1.0)
    for t in range(30, 346, 5):
        if cancel:
            z = np.abs(ratio(D.ret(t - 5, t), D.vol(t - 5, t))[:, spy])
            stop = np.where(np.nan_to_num(z) >= 3, t + 30, stop)
        b = slice(t // 5 - 6, t // 5)
        v, p = np.asarray(D.b.volume[:, b], np.float64), np.asarray(D.b.vwap[:, b], np.float64)
        avg = ratio(np.nansum(v * p, axis=1), np.nansum(np.where(np.isfinite(p), v, 0), axis=1))
        fair = avg
        if anchor:
            e = D.price(t) / avg - 1
            fair = avg * (1 + beta * np.take_along_axis(e, sec, axis=1))
        w = k * D.vol(t - 30, t, resid=True)
        last = D.price(t)
        with np.errstate(invalid="ignore"):
            on = ok & np.isfinite(fair) & (w > 0) & (stop <= t)[:, None]
        for sd in (1, -1):
            lim = fair * (1 - sd * w)
            with np.errstate(invalid="ignore"):  # it must rest: not cross the last price
                d, j = np.nonzero(on & (sd * (last - lim) > 0))
            q = D.touched(d, j, t, t + 4, sd, lim[d, j])
            d, j = d[q], j[q]
            if news:
                q = D.news_count(d, j, t - 60, t) == 0
                d, j = d[q], j[q]
            f = fair[d, j]
            out.append(D.frame(d, j, t, np.full(d.size, sd), limit=lim[d, j], target=f,
                               expire=np.full(d.size, t + 4)))  # fmt: skip
    return pl.concat(out)


L = Spec(entry="limit")
VARIANTS = [
    Variant("LL77", "main: 2.5 sigma, to fair value or the close", bands, L),
    Variant("LL77", "2.5 sigma, 30 minutes or fair value", bands, hold(30, entry="limit")),
    Variant("LL77", "2 sigma", partial(bands, k=2.0), L),
    Variant("LL77", "3.5 sigma", partial(bands, k=3.5), L),
    Variant("LL77", "no cancels (news, SPY jumps)", partial(bands, cancel=False, news=False), L),
    Variant("LL77", "ranks 1-200", partial(bands, lo=0, top=200), L),
    Variant("LL77", "fair value without the sector", partial(bands, anchor=False), L),
]
