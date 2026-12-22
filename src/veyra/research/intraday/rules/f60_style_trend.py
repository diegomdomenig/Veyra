"""F60: a style rotation is traded over hours: its morning goes on in the afternoon."""

import numpy as np

from . import Spec, Variant, extremes, partial
from . import _cross as X

NAMES = ("momentum", "value", "size", "beta", "calm", "reversal", "quality")


def trend(D, t=180, z=1.5, most=0, side=1, names=NAMES):
    """Deciles of each style within sector (ranks 1-1,000), long against short: the return since the
    previous close beyond ``z`` of its last 60 sessions decides the direction. Weights are added over
    the styles. ``most``: only the names with the largest totals, half long and half short."""
    r = D.resid(D.ret(None, t), "SPY")
    w = np.zeros((D.D, D.N))
    for q in names:
        x = extremes(X.styles(D)[q])
        s = X.zpast(X.spread(x, r))
        with np.errstate(invalid="ignore"):
            on = np.where(np.abs(s) >= z, np.sign(s), 0)
        w += x * on[:, None]
    if most:
        o = np.argsort(-w, axis=1, kind="stable")
        keep = np.zeros(w.shape, bool)
        np.put_along_axis(keep, o[:, : most // 2], True, axis=1)
        np.put_along_axis(keep, o[:, -(most // 2) :], True, axis=1)
        w = np.where(keep, w, 0)
    d, j = np.nonzero(w)
    return X.net(D, d, j, t, side * w[d, j])


def last_half_hour(D, t=360):
    """Every day at 15:30: short the mispricing styles (value, momentum, quality, calm), which are said to
    give back at the end of the day."""
    w = sum(
        extremes(X.styles(D)[q]).astype(float) for q in ("value", "momentum", "quality", "calm")
    )
    d, j = np.nonzero(w)
    return X.net(D, d, j, t, -w[d, j])


N = Spec(hedge=None)
VARIANTS = [
    Variant("LL70", "main: 12:30, beyond 1.5, close", trend, N),
    Variant("LL70", "11:00", partial(trend, t=90), N),
    Variant("LL70", "14:00", partial(trend, t=270), N),
    Variant("LL70", "every day (control)", partial(trend, z=0.0), N),
    Variant("LL70", "the 30 largest net positions", partial(trend, most=30), N),
    Variant("LL70", "to the next open", trend, Spec(hedge=None, exit="open", days=1)),
    Variant("LL70", "unconditional, last half hour", last_half_hour, N),
]
