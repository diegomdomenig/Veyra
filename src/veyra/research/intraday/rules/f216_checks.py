"""F216e: controls written after the first results of CF11 and NE30 (2012-2021); no threshold is new.

CF11 made most when the name was already down 3% before the open: is that the bond, or any bad gap with a
filing? NE30 made most over 15 sessions: is that the notice, or what companies with a private placement do
anyway?"""

import numpy as np
import polars as pl

from . import Spec, Variant, partial, sector
from . import _events as E
from . import _supply4 as S
from .f216_convertibles import launched
from .f216_resale import effective, moo


def other_gap(D, fell=0.03, top=2000):
    """Down over ``fell`` against the sector before the open, with an 8-K or a story since the close, but no
    convertible launch, offering or results: short."""
    x = E.mask(D, D.events("8-K", "story").filter(pl.col("t").is_between(-1050, -5)))
    f = launched(D)
    d = np.searchsorted(D.dates, f["session"].to_numpy().astype(D.dates.dtype))
    pos = {s: i for i, s in enumerate(D.ids)}
    x[d, [pos[s] for s in f["security_id"]]] = False
    x &= ~E.mask(D, E.releases(D)) & ~E.mask(D, D.events("offering").filter(pl.col("t") <= -5))
    with np.errstate(invalid="ignore"):
        x &= (E.gap_seen(D)[0] < -fell) & D.top(top)
    d, j = np.nonzero(x)
    return D.frame(d, j, -5, np.full(d.size, -1))


def quiet_launch(D, **kw):
    """Launches without results on the day or the evening before."""
    f = launched(D, **kw)
    d = np.searchsorted(D.dates, f["session"].to_numpy().astype(D.dates.dtype))
    pos = {s: i for i, s in enumerate(D.ids)}
    j = np.array([pos[s] for s in f["security_id"]], np.int64)
    return f.filter(pl.Series(~E.mask(D, E.releases(D))[d, j], dtype=pl.Boolean))


def not_down(D, fell=0.03):
    f = launched(D)
    g = launched(D, fell=fell).select("session", "security_id")
    return f.join(g, on=["session", "security_id"], how="anti")


def later(D, wait=40, top=2000):
    """Companies with a private placement ``wait`` sessions after their notice of effectiveness."""
    n = S.table("+shelf", "EFFECT")
    x = (S.since(D, n, today=-5) == wait) & (
        S.since(D, S.table("8-K", "3.02"), today=-5) <= 126 + wait
    )
    d, j = np.nonzero(x & D.top(top))
    return D.frame(d, j, -5, np.full(d.size, -1))


P = sector
OC = Spec(entry="moo")
VARIANTS = [
    Variant("CF11", "other names down over 3% with a filing or story, no results (control)", P(other_gap), OC),
    Variant("CF11", "launch, without results", P(quiet_launch), OC),
    Variant("CF11", "launch, down over 3%, without results", P(partial(quiet_launch, fell=0.03)), OC),
    Variant("CF11", "launch, not down 3% before the open", P(not_down), OC),
    Variant("NE30", "notice without a placement, 15 sessions (control)", P(partial(effective, placed=False)), moo(14)),
    Variant("NE30", "placement, 40 sessions after the notice, 15 sessions (control)", P(later), moo(14)),
]  # fmt: skip
