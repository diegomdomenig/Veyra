"""F218f (round 4, CF21): a giant closing auction in a sector fund moves its print away from the basket,
and nobody can trade against it before the next open."""

import numpy as np

from veyra.research.intraday.r3_data import _roll

from . import Spec, Variant, at, partial, ratio
from ._macro import only


def print_gap(D):
    """(D, N) auction price over the average of 15:55-16:00 less beta x SPY's; and in deviations of 60 sessions."""
    e = ratio(D.after["close"], np.asarray(D.b.vwap[:, 77], np.float64)) - 1
    e[D.early] = np.nan
    e = D.resid(e, "SPY")
    return e, ratio(e, np.sqrt(_roll(e * e, 60, 20)))


def fade(D, k=5.0, hi=np.inf, z=1.0, zhi=np.inf):
    """ETFs (not SPY) whose auction was ``k`` to ``hi`` times its 60-session median and printed ``z`` to ``zhi``
    deviations off: against the gap from the next open."""
    e, s = print_gap(D)
    m = ratio(D.after["close_vol"], D.trailing("close_vol", 60, "median", 30))
    etf = only(D, ()) & ~only(D, ("SPY",))
    with np.errstate(invalid="ignore"):
        x = (m >= k) & (m < hi) & (np.abs(s) >= z) & (np.abs(s) < zhi) & etf
    d, j = np.nonzero(x[:-1])
    return D.frame(d + 1, j, -5, -np.sign(e[d, j]))


T, C = at(30, entry="moo"), Spec(entry="moo")
VARIANTS = [
    Variant("CF21", "main: auction over 5 times normal, off by 1 deviation, open to 10:00", fade, T),
    Variant("CF21", "to the close", fade, C),
    Variant("CF21", "over 10 times normal, to the close", partial(fade, k=10.0), C),
    Variant("CF21", "off by 2 deviations, to the close", partial(fade, z=2.0), C),
    Variant("CF21", "normal auctions, off by 1 deviation, to the close (control)", partial(fade, k=0.3, hi=2.0), C),
    Variant("CF21", "large auctions at the fair price, to the close (control)", partial(fade, z=0.0, zhi=0.5), C),
]  # fmt: skip
