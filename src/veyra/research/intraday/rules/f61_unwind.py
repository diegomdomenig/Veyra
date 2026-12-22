"""F61: when quantitative books are cut, the standard styles lose together from the morning.

The usual size of the morning's return comes from earlier sessions of the same year (up to 250, at
least 40), so nothing triggers in January and February."""

import numpy as np

from . import Spec, Variant, extremes, partial, sides
from . import _cross as X

NAMES = ("momentum", "value", "quality", "calm", "week")


def book(D):
    """(D, N) the net positions of the consensus book, the sum of five style books."""
    return sum(extremes(X.styles(D)[q]).astype(float) for q in NAMES)


def morning(D, t=90):
    r = D.resid(D.ret(None, t), "SPY")
    x = np.stack([X.spread(extremes(X.styles(D)[q]), r) for q in NAMES])
    return x


def alarm(D, z=3.0, t=90, least=4):
    """(D,) sessions on which the composite is under -``z`` at ``t``, ``least`` styles of five lose,
    and SPY has moved less than its usual amount."""
    x = morning(D, t)
    s = X.zpast(x.mean(axis=0), 250, 40)
    m = D.ret(None, t)[:, D.etf["SPY"]] / D.vol(None, t)[:, D.etf["SPY"]]
    with np.errstate(invalid="ignore"):
        return (s <= -z) & ((x < 0).sum(axis=0) >= least) & (np.abs(m) < 1)


def with_it(D, z=3.0, t=90):
    """At 11:00: short the book."""
    w = book(D) * alarm(D, z, t)[:, None]
    return sides(D, -w, t, weight=np.abs(w))


def after(D, z=3.0, wait=False):
    """Long the book at the close of the first session after an alarm (at most ten later) on which it is
    up by 15:40. ``wait``: at the close of the second session, whatever it did."""
    on, x, t = alarm(D, z), morning(D, 370).mean(axis=0), 370
    go = np.zeros(D.D, bool)
    for d in np.flatnonzero(on):
        if wait:
            if d + 2 < D.D:
                go[d + 2] = True
            continue
        up = [i for i in range(d + 1, min(d + 11, D.D)) if x[i] > 0]
        if up:
            go[up[0]] = True
    w = book(D) * go[:, None]
    return sides(D, w, t, weight=np.abs(w))


N = Spec(hedge=None)
L2 = Spec(entry="moc", exit="close", days=5, hedge=None)
VARIANTS = [
    Variant("LL71", "main: with it, 11:00 to the close, -3", with_it, N, "one style's position a name counts as weight 1"),
    Variant("LL71", "with it, -2.5", partial(with_it, z=2.5), N),
    Variant("LL71", "with it, -2", partial(with_it, z=2.0), N),
    Variant("LL71", "against it after the first good day, 5 sessions, -3", after, L2),
    Variant("LL71", "against it, -2.5", partial(after, z=2.5), L2),
    Variant("LL71", "against it, -2", partial(after, z=2.0), L2),
    Variant("LL71", "against it on the second session, -2", partial(after, z=2.0, wait=True), L2),
]  # fmt: skip
