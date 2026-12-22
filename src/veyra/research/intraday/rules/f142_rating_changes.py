"""F142: a rating change published before the open goes on working after it."""

import numpy as np
import polars as pl

from . import Spec, Variant, at, partial, sector
from . import _events as E


def change(D, only=0, agree=True, t=-5, top=1000, lo=0):
    """Upgrades long, downgrades short, published since the previous close, where the residual gap
    has the same sign (``agree``; else the opposite), without results in the same window. At 09:25
    the gap is the last pre-market price's; at ``t`` > 0 the price since the close."""
    e = E.once(D.events("rating").filter((pl.col("t") <= -5) & (pl.col("side") != 0)))
    d, j, s = E.cols(e, "d", "j", "side")
    g = E.gap_seen(D)[0] if t < 0 else D.resid(D.ret(None, t))
    k = E.member(D, d, j, top, lo) & ~E.mask(D, E.releases(D))[d, j]
    with np.errstate(invalid="ignore"):
        k &= (g[d, j] * s > 0) if agree else (g[d, j] * s < 0)
    if only:
        k &= s == only
    return D.frame(d[k], j[k], t, s[k], gap=g[d, j][k])


main = sector(change)
MOO = Spec(entry="moo")
VARIANTS = [
    Variant("EV122", "main: gap agrees, open to close", main, MOO),
    Variant("EV122", "open to 11:00", main, Spec(entry="moo", exit="minute", at=90)),
    Variant("EV122", "3 sessions", main, Spec(entry="moo", exit="close", days=3)),
    Variant("EV122", "downgrades", sector(partial(change, only=-1)), MOO),
    Variant("EV122", "upgrades", sector(partial(change, only=1)), MOO),
    Variant("EV122", "09:45 to the close", sector(partial(change, t=15)), Spec()),
    Variant("EV122", "09:45 to 11:00", sector(partial(change, t=15)), at(90)),
    Variant("EV122", "gap disagrees, open to close", sector(partial(change, agree=False)), MOO),
    Variant("EV122", "ranks 1001-2000", sector(partial(change, top=2000, lo=1000)), MOO),
]
