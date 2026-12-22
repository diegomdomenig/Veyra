"""F50: today's return of an industry's large firms and its small firms' night and next day."""

import numpy as np

from . import Spec, Variant, partial, sides

T = 370


def _tiers(D):
    """Members above (1) and below (-1) their industry's median market value."""
    sic, cap = D.pre["sic2"], np.where(D.pre["member"], D.pre["mcap"], np.nan)
    out = np.zeros(sic.shape, np.int8)
    for d in range(D.D):
        for g in np.unique(sic[d][sic[d] >= 0]):
            c = np.flatnonzero((sic[d] == g) & np.isfinite(cap[d]))
            if c.size >= 10:
                m = np.median(cap[d, c])
                out[d, c] = np.where(cap[d, c] >= m, 1, -1)
    return out


def small(D, start=None, q=0.2, quiet=False, next_day=False, own=False):
    """At 15:40: the small tier of industries whose large tier's return (less beta x SPY) is in
    the top fifth of industries, against the bottom fifth. ``next_day``: decided the next 09:25 from
    the same signal. ``own``: rank on the small tier's own return (the control)."""
    tier, sic = _tiers(D), D.pre["sic2"]
    e = D.resid(D.ret(start, T), "SPY")
    G = int(sic.max()) + 1
    key = np.arange(D.D)[:, None] * G + np.maximum(sic, 0)
    use = (tier == (-1 if own else 1)) & np.isfinite(e)
    n = np.bincount(key[use], minlength=D.D * G)
    s = np.bincount(key[use], np.clip(e[use], -0.2, 0.2), minlength=D.D * G)
    with np.errstate(invalid="ignore", divide="ignore"):
        m = np.where(n >= 5, s / n, np.nan).reshape(D.D, G)
    k = np.isfinite(m).sum(axis=1, keepdims=True)
    rank = np.argsort(np.argsort(np.where(np.isfinite(m), m, np.inf), axis=1), axis=1)
    c = np.maximum(np.round(q * k), 1)
    g = np.where(np.isfinite(m) & (k >= 10), (rank >= k - c).astype(int) - (rank < c), 0)
    x = np.take_along_axis(g, np.maximum(sic, 0), axis=1) * ((tier == -1) & D.top(2000))
    if quiet:  # names that traded less than usual so far
        with np.errstate(invalid="ignore"):
            x = x * (D.rtrades(0, T) < 1)
    if next_day:
        x = np.vstack([np.zeros((1, D.N)), x[:-1]]) * D.top(2000)
        return sides(D, x, -5)
    return sides(D, x, T)


N = Spec(entry="moc", exit="open", days=1)
VARIANTS = [
    Variant("LL114", "main: close to the next open", small, N),
    Variant("LL114", "next open to close", partial(small, next_day=True), Spec(entry="moo")),
    Variant("LL114", "close to close", small, Spec(entry="moc", exit="close", days=1)),
    Variant("LL114", "large firms' last 2 hours, to the open", partial(small, start=250), N),
    Variant("LL114", "quiet small firms, to the open", partial(small, quiet=True), N),
    Variant(
        "LL114", "ranked on the small firms' own return", partial(small, own=True), N, "control"
    ),
]
