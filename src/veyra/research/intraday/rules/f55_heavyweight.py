"""F55: a heavyweight's own news moves its sector ETF, and members it has nothing to do with; they
come back."""

import numpy as np

from . import Spec, Variant, partial, sides


def drag(D, t=90, weight=0.05, z=4.0, q=0.2, peers=False):
    """A member with an estimated ``weight`` in its sector ETF (its share of the sector's market
    value among the 500 largest names), with news and a residual move beyond ``z`` daily
    volatilities by ``t``. In its sector, names without news that are not its peers (another
    industry, not among its 100 closest by text): the fifth dragged most its way is faded.
    ``peers``: its 10 closest peers instead (are they different?)."""
    cap = np.where(D.pre["member"], D.pre["mcap"], np.nan)
    cut = np.partition(-np.nan_to_num(cap), 499, axis=1)[:, [499]]
    sp = -np.nan_to_num(cap) <= cut
    r = D.ret(None, t)
    e = D.resid(r, "SPY")
    with np.errstate(invalid="ignore", divide="ignore"):
        s = e / D.pre["sigma"]
    x = np.zeros((D.D, D.N))
    ok = D.top(1000)
    for c in np.unique(D.sector[D.sector >= 0]):
        mem = D.sector == c
        tot = np.where(mem & sp, np.nan_to_num(cap), 0)
        with np.errstate(invalid="ignore", divide="ignore"):
            w = tot / tot.sum(axis=1, keepdims=True)
            d, j = np.nonzero((w >= weight) & (np.abs(s) >= z))
        k = D.news_count(d, j, None, t) > 0
        for a, b in zip(d[k], j[k], strict=True):
            n = np.flatnonzero(mem[a] & ok[a] & np.isfinite(e[a]))
            n = n[(n != b) & (D.news_count(np.full(n.size, a), n, None, t) == 0)]
            _, near, _ = D.linked([a], [b], "tnic3", 10 if peers else 100)
            if peers:
                n = n[np.isin(n, near)]
            else:
                n = n[~np.isin(n, near) & (D.pre["sic2"][a, n] != D.pre["sic2"][a, b])]
            if n.size < 5:
                continue
            m = e[a, n] / D.pre["sigma"][a, n] * np.sign(s[a, b])
            top = n[(m >= np.nanquantile(m, 1 - q)) & (m > 0)]
            x[a, top] = -np.sign(s[a, b])
    return sides(D, x, t)


NC = Spec(exit="close", days=1)
MC = Spec(entry="moc", exit="close", days=1)
end = partial(drag, t=370)
VARIANTS = [
    Variant("LL14", "main: 11:00, next close", drag, NC),
    Variant("LL14", "11:00, same close", drag, Spec()),
    Variant("LL14", "10:00, next close", partial(drag, t=30), NC),
    Variant("LL14", "at the close, next close", end, MC),
    Variant("LL14", "at the close, next open", end, Spec(entry="moc", exit="open", days=1)),
    Variant("LL14", "at the close, weight 3%, next close", partial(end, weight=0.03), MC),
    Variant("LL14", "at the close, z2.5, next close", partial(end, z=2.5), MC),
]
