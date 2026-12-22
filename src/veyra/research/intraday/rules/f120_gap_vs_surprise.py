"""F120: the gap disagrees with the surprise: if it holds for half an hour the guidance was the
story; if it is half gone the open overshot."""

import numpy as np

from . import Spec, Variant, partial, sector
from . import _events as E


def clash(D, held=True, z=1.5, least=0.05, when="pre", top=1000, agree=False, auction=False):
    """Beats of the estimate by ``least`` (a share of it) that gap down, and misses that gap up, beyond
    ``z`` normal nights. ``held``: at 10:00 the move since the open is with the gap or within
    0.25 of its normal size: with the gap; else, where over half the gap is gone, against it.
    ``agree``: gap and surprise agree (control). ``auction``: against the gap at 09:25."""
    e = E.releases(D, when)
    d, j, sd, v = E.cols(e, "d", "j", "side", "value")
    if auction:
        g, s = (x[d, j] for x in E.gap_seen(D))
    else:
        g = D.resid(D.opening("r_on", 30))
        s = (g / D.pre["sig_on"])[d, j]
        g = g[d, j]
    with np.errstate(invalid="ignore"):
        k = (np.abs(s) >= z) & (np.abs(v) >= least) & E.member(D, d, j, top)
        k &= sd * np.sign(g) == (1 if agree else -1)
        if auction:
            return D.frame(d[k], j[k], -5, -np.sign(g[k]), z=s[k])
        r, u, _ = E.move(D, d, j, 0, 30)
        k &= (u * np.sign(g) >= -0.25) if held else (r * np.sign(g) < -np.abs(g) / 2)
    return D.frame(d[k], j[k], 30, np.sign(g[k]) * (1 if held else -1), z=s[k])


hold_, back = sector(clash), sector(partial(clash, held=False))


def nxt(n):
    return Spec(exit="close", days=n)


VARIANTS = [
    Variant("EV55", "main: gap held, follow, next close", hold_, nxt(1)),
    Variant("EV55", "gap held, follow, close", hold_, Spec()),
    Variant("EV55", "gap held, follow, 3 sessions", hold_, nxt(3)),
    Variant("EV55", "over half retraced, against, close", back, Spec()),
    Variant("EV55", "gap agrees with the surprise (control), next close", sector(partial(clash, agree=True)), nxt(1)),
    Variant("EV55", "against the gap in the auction, close", sector(partial(clash, auction=True)), Spec(entry="moo")),
    Variant("EV55", "reported the evening before, next close", sector(partial(clash, when="post")), nxt(1)),
]  # fmt: skip
