"""F89: a burst of retail buying while the price spikes marks a local top."""

import warnings

import numpy as np

from veyra.research.intraday import r3_data as RD

from . import Spec, Variant, partial, sides


def frenzy(D, times=5.0, jump=2.0, news=None, top=2000, t=360, down=False):
    """At 15:30: retail buying over ``times`` its 60-session median, more bought than sold, and a
    day's return beyond ``jump`` daily volatilities: short. ``down``: retail selling into a fall
    of the same size, bought."""
    k, a, b = t // 5, *(("rsell", "rbuy") if down else ("rbuy", "rsell"))
    v = np.asarray(D.flow[a][:, :k]).sum(axis=1, dtype=np.float64)
    o = np.asarray(D.flow[b][:, :k]).sum(axis=1, dtype=np.float64)
    x = np.concatenate([RD._flow_tail(D.year, a, 0, k, 60), v])
    med = np.full(v.shape, np.nan)
    sgn = -1 if down else 1
    with np.errstate(invalid="ignore", divide="ignore"), warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        ok = D.top(top) & (v > o) & (sgn * D.ret(None, t) / D.pre["sigma"] > jump)
        for d in np.flatnonzero(ok.any(axis=1)):
            j = np.flatnonzero(ok[d])
            y = x[d : d + 60, j]
            med[d, j] = np.where(np.isfinite(y).sum(axis=0) >= 30, np.nanmedian(y, axis=0), np.nan)
        m = v / med
        ok &= m > times
    d, j = np.nonzero(ok)
    if news is not None:
        has = D.news_count(d, j, None, t) > 0
        ok[d[has != news], j[has != news]] = False
    return sides(D, np.where(ok, -sgn, 0), t, burst=m)


def to(n):
    return Spec(entry="moc", exit="close", days=n)


VARIANTS = [
    Variant("TS76", "main: 5x, 5 sessions", frenzy, to(5)),
    Variant("TS76", "next open", frenzy, Spec(entry="moc", exit="open", days=1)),
    Variant("TS76", "1 session", frenzy, to(1)),
    Variant("TS76", "3 sessions", frenzy, to(3)),
    Variant("TS76", "10 sessions", frenzy, to(10)),
    Variant("TS76", "3x", partial(frenzy, times=3.0), to(5)),
    Variant("TS76", "10x", partial(frenzy, times=10.0), to(5)),
    Variant("TS76", "no news", partial(frenzy, news=False), to(5)),
    Variant("TS76", "with news", partial(frenzy, news=True), to(5)),
    Variant("TS76", "the mirror: retail selling into a fall", partial(frenzy, down=True), to(5)),
]
