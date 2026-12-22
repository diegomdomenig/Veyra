"""F41: on days a sector ETF trades far more than its members, the members' moves against each
other are mechanical and revert."""

import numpy as np

from veyra.research.intraday.r3_data import _roll

from . import Spec, Variant, demean, extremes, partial, ratio, sides


def etf_day(D, t=270, lo=1.5, hi=np.inf, side=-1, news=False, q=0.1):
    """At 14:00, in sectors whose ETF's share of dollar volume since the open is ``lo``-``hi`` times
    its 60-session level: deciles of members' return less the sector's, faded (``side`` -1)."""
    k = t // 5
    dv = np.nansum(np.asarray(D.b.volume[:, :k]) * np.asarray(D.b.vwap[:, :k]), axis=1)
    ok, r = D.top(1000), D.ret(0, t)
    x = np.zeros((D.D, D.N))
    for c in np.unique(D.sector[D.sector >= 0]):
        mem = ok & (D.sector == c)
        sh = ratio(dv[:, c], np.where(mem, dv, 0).sum(axis=1))[:, None]
        rel = ratio(sh, _roll(sh, 60, 20))[:, 0]
        with np.errstate(invalid="ignore"):
            on = (rel > lo) & (rel <= hi)
        e = demean(np.where(mem, r, np.nan), np.where(mem, 0, -1))
        if news is not None:
            d, j = np.nonzero(mem)
            has = np.zeros(mem.shape, bool)
            has[d, j] = D.news_count(d, j, None, t) > 0
            e = np.where(has == news, e, np.nan)
        x += extremes(e, q) * on[:, None] * side
    return sides(D, x, t)


NC = Spec(exit="close", days=1)
VARIANTS = [
    Variant("LL107", "main: ETF share over 1.5x, fade to the next close", etf_day, NC),
    Variant("LL107", "to the close", etf_day, Spec()),
    Variant("LL107", "over 1.25x", partial(etf_day, lo=1.25), NC),
    Variant("LL107", "ordinary days (control)", partial(etf_day, lo=0.75, hi=1.25), NC),
    Variant("LL107", "share under 0.75x: follow", partial(etf_day, lo=0, hi=0.75, side=1), NC),
    Variant("LL107", "with news too", partial(etf_day, news=None), NC),
]
