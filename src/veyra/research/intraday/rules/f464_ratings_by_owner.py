"""F464: EV122 again, by who holds the name.

EV122 joins a rating change of the morning in ranks 1001-2000 when the gap agrees. CR-01 and CR-06 then showed, on 2012-2021, that
downgrades of names mostly traded by funds come back on the same day (EV122's own shorts there: -34.1 bp in 2012-2017, -87.1 in
2018-2021), and that names the public trades go on. So those shorts are left out: a downgrade counts only where the name's place by
retail share among the 2,000 members (``f460.crowd``) isn't in the lowest third. A name without trusted retail marks keeps its trade.
Found on 2012-2021, so only 2022 on is a test of it; EV122 itself was looked at in 2022-2023 on 2026-12-22, the change wasn't."""

import numpy as np
import polars as pl

from . import Spec, Variant, partial, sector
from .f142_rating_changes import change
from .f460_noon_and_analysts import crowd


def by_owner(D, kind="kept", **kw):
    """EV122 without its shorts in fund names (``kept``), or those shorts alone (``fund shorts``)."""
    x = change(D, top=2000, lo=1000, **kw)
    if not x.height:
        return x
    d = D.dates.searchsorted(x["session"].to_numpy().astype(D.dates.dtype))
    pos = {s: i for i, s in enumerate(D.ids)}
    j = [pos[s] for s in x["security_id"]]
    with np.errstate(invalid="ignore"):
        low = crowd(D)[d, j] < 1 / 3
    fund = low & (x["side"].to_numpy() < 0)
    return x.filter(pl.Series(~fund if kind == "kept" else fund))


MOO = Spec(entry="moo")
VARIANTS = [
    Variant("EV122", "ranks 1001-2000, no shorts in fund names", sector(by_owner), MOO),
    Variant("EV122", "control: the shorts in fund names", sector(partial(by_owner, kind="fund shorts")), MOO),
]
