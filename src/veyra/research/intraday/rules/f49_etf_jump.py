"""F49: a sector ETF jumps, its slower members follow."""

import numpy as np
import polars as pl

from . import Spec, Variant, hold, partial, ratio, sector


def jump(D, z=4.0, w=5, vol=3.0, share=0.3, lo=300, hi=2000, rest=30, etf=False):
    """10:00-15:30: a sector ETF's move less beta x SPY beyond ``z`` on ``vol`` times its usual
    volume. Members whose move is under ``share`` of beta x the ETF's follow it. ``etf``: trade
    the ETF itself (does its jump hold?)."""
    ids = np.unique(D.sector[D.sector >= 0])
    mem = D.top(hi, lo)
    free, out = np.zeros((D.D, D.N), np.int64), []
    beta = np.nan_to_num(D.pre["beta_sec"], nan=1.0)
    for t in range(30, 361, 5):
        r = D.ret(t - w, t)
        e = D.resid(r, "SPY")
        s = ratio(e, D.vol(t - w, t, resid=True))
        v = D.rvol(t - w, t)
        for c in ids:
            with np.errstate(invalid="ignore"):
                on = (np.abs(s[:, c]) >= z) & (v[:, c] >= vol) & (free[:, c] <= t)
            if not on.any():
                continue
            free[on, c] = t + rest
            sg = np.sign(e[:, c])
            if etf:
                d = np.flatnonzero(on)
                out.append(D.frame(d, np.full(d.size, c), t, sg[d], hedge=np.full(d.size, "SPY")))
                continue
            want = beta * r[:, [c]]
            with np.errstate(invalid="ignore"):
                k = mem & (D.sector == c) & on[:, None]
                k &= r * np.sign(want) < share * np.abs(want)
            d, j = np.nonzero(k)
            out.append(D.frame(d, j, t, np.sign(want[d, j])))
    return pl.concat(out) if out else D.frame([], [], 0, [])


main = sector(jump)
VARIANTS = [
    Variant("LL13", "main: z4 on 3x volume, 30 minutes", main, hold(30)),
    Variant("LL13", "10 minutes", main, hold(10)),
    Variant("LL13", "60 minutes", main, hold(60)),
    Variant("LL13", "to the close", main, Spec()),
    Variant("LL13", "no volume condition", sector(partial(jump, vol=0.0)), hold(30)),
    Variant("LL13", "z3", sector(partial(jump, z=3.0)), hold(30)),
    Variant("LL13", "ranks 1-300", sector(partial(jump, lo=0, hi=300)), hold(30)),
    Variant("LL13", "the ETF itself, 30 minutes", partial(jump, etf=True), hold(30)),
]
