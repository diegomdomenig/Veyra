"""F132: restructuring charges and impairments confirm that a business is worth less, but at companies already
beaten down they read as a turning point: the sign follows the last six months."""

import numpy as np

from . import Variant, partial, sector
from . import _more as M


def charge(D, q, arm=0):
    """8-K items 2.05 and 2.06 without results: short where the last 126 sessions' residual return is over
    -10% and the first reaction not up; long where it is under -30% and the reaction not down (``arm``: one of the
    two). Reactions unknown before the open are left out."""
    x = M.look(D, M.ev(D, "+8k", q=q), wait=10)
    d, j, at, z = M.E.cols(x, "d", "j", "at", "z")
    run = M.runup(D, d, j, 126) if d.size else np.zeros(0)
    with np.errstate(invalid="ignore"):
        s = np.where((run > -0.10) & (z <= 0), -1, np.where((run < -0.30) & (z >= 0), 1, 0))
    k = M.E.member(D, d, j) & (s != 0)
    if arm:
        k &= s == arm
    return D.frame(d[k], j[k], at[k], s[k], run=run[k])


both, hit = M.items("2.05", "2.06", without=("2.02",)), M.items("2.06", without=("2.02",))
main = sector(partial(charge, q=both))
VARIANTS = [
    Variant("EV86", "main: short after a good half year, long after a bad one, 3 sessions", main, M.to(3), M.FILED),
    Variant("EV86", "same close", main, M.DAY, M.FILED),
    Variant("EV86", "10 sessions", main, M.to(10), M.FILED),
    Variant("EV86", "short arm", sector(partial(charge, q=both, arm=-1)), M.to(3), M.FILED),
    Variant("EV86", "long arm", sector(partial(charge, q=both, arm=1)), M.to(3), M.FILED),
    Variant("EV86", "impairments (2.06)", sector(partial(charge, q=hit)), M.to(3), M.FILED),
]  # fmt: skip
