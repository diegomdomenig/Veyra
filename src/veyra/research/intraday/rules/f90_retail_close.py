"""F90: day traders sell into the close what they bought in the day; or wholesalers buy back what they sold
to retail (TS77, the opposite sign)."""

import numpy as np

from . import Spec, Variant, extremes, partial, ratio, sector, sides
from . import _flow_more as F

W = 60


def _retail(D, t):
    """(W + D, N) retail shares bought and sold to ``t``, and all volume."""
    return F.window(D, "rbuy", 0, t, W), F.window(D, "rsell", 0, t, W), F.bars(D, "volume", 0, t, W)


def _share(D, t):
    b, s, v = _retail(D, t)
    return ratio(b + s, v), b[W:] - s[W:]


def ran(D, z=2.0, vol=3.0, how="quintile", t=360, side=1, price=np.inf, enter=None):
    """At 15:30: up ``z`` daily volatilities since the open on ``vol`` times the volume, with a retail share of volume in
    its own top fifth of 60 sessions and retail a net buyer (``quintile``), or 2 deviations above its mean (``two``); None:
    whatever retail did. Short. ``side`` -1: the mirror after a fall."""
    r = side * D.ret(0, t) / D.pre["sigma"]
    with np.errstate(invalid="ignore"):
        ok = (
            D.top(2000) & (r > z) & (D.rvol(0, t) > vol) & (D.pre["pc"] < price) & ~D.early[:, None]
        )
        if how:
            m, net = _share(D, t)
            if how == "quintile":
                ok &= (m[W:] > F.past_quantile(m, W, 0.8, ok)) & (side * net > 0)
            else:
                ok &= F.zscore(m, W) > 2
    return sides(D, -side * ok.astype(float), enter or t)


def odd(D, z=2.0, vol=2.0, t=360):
    """The same with the odd-lot share of trades (2014 on) as the mark of retail."""
    if D.year < 2014:
        return D.frame([], [], 0, [])
    m = ratio(F.window(D, "odd_n", 0, t, W), F.bars(D, "trades", 0, t, W))
    with np.errstate(invalid="ignore"):
        ok = D.top(2000) & (D.ret(0, t) / D.pre["sigma"] > z) & (D.rvol(0, t) > vol)
        ok &= (F.zscore(m, W) > 2) & ~D.early[:, None]
    return sides(D, -ok.astype(float), t)


def net_retail(D, side=1, enter=None, heavy=False, rank=False, t=360):
    """At 15:30: net retail buying over a normal day's volume, in size in its own top 2% of 60 sessions:
    with it. ``heavy``: retail over 10% of volume. ``rank``: the session's top and bottom 5%."""
    b, s, v = _retail(D, t)
    x = ratio(b - s, np.concatenate([np.repeat(D.pre["adv"][:1], W, axis=0), D.pre["adv"]]))
    px = np.concatenate([F.RD._tail(D.year, "close", W)[:, 71], D.price(t)]).astype(np.float64)
    x = x * px
    with np.errstate(invalid="ignore"):
        ok = D.top(2000) & np.isfinite(x[W:]) & ~D.early[:, None]
        if heavy:
            ok &= ratio(b + s, v)[W:] > 0.10
        if rank:
            g = extremes(np.where(ok, x[W:], np.nan), 0.05)
        else:
            g = np.where(
                ok & (np.abs(x[W:]) > F.past_quantile(np.abs(x), W, 0.98, ok)), np.sign(x[W:]), 0
            )
    return sides(D, side * g.astype(float), enter or t)


NO = Spec(exit="open", days=1)
NIGHT = Spec(entry="moc", exit="open", days=1)
main = sector(ran)
two = partial(ran, how="two", vol=2.0)
VARIANTS = [
    Variant("FL18", "main: up 2 volatilities on retail buying, short to close", main, Spec()),
    Variant("FL18", "to the next open", main, NO),
    Variant("FL18", "up 1.5", sector(partial(ran, z=1.5)), Spec()),
    Variant("FL18", "up 3", sector(partial(ran, z=3.0)), Spec()),
    Variant("FL18", "15:00", sector(partial(ran, t=330)), Spec()),
    Variant("FL18", "whatever retail did (control)", sector(partial(ran, how=None)), Spec()),
    Variant("FL18", "mirror: down on retail selling, bought", sector(partial(ran, side=-1)), Spec()),
    Variant("TS86", "main: retail share 2 deviations up, short to close", two, Spec()),
    Variant("TS86", "15:00", partial(two, t=330), Spec()),
    Variant("TS86", "to the next open", two, NO),
    Variant("TS86", "under $20", partial(two, price=20.0), Spec()),
    Variant("TS86", "odd-lot share as the mark", odd, Spec()),
    Variant("TS86", "mirror after a fall, bought", partial(two, side=-1), Spec()),
    Variant("TS77", "main: with net retail buying, to the close", net_retail, Spec()),
    Variant("TS77", "to the next open", net_retail, NO),
    Variant("TS77", "faded, close to open", partial(net_retail, side=-1, enter=370), NIGHT),
    Variant("TS77", "retail over 10% of volume", partial(net_retail, heavy=True), Spec()),
    Variant("TS77", "top and bottom 5% of the session", partial(net_retail, rank=True), Spec()),
]  # fmt: skip
