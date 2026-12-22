"""F79: a one-sided first half hour of signed flow is the start of an order worked all day."""

import numpy as np

from . import Spec, Variant, at, extremes, partial, sides


def follow(D, z=2.0, rvol=0.0, room=False, news=None, top=1000, lo=0, rank=0.0, side=1, w=30):
    """At the end of the first ``w`` minutes: the imbalance beyond ``z`` of the name's own history,
    sized by it (at most 3). ``room``: only where the price has moved less than a normal half
    hour. ``rank``: the session's top and bottom share by z instead of a threshold."""
    _, s = D.ofi_z(0, w)
    ok = D.top(top, lo) & np.isfinite(s)
    if rvol:
        ok &= D.rvol(0, w) > rvol
    if room:
        with np.errstate(invalid="ignore"):
            ok &= np.abs(D.ret(0, w) / D.vol(0, w)) < 0.5
    s = np.where(ok, s, np.nan)
    x = extremes(s, rank) if rank else np.where(np.abs(s) > z, np.sign(s), 0)
    d, j = np.nonzero(x)
    if news is not None:
        has = D.news_count(d, j, None, w) > 0
        x[d[has != news], j[has != news]] = 0
    return sides(D, side * x, w, z=s, weight=np.minimum(np.abs(s), 3.0))


main = partial(follow, rvol=1.5)
VARIANTS = [
    Variant("TS37", "main: z2, volume over 1.5x, close", main, Spec()),
    Variant("TS37", "z2, any volume, close", follow, Spec()),
    Variant("TS37", "exit 12:00", main, at(150)),
    Variant("TS37", "exit 13:00", main, at(210)),
    Variant("TS37", "z3", partial(main, z=3.0), Spec()),
    Variant("TS37", "price has moved little", partial(main, room=True), Spec()),
    Variant("TS37", "top and bottom 5%", partial(follow, rank=0.05), Spec()),
    Variant("TS37", "no news", partial(main, news=False), Spec()),
    Variant("TS37", "with news", partial(main, news=True), Spec()),
    Variant("TS37", "ranks 1001-2000", partial(main, top=2000, lo=1000), Spec()),
]
