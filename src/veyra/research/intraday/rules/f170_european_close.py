"""F170: the morning trend of the index ETFs ends when Europe closes: 11:30, or 12:30 in the weeks when
the clocks differ by an hour less."""

import numpy as np
import polars as pl

from . import Spec, Variant, partial, ratio
from . import _calx as X
from ._macro import only

IDX = ("SPY", "QQQ", "IWM")


def fade(D, at=120, start=30, hold=90, z=1.0, moved=True, weeks="all", month_end=False):
    """At ``at`` (an hour later in the shifted weeks if ``moved``) against the move since ``start`` (``-60``:
    the last hour) when over ``z`` volatilities; out ``hold`` minutes later."""
    g, out = X.clock_gap(D), []
    for late in (False, True):
        on = g == late if moved else np.full(D.D, not late)
        if weeks == "shifted":
            on = on & g
        if month_end:
            on = on & (X.left(D) == 0)
        t = at + 60 * late
        a = t + start if start < 0 else start
        s = ratio(D.ret(a, t), D.vol(a, t))
        with np.errstate(invalid="ignore"):
            d, j = np.nonzero((np.abs(s) > z) & only(D, IDX)[None] & on[:, None])
        out.append(D.frame(d, j, t, -np.sign(s[d, j]), exit_t=np.full(d.size, t + hold)))
    return pl.concat(out)


T = Spec(exit="minute", hedge=None)
op = partial(fade, start=0)
VARIANTS = [
    Variant("FL38", "main: move since 10:00 faded, to 13:00", fade, T),
    Variant("FL38", "to 12:30", partial(fade, hold=60), T),
    Variant("FL38", "to 14:00", partial(fade, hold=150), T),
    Variant("FL38", "month ends", partial(fade, month_end=True), T),
    Variant("FL38", "shifted weeks, at 12:30", partial(fade, weeks="shifted"), T),
    Variant("FL38", "shifted weeks, at 11:30 (control)", partial(fade, weeks="shifted", moved=False), T),
    Variant("TS16", "main: move since the open faded, to 13:00", op, T),
    Variant("TS16", "the last hour's move", partial(fade, start=-60), T),
    Variant("TS16", "at 11:00 (control)", partial(op, at=90), T),
    Variant("TS16", "at 12:00 (control)", partial(op, at=150), T),
]  # fmt: skip
