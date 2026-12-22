"""F24: opening-range breakout in the stocks with the most unusual first minutes."""

import numpy as np

from . import Spec, Variant, partial


def orb(D, m=5, n=20, least=3.0, stop=0.1, lo=0, hi=2000, news=None, until=60):
    """The ``n`` stocks (price over $10) with the largest relative volume in the first ``m``
    minutes, above ``least``: bought when a later minute trades above that range's high after an up
    start (sold below its low after a down start) by ``until``. The order goes in after the
    minute that broke, so slippage is in the fill. ``stop``: at this share of a normal day's
    range from the broken level."""
    k = m // 5  # a name whose opening auction has not printed by then has no opening range yet
    v = np.where(D.top(hi, lo) & (D.pre["pc"] > 10), D.rvol(0, m), np.nan)
    v = np.where(v > least, v, np.nan)
    rank = np.argsort(np.argsort(-np.nan_to_num(v, nan=-1.0), axis=1), axis=1)
    p, o = D.price(m), D.opening("open", m)
    side = np.sign(p - o)
    ok = np.isfinite(v) & (rank < n) & (side != 0) & np.isfinite(side)
    d, j = np.nonzero(ok)
    if news is not None:
        has = D.news_count(d, j, None, m) > 0
        d, j = d[has == news], j[has == news]
    sd = side[d, j]
    top = np.nanmax(D.b.high[:, :k], axis=1)[d, j]
    bot = np.nanmin(D.b.low[:, :k], axis=1)[d, j]
    level = np.where(sd > 0, top, bot)
    H, L = np.asarray(D.m.high[d, j, m:until]), np.asarray(D.m.low[d, j, m:until])
    with np.errstate(invalid="ignore"):
        hit = np.where(sd[:, None] > 0, level[:, None] < H, level[:, None] > L)
    q = hit.any(axis=1)
    t = m + hit.argmax(axis=1) + 1
    atr = D.pre["sig_id"][d, j] * D.pre["pc"][d, j] * 1.5
    d, j, t, sd, level, atr = (a[q] for a in (d, j, t, sd, level, atr))
    cols = {"stop": level - sd * stop * atr} if stop else {}
    return D.frame(d, j, t, sd, open_vol_ratio=v[d, j], **cols)


W1 = Spec(width=1)
VARIANTS = [
    Variant("TS30", "main: 5 minutes, tight stop, close", orb, W1, minutes=True),
    Variant("TS30", "no stop", partial(orb, stop=0), W1, minutes=True),
    Variant("TS30", "wider stop (half a day's range)", partial(orb, stop=0.5), W1, minutes=True),
    Variant("TS30", "15-minute range", partial(orb, m=15, until=90), W1, minutes=True),
    Variant("TS30", "with news", partial(orb, news=True), W1, minutes=True),
    Variant("TS30", "without news", partial(orb, news=False), W1, minutes=True),
    Variant("TS30", "out at 12:00", orb, Spec(width=1, exit="minute", at=150), minutes=True),
    Variant("TS30", "entered a minute later", orb, Spec(width=1, delay=1), minutes=True),
    Variant("TS30", "ranks 1-1000", partial(orb, hi=1000), W1, minutes=True),
]
