"""F54: money that moves between sectors in the morning keeps moving to the close."""

import numpy as np

from . import Spec, Variant, partial, ratio, sides

ETFS = ("XLB", "XLC", "XLE", "XLF", "XLI", "XLK", "XLP", "XLRE", "XLU", "XLV", "XLY", "SMH", "KRE",
        "XBI", "XOP", "XRT", "ITB", "GDX", "IYR")  # fmt: skip


def etfs(D, t=120, start=None, n=3, spread=False, side=1):
    """The ``n`` strongest and weakest sector ETFs since ``start`` (None: the previous close), less
    beta x SPY, over their volatility. ``spread``: only on days they are further apart than on
    the median of the previous 60 sessions."""
    c = D.etfs(*ETFS)
    z = ratio(D.resid(D.ret(start, t), "SPY"), D.vol(start, t, resid=True))[:, c]
    ok = np.isfinite(z)
    r = np.argsort(np.argsort(np.where(ok, z, np.inf), axis=1), axis=1)
    k = ok.sum(axis=1, keepdims=True)
    g = np.where(ok & (k >= 10), (r >= k - n).astype(int) - (r < n), 0)
    if spread:
        s = np.nanstd(np.where(ok, z, np.nan), axis=1)
        on = np.array([i >= 20 and s[i] > np.nanmedian(s[max(i - 60, 0) : i]) for i in range(D.D)])
        g = g * on[:, None]
    x = np.zeros((D.D, D.N))
    x[:, c] = g * side
    return sides(D, x, t)


def industries(D, t=150, start=None, n=3, half="laggards", least=15):
    """Members without news of the ``n`` best and worst industries (average return since
    ``start``): the half that moved least relative to it, or most (``leaders``), or ``all``."""
    r, ok, sic = D.ret(start, t), D.top(2000), D.pre["sic2"]
    d, j = np.nonzero(ok)
    quiet = np.zeros(ok.shape, bool)
    quiet[d, j] = D.news_count(d, j, None, t) == 0
    x = np.zeros((D.D, D.N))
    for i in range(D.D):
        c = np.flatnonzero(ok[i] & np.isfinite(r[i]) & (sic[i] >= 0))
        G = np.bincount(sic[i, c])
        s = np.bincount(sic[i, c], np.clip(r[i, c], -0.2, 0.2))
        g = np.flatnonzero(least <= G)
        if g.size < 4 * n:
            continue
        g = g[np.argsort(s[g] / G[g])]
        for sg, pick in ((1, g[-n:]), (-1, g[:n])):
            for q in pick:
                m = c[sic[i, c] == q]
                e = sg * r[i, m]
                k = {"laggards": e < np.median(e), "leaders": e >= np.median(e)}.get(half, e == e)
                x[i, m[k]] = sg
    return sides(D, x * quiet, t)


VARIANTS = [
    Variant("LL67", "main: 11:30, 3 against 3", etfs, Spec()),
    Variant("LL67", "10:00", partial(etfs, t=30), Spec()),
    Variant("LL67", "13:00", partial(etfs, t=210), Spec()),
    Variant("LL67", "15:00", partial(etfs, t=330), Spec()),
    Variant("LL67", "from the open, 11:30", partial(etfs, start=0), Spec()),
    Variant("LL67", "13:00, sectors far apart", partial(etfs, t=210, spread=True), Spec()),
    Variant("LL67", "11:30 to the next close", etfs, Spec(exit="close", days=1)),
    Variant("LL67", "15:40 reversal, close to open", partial(etfs, t=370, side=-1), Spec(entry="moc", exit="open", days=1)),
    Variant("LL12", "main: 12:00, laggards", industries, Spec()),
    Variant("LL12", "10:30", partial(industries, t=60), Spec()),
    Variant("LL12", "14:00", partial(industries, t=270), Spec()),
    Variant("LL12", "from the open", partial(industries, start=0), Spec()),
    Variant("LL12", "leaders of the same industries", partial(industries, half="leaders"), Spec()),
    Variant("LL12", "all members", partial(industries, half="all"), Spec()),
    Variant("LL12", "laggards to the next open", industries, Spec(exit="open", days=1)),
]  # fmt: skip
