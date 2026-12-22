"""F134: a follow-on offering priced overnight opens under pressure and recovers part of it."""

import numpy as np
import polars as pl

from . import Spec, Variant, partial, sector
from . import _events as E


def rebound(D, drop=0.03, forms=None, t=-5, story=True, top=2000, side=1):
    """Names with an offering prospectus or an offering story since the previous close that are down
    more than ``drop`` (residual, last pre-market price; at ``t`` > 0 the opening price): bought."""
    e = D.events("offering", "story").filter(pl.col("t") <= -5)
    a = (pl.col("kind") == "offering") & (pl.col("tag").is_in(list(forms)) if forms else True)
    b = (pl.col("kind") == "story") & (pl.col("tag") == "offerings") & story
    d, j = E.cols(E.once(e.filter(a | b)), "d", "j")
    g = (E.gap_seen(D)[0] if t < 0 else D.resid(D.opening("r_on", t)))[d, j]
    with np.errstate(invalid="ignore"):
        k = (g <= -drop) & E.member(D, d, j, top)
    return D.frame(d[k], j[k], t, np.full(k.sum(), side), gap=g[k])


main, late = sector(rebound), sector(partial(rebound, t=30))


def moo(n=0):
    return Spec(entry="moo", exit="close", days=n)


VARIANTS = [
    Variant("EV31", "main: gap under -3%, open to close", main, moo()),
    Variant("EV31", "next close", main, moo(1)),
    Variant("EV31", "5 sessions", main, moo(5)),
    Variant("EV31", "from 10:00 to the close", late, Spec()),
    Variant("EV31", "gap under -6%", sector(partial(rebound, drop=0.06)), moo()),
    Variant("EV31", "gap under -10%", sector(partial(rebound, drop=0.10)), moo()),
    Variant("EV31", "company sells (424B5, 424B4)", sector(partial(rebound, forms=("424B5", "424B4"), story=False)), moo()),
    Variant("EV31", "holder sells (424B7)", sector(partial(rebound, forms=("424B7",), story=False)), moo()),
]  # fmt: skip
