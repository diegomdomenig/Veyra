"""F47: a stock that falls below $5 leaves some mandates and margin accounts: pressure, then a bounce."""

import numpy as np

from . import Spec, Variant, partial, sides
from . import _levels as L


def cross(D, at=5.0, side=-1, t1=360):
    """The first 5-minute close under ``at`` (by 5 cents) after 20 sessions above it: short. ``side`` 1: the
    first over it after 20 sessions below: long."""
    s = side
    lv = at + s * 0.05
    with np.errstate(invalid="ignore"):
        e = L.past(D, "low", 20, "min") > at if s < 0 else L.past(D, "high", 20, "max") < at
    seen, out = np.zeros((D.D, D.N), bool), []
    for b in L.walk(D, 0, t1 // 5 - 1):
        with np.errstate(invalid="ignore"):
            x = e & D.top(2000) & ~seen & (s * (b.c - lv) > 0) & ~D.early[:, None]
        d, j = np.nonzero(x)
        seen[d, j] = True
        out.append(D.frame(d, j, b.t, np.full(d.size, s)))
    return L.concat(D, out)


def after(D, at=5.0, lag=2, side=1, t=370):
    """``lag`` sessions after the first daily low under ``at`` (by 5 cents) in 20: decided at ``t``."""
    n = 24
    c, low = L.shares(D, n), L.hist(D, "low", n)
    x = np.zeros((D.D, D.N))
    for d in range(D.D):
        i = n + d - lag  # the session of the cross, in its own shares
        with np.errstate(invalid="ignore"):
            before = np.fmin.reduce(low[i - 20 : i] * c[i - 20 : i], axis=0) / c[i]
            x[d] = (low[i] < at - 0.05) & (before > at)
    return sides(D, side * x * D.pre["member"], t)


def closed_below(D, at=5.0):
    """The first close under ``at`` in 20 sessions was yesterday's: short in the opening auction."""
    c = L.shares(D, 22)
    p = L.hist(D, "close", 22) * c
    x = np.zeros((D.D, D.N))
    for d in range(D.D):
        i = 21 + d
        with np.errstate(invalid="ignore"):
            x[d] = (p[i] / c[i] < at) & (np.fmin.reduce(p[i - 20 : i], axis=0) / c[i] >= at)
    return sides(D, -x * D.pre["member"], -5)


BACK = Spec(entry="moc", exit="close", days=3)
VARIANTS = [
    Variant("FL98", "main: first fall below $5, short to the close", cross, Spec()),
    Variant("FL98", "placebo: $6", partial(cross, at=6.0), Spec()),
    Variant("FL98", "placebo: $4", partial(cross, at=4.0), Spec()),
    Variant("FL98", "bounce: bought two sessions later, 3 sessions", after, BACK),
    Variant("FL98", "bounce, placebo $6", partial(after, at=6.0), BACK),
    Variant("FL98", "back above $5, bought to the close", partial(cross, side=1), Spec()),
    Variant(
        "FL98",
        "first close below $5, short from the next open to the close",
        closed_below,
        Spec(entry="moo"),
    ),
]
