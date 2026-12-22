"""F87: a surge of contingent trades is the stock side of large option positions.

The tape's contingent-trade codes appear in 2016 (about 1% of volume from then on, in half of the names a day), so
2017 on. They are not signed in our data: the day's net block sign stands in. Most names trade none
on most days, so the norm is the mean of 60 sessions, not the median."""

import numpy as np

from . import Spec, Variant, partial, ratio
from . import _flow_more as F
from . import _levels as L
from ._events import lately, mask


def surge(D, times=10.0, share=0.02, side=-1, calm=False, t=360, enter=370):
    """At 15:30: contingent trades 10 times their 60-session mean and over 2% of a normal day's volume. Net blocks
    sold: bought (the option side is likely long calls), and the other way round. ``side`` 0: all bought (what a
    surge does by itself). ``calm``: no earnings in the last 5 sessions."""
    if D.year < 2017:
        return D.frame([], [], 0, [])
    w = 60
    q = F.window(D, "qct", 0, t, w)
    with np.errstate(invalid="ignore"):
        ok = D.top(1000) & (q[w:] > times * L.RD._past_moments(q, w)[0][w:])
        ok &= (q[w:] > share * ratio(D.pre["adv"], D.pre["pc"])) & ~D.early[:, None]
        n = np.sign(np.nan_to_num(F.window(D, "blk_b", 0, t) - F.window(D, "blk_s", 0, t)))
    if calm:
        m = mask(D, D.events("release"))
        ok &= ~lately(m, 5) & ~mask(D, D.events("release").filter(L.pl.col("t") <= 5))
    d, j = np.nonzero(ok & (n != 0) if side else ok)
    return D.frame(d, j, enter, side * n[d, j] if side else np.ones(d.size))


def intraday(D, times=10.0, share=0.02):
    """The first quarter hour that contingent trades so far today pass that level, 15 minutes later."""
    if D.year < 2017:
        return D.frame([], [], 0, [])
    seen, out, w = np.zeros((D.D, D.N), bool), [], 60
    norm = L.RD._past_moments(F.window(D, "qct", 0, 390, w), w)[0][w:]
    adv = ratio(D.pre["adv"], D.pre["pc"])
    for t in range(15, 316, 15):
        q = F.window(D, "qct", 0, t)
        with np.errstate(invalid="ignore"):
            hit = D.top(1000) & ~seen & (q > times * norm) & (q > share * adv) & ~D.early[:, None]
        n = np.nan_to_num(F.window(D, "blk_b", t - 15, t) - F.window(D, "blk_s", t - 15, t))
        seen |= hit
        d, j = np.nonzero(hit & (n != 0))
        out.append(D.frame(d, j, t + 15, -np.sign(n[d, j])))
    return L.concat(D, out)


def C(n):
    return Spec(entry="moc", exit="close", days=n)


note = "signed by the day's net blocks: contingent trades are unsigned"
VARIANTS = [
    Variant("TS80", "main: surge, against the stock leg, 3 sessions", surge, C(3), note),
    Variant("TS80", "1 session", surge, C(1), note),
    Variant("TS80", "no earnings in 5 sessions", partial(surge, calm=True), C(3), note),
    Variant("TS80", "15 minutes after, to the close", intraday, Spec(), note),
    Variant("TS80", "any surge, bought, 3 sessions", partial(surge, side=0), C(3)),
]
