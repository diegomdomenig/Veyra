"""F101: a first story that moves the price on heavy volume goes on in the same direction."""

import numpy as np
import polars as pl

from . import Spec, Variant, hold, partial
from . import _events as E


def confirmed(D, z=2.0, rvol=3.0, wait=5, top=1000, lo=0, hi=330, single=False, side=1):
    """First stories of the session: ``wait`` minutes later the residual move since the minute
    before is beyond ``z`` on volume over ``rvol`` times normal, with no move in the half hour before."""
    e = D.events("story").filter(pl.col("flag"))
    if single:
        e = e.filter(pl.col("value") == 1)
    e = E.once(E.session(e, wait, hi=hi))
    d, j, t0, t1 = E.cols(e, "d", "j", "t0", "t1")
    _, s, v = E.move(D, d, j, t0, t1, "SPY")
    _, before, _ = E.move(D, d, j, np.maximum(t0 - 30, 0), np.maximum(t0, 5), "SPY")
    with np.errstate(invalid="ignore"):
        k = (np.abs(s) >= z) & (v >= rvol) & (np.abs(before) < 1) & E.member(D, d, j, top, lo)
    return D.frame(
        d[k], j[k], t1[k], side * np.sign(s[k]), z=s[k], weight=1 / D.pre["sigma"][d, j][k]
    )


VARIANTS = [
    Variant("EV1", "main: z2 volume 3x after 5 minutes, close", confirmed, Spec()),
    Variant("EV1", "30 minutes", confirmed, hold(30)),
    Variant("EV1", "60 minutes", confirmed, hold(60)),
    Variant("EV1", "next open", confirmed, Spec(exit="open", days=1)),
    Variant("EV1", "10-minute confirmation, close", partial(confirmed, wait=10), Spec()),
    Variant("EV1", "z1.5", partial(confirmed, z=1.5), Spec()),
    Variant("EV1", "z3", partial(confirmed, z=3.0), Spec()),
    Variant("EV1", "before 13:00", partial(confirmed, hi=210), Spec()),
    Variant("EV1", "one ticker", partial(confirmed, single=True), Spec()),
    Variant("EV1", "ranks 1001-2000", partial(confirmed, top=2000, lo=1000), Spec()),
]  # fmt: skip
