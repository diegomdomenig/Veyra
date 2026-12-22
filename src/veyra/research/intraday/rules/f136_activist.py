"""F136: a first Schedule 13D is followed by drift for days."""

import numpy as np
import polars as pl

from . import Spec, Variant, partial, sector
from . import _events as E


def stake(D, when="any", known=False, calm=False, top=2000):
    """Long the subject of a new 13D: two minutes after it in the session, from 09:30 after an
    overnight one (``when``: ``day`` or ``night`` only; ``night`` decides at 09:25). ``known``:
    the filer's third or later. ``calm``: the residual move since the previous close is below 3%."""
    e = E.once(D.events("13D")).filter(pl.col("t") <= 360)
    if known:
        e = e.filter(pl.col("flag"))
    if when != "any":
        e = e.filter((pl.col("t") <= -5) if when == "night" else (pl.col("t") >= 0))
    d, j, t = E.cols(e, "d", "j", "t")
    at = np.where(t <= -5, -5, np.maximum(t, 0) + 1)  # ``t`` already is a minute after the filing
    k = E.member(D, d, j, top)
    if calm:
        g = np.where(t <= -5, E.gap_seen(D)[0][d, j], np.nan)
        i = np.flatnonzero(t > 5)
        g[i] = E.move(D, d[i], j[i], -1, t[i] // 5 * 5)[0]
        with np.errstate(invalid="ignore"):
            k &= g < 0.03
    return D.frame(d[k], j[k], at[k], np.ones(k.sum()))


def to(n, **kw):
    return Spec(exit="close", days=n, **kw)


main, night = sector(stake), sector(partial(stake, when="night"))
VARIANTS = [
    Variant("EV99", "main: 5 sessions", main, to(5)),
    Variant("EV99", "same close", main, Spec()),
    Variant("EV99", "20 sessions", main, to(20)),
    Variant("EV99", "in the session only, 5 sessions", sector(partial(stake, when="day")), to(5)),
    Variant("EV99", "overnight, from the auction, 5 sessions", night, to(5, entry="moo")),
    Variant("EV99", "experienced filers, 5 sessions", sector(partial(stake, known=True)), to(5)),
    Variant(
        "EV99", "moved less than 3% so far, 5 sessions", sector(partial(stake, calm=True)), to(5)
    ),
]
