"""F202 (round 4): controls of the best single cluster of version 2a, the text peers' gap that a name has not
followed yet. Same signal and threshold as there (a mean peer gap over one normal night)."""

import numpy as np

from . import Spec, Variant, partial, sector, sides
from . import _events as E
from . import _r4book as B
from . import _r4night as N


def gap(D, rand=False, own="none", news=None, t=-5):
    """``rand``: the peers' gaps handed to other names of the sector first; ``own`` "there": the name's own gap
    is already half the peers' or more; ``news``: with or without news of its own by 09:25."""
    s = np.where(D.top(2000), np.clip(E.gap_seen(D)[1], -B.CAP, B.CAP), np.nan)
    ok = D.top(1500) & ~D.early[:, None]
    m = N.group_mean(D, B.shuffled(D, s) if rand else s, ok=ok)
    with np.errstate(invalid="ignore"):
        there = np.sign(m) * s > np.abs(m) / 2
        x = np.where(ok & (np.abs(m) > 1) & (there if own == "there" else ~there), np.sign(m), 0)
    if news is not None:
        x = np.where(N.news(D, -5) == news, x, 0)
    return sides(D, x, t)


OC, S = Spec(entry="moo"), sector
VARIANTS = [
    Variant("FT39", "links alone, random peers of the sector (control)", S(partial(gap, rand=True)), OC),
    Variant("FT39", "links alone, own gap already there (control)", S(partial(gap, own="there")), OC),
    Variant("FT39", "links alone, no news of its own", S(partial(gap, news=False)), OC),
    Variant("FT39", "links alone, entered at 09:35", S(partial(gap, t=5)), Spec()),
]  # fmt: skip
