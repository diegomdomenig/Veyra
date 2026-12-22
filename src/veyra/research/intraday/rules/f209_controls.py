"""F209, second look at LK3 and LK1: unlinked names, a later entry, and which events carry the result. Written after the
first table, so these are diagnostics and not new trades."""

import numpy as np
import polars as pl

from . import Spec, Variant, partial, sector
from . import _events as E
from . import f209_peer_links as K
from ._links4 import MOO, P

C = pl.col
MAIN = {"z": K.DAY, "q": K.REST & (K.FIVE >= 3)}


def later(D, t=5, fn=K.follow, **kw):
    """The trades of ``fn``, decided with the same knowledge, entered with the spread from minute ``t``."""
    return fn(D, **kw).with_columns(t=pl.lit(t, pl.Int32))


def seen(D, d, j):
    return np.isfinite(E.premarket(D)[d, j])


def F(**kw):
    return P(K.follow, **{**MAIN, **kw})


VARIANTS = [
    Variant("LK3", "three or more, names drawn at random in the sector (control)", F(swap="random"), MOO),
    Variant("LK3", "three or more, next in size, not linked (control)", F(swap="size"), MOO),
    Variant("LK3", "three or more, entered at 09:35", sector(partial(later, **MAIN)), Spec()),
    Variant("LK3", "three or more, entered at 10:00", sector(partial(later, t=30, **MAIN)), Spec()),
    Variant("LK3", "three or more, only names with a pre-market price", F(pick=seen), MOO),
    Variant("LK3", "three or more, that moved more than a third (control)", F(moved=True), MOO),
    Variant("LK3", "three or more, no results at all", F(q=K.CALM & (K.FIVE >= 3)), MOO),
    Variant("LK3", "three or more, this morning's results", F(q=(C("ev") == "M") & (K.FIVE >= 3)), MOO),
    Variant("LK3", "three or more, last evening's results", F(q=(C("ev") == "E") & (K.FIVE >= 3)), MOO),
    Variant("LK3", "ranks 501-2000, three or more", F(q=MAIN["q"], lo=500), MOO),
    Variant("LK3", "ranks 1001-2000, three or more", F(lo=1000), MOO),
    Variant("LK1", "text peers without a common broker", P(K.follow, z=1.5, lo=300, q=K.RES & C("text") & ~C("cover")), MOO),
    Variant("LK1", "coverage and text, next in size (control)", P(K.follow, z=1.5, lo=300, q=K.RES & C("text") & C("cover"), swap="size"), MOO),
    Variant("NE46", "names of the same sector, open to close (control)", P(K.evening, swap="random"), MOO),
]  # fmt: skip
