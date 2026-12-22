"""F216f: what a control of F216 turned up. Names down over 3% against their sector before the open, with a filing
or a story but no results, offering or convertible launch, fell another 54 bp from open to close (t 5.9). It was
found by accident and has no thesis of its own; these cuts were fixed together before any was seen."""

import numpy as np
import polars as pl

from . import Spec, Variant, at, partial, sector
from . import _events as E


def gap(D, lo=0.03, hi=9.0, news=True, rated=None, up=False, t=-5, top=2000):
    """Residual gap seen at 09:25 between ``lo`` and ``hi`` down (``up``: up), followed. ``news``: with an 8-K or a story
    since the last close, or without either. ``rated``: with a rating change, or without."""
    e = D.events("8-K", "story").filter(pl.col("t").is_between(-1050, -5))
    x = E.mask(D, e) == news
    bad = D.events("offering").filter(pl.col("t") <= -5)
    x &= ~E.mask(D, E.releases(D)) & ~E.mask(D, bad) & D.top(top)
    if rated is not None:
        x &= E.mask(D, D.events("rating").filter(pl.col("t").is_between(-1050, -5))) == rated
    g = E.gap_seen(D)[0] * (1 if up else -1)
    with np.errstate(invalid="ignore"):
        x &= (g > lo) & (g <= hi)
    d, j = np.nonzero(x)
    return D.frame(d, j, t, np.full(d.size, 1 if up else -1))


P = sector
OC = Spec(entry="moo")
SEEN = "found in a control on 2012-2021: no clean years"
VARIANTS = [
    Variant("CF11b", "main: down over 3% with a filing or story, short open to close", P(gap), OC, SEEN),
    Variant("CF11b", "no filing or story (control)", P(partial(gap, news=False)), OC),
    Variant("CF11b", "up over 3% with a filing or story, long (control)", P(partial(gap, up=True)), OC),
    Variant("CF11b", "without a rating change", P(partial(gap, rated=False)), OC, SEEN),
    Variant("CF11b", "with a rating change", P(partial(gap, rated=True)), OC, SEEN),
    Variant("CF11b", "ranks 1-1000", P(partial(gap, top=1000)), OC, SEEN),
    Variant("CF11b", "down 3 to 6%", P(partial(gap, hi=0.06)), OC, SEEN),
    Variant("CF11b", "open to 10:00", P(gap), at(30, entry="moo"), SEEN),
    Variant("CF11b", "from 10:00 to the close", P(partial(gap, t=30)), Spec(), SEEN),
]  # fmt: skip
