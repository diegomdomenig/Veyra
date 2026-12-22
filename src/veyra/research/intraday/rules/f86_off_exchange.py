"""F86: a move made off exchange is noise, one made on exchange goes on; an unusual dark share with a quiet
price hides an institution."""

import numpy as np

from . import MAD, Spec, Variant, demean, hold, partial, ratio
from . import _flow_more as F
from . import _levels as L


def _share(D, kind, a, t, w):
    """(w + D, N) part of the volume traded off exchange (``trf``), by retail, or off exchange without retail."""
    r = F.window(D, "rbuy", a, t, w) + F.window(D, "rsell", a, t, w) if kind != "trf" else 0.0
    x = F.window(D, "trf", a, t, w) if kind != "retail" else 0.0
    return ratio(x - r if kind == "dark" else x + r, F.bars(D, "volume", a, t, w))


def moves(
    D,
    arm="both",
    z=2 * MAD,
    dev=1.5,
    kind="trf",
    times=range(60, 331, 30),
    start=None,
    since=2012,
    enter=None,
):
    """Every half hour, the first time of a name: a residual move of 2 units in 30 minutes made on a share of volume off
    exchange 1.5 deviations above its norm at that hour is faded; on one 1.5 below, followed.
    ``start``: over the time since this minute instead."""
    seen, out, w = np.zeros((D.D, D.N), bool), [], 60
    if D.year < since:
        return D.frame([], [], 0, [])
    for t in times:
        a = t - 30 if start is None else start
        e = ratio(D.resid(D.ret(a, t), "SPY"), D.vol(a, t, resid=True))
        q = F.zscore(_share(D, kind, a, t, w), w)
        with np.errstate(invalid="ignore"):
            g = np.where(q > dev, -1, np.where(q < -dev, 1, 0))
            if arm != "both":
                g = np.where(g == (-1 if arm == "fade" else 1), g, 0)
            x = np.where(
                (np.abs(e) > z) & D.top(1000) & ~seen & ~D.early[:, None], g * np.sign(e), 0
            )
        d, j = np.nonzero(x)
        seen[d, j] = True
        out.append(D.frame(d, j, enter or t, x[d, j]))
    return L.concat(D, out)


def hidden(D, z=2.0, by="lit", twice=False, enter=370):
    """At 15:30: off-exchange volume that is not retail 2 deviations above its 20 sessions on more than normal
    volume, the price within half a daily volatility of its sector: with the sign of on-exchange flow
    (``lit``) or of the day's blocks. ``twice``: yesterday too."""
    w, t = 20, 360
    s = _share(D, "dark", 0, t, w + 1)
    q = F.zscore(s[1:], w)
    r = demean(np.where(D.top(1000), D.ret(0, t), np.nan), D.sector)
    with np.errstate(invalid="ignore"):
        ok = D.top(1000) & (q > z) & (D.rvol(0, t) > 1) & (np.abs(r) < 0.5 * D.pre["sigma"])
        if twice:
            ok &= np.vstack([np.zeros((1, D.N), bool), q[:-1] > z])
        if by == "lit":
            f = D.ofi(0, t)[0] - F.window(D, "rbuy", 0, t) + F.window(D, "rsell", 0, t)
        else:
            f = F.window(D, "blk_b", 0, t) - F.window(D, "blk_s", 0, t)
    d, j = np.nonzero(np.where(ok, np.sign(np.nan_to_num(f)), 0))
    return D.frame(d, j, enter, np.sign(f[d, j]))


def C(n):
    return Spec(entry="moc", exit="close", days=n)


VARIANTS = [
    Variant("TS72", "main: off exchange faded, on exchange followed, 60 minutes", moves, hold(60)),
    Variant("TS72", "off exchange, faded", partial(moves, arm="fade"), hold(60)),
    Variant("TS72", "on exchange, followed", partial(moves, arm="follow"), hold(60)),
    Variant("TS72", "both, to the close", moves, Spec()),
    Variant("TS72", "retail share instead", partial(moves, kind="retail"), hold(60)),
    Variant("TS72", "2019 on", partial(moves, since=2019), hold(60)),
    Variant("TS72", "whole day at 15:30, to the close", partial(moves, times=(360,), start=0), Spec()),
    Variant("TS72", "whole day, close to open", partial(moves, times=(360,), start=0, enter=370),
            Spec(entry="moc", exit="open", days=1)),
    Variant("FL75", "main: dark share, flat price, sign of lit flow, 2 sessions", hidden, C(2)),
    Variant("FL75", "sign of blocks", partial(hidden, by="blocks"), C(2)),
    Variant("FL75", "1 session", hidden, C(1)),
    Variant("FL75", "5 sessions", hidden, C(5)),
    Variant("FL75", "15:30 to close", partial(hidden, enter=360), Spec()),
    Variant("FL75", "two days running", partial(hidden, twice=True), C(2)),
]  # fmt: skip
