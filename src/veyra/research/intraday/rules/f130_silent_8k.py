"""F130: an 8-K that nobody wrote about keeps moving the price as holders find it."""

import numpy as np
import polars as pl

from . import Spec, Variant, hold, partial, sector
from . import _events as E


def silent(D, z=2.0, rvol=2.0, wait=15, quiet=True, top=2000, lo=0):
    """8-Ks of the session that are not results: ``wait`` minutes later the residual move is beyond
    ``z`` on volume over ``rvol`` times normal, and no story named the company since the previous
    close (``quiet``; else one did)."""
    e = E.once(E.session(D.events("8-K").filter(~pl.col("flag")), wait))
    d, j, t0, t1 = E.cols(e, "d", "j", "t0", "t1")
    _, s, v = E.move(D, d, j, t0, t1)
    n = D.news_count(d, j, None, t1, kinds=("story",))
    with np.errstate(invalid="ignore"):
        k = (np.abs(s) >= z) & (v >= rvol) & ((n == 0) == quiet) & E.member(D, d, j, top, lo)
    return D.frame(d[k], j[k], t1[k], np.sign(s[k]), z=s[k])


main = sector(silent)
NC = Spec(exit="close", days=1)
VARIANTS = [
    Variant("EV81", "main: silent, z2, close", main, Spec()),
    Variant("EV81", "60 minutes", main, hold(60)),
    Variant("EV81", "next close", main, NC),
    Variant("EV81", "z1.5", sector(partial(silent, z=1.5)), Spec()),
    Variant("EV81", "z3", sector(partial(silent, z=3.0)), Spec()),
    Variant("EV81", "with a story (control)", sector(partial(silent, quiet=False)), Spec()),
    Variant("EV81", "with a story (control), next close", sector(partial(silent, quiet=False)), NC),
    Variant("EV81", "ranks 1001-2000, next close", sector(partial(silent, lo=1000)), NC),
]
