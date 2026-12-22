"""F205 (round 4; PF39): stocks that retail chases at 15:40 are owned until the next open only. The sign
was seen in TS76, FL18 and FL71 on 2012-2021. Hedged with SPY at the stock's overnight beta."""

import numpy as np
import polars as pl

from . import Spec, Variant, partial
from . import _r4night as N
from ._r4night import NC, NO, T
from .f89_retail_frenzy import frenzy


def crowd(D, lo=5.0, hi=np.inf, vol=0.0, beta=True, **kw):
    """Up two daily deviations with retail a net buyer of ``lo`` to ``hi`` times its median by 15:40 and
    all volume over ``vol`` times normal: bought. ``beta``: overnight (True), 1 (False)."""
    x = frenzy(D, times=0.0, t=T, **kw)
    if not x.height:
        return x
    d = np.searchsorted(D.dates, x["session"].to_numpy().astype(D.dates.dtype))
    pos = {s: i for i, s in enumerate(D.ids)}
    j = np.array([pos[s] for s in x["security_id"].to_list()])
    with np.errstate(invalid="ignore"):
        ok = D.rvol(0, T)[d, j] > vol if vol else np.ones(d.size, bool)
    x = x.with_columns(side=-pl.col("side"), beta=pl.Series(N.beta_on(D)[d, j] if beta else np.ones(d.size)))
    return x.filter(pl.Series(ok) & (pl.col("burst") > lo) & (pl.col("burst") <= hi))


def rest(D):
    """Every member, close to open at its overnight beta: the plain night."""
    return N.put(D, D.top(2000).astype(float), T, True)


VARIANTS = [
    Variant("PF39", "main: retail buying over 5x, up 2 deviations, close to open", crowd, NO),
    Variant("PF39", "retail under 2x, same rise (control)", partial(crowd, lo=0.0, hi=2.0), NO),
    Variant("PF39", "retail 1-3x on total volume over 3x (control)", partial(crowd, lo=1.0, hi=3.0, vol=3.0), NO),
    Variant("PF39", "at a beta of 1", partial(crowd, beta=False), NO),
    Variant("PF39", "over 3x", partial(crowd, lo=3.0), NO),
    Variant("PF39", "over 10x", partial(crowd, lo=10.0), NO),
    Variant("PF39", "no news", partial(crowd, news=False), NO),
    Variant("PF39", "ranks 1-500", partial(crowd, top=500), NO),
    Variant("PF39", "out at 09:35", crowd, Spec(entry="moc", exit="minute", at=5, days=1)),
    Variant("PF39", "next close", crowd, NC),
    Variant("PF39", "mirror: retail selling over 5x into a fall, sold", partial(crowd, down=True), NO),
    Variant("PF39", "all members, plain night (control)", rest, NO),
]  # fmt: skip
