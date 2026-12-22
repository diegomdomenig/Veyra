"""F94: spreads are widest just after the open; in stocks with no news and no gap, resting orders earn them.

Only TS102 has a version on bars. FL90, TS100 and TS82 need quotes and queue sizes, which we lack."""

import numpy as np

from . import Spec, Variant, at, partial
from . import _levels as L


def post(D, share=0.25, until=15, calm=True, etf=False, news=False, top=1000):
    """At 09:32, from the high and low of 09:30-09:31: a buy a quarter of the range below its middle and a sale a quarter
    above, live to 09:45; out at the middle by a limit. ``calm``: the residual gap is under half a normal night;
    else over one (control). ``news``: with an item since the last close (control)."""
    if etf:
        ok = np.isin(np.arange(D.N), D.etfs())[None] & ~D.early[:, None]
    else:
        g = np.abs(D.resid(D.opening("r_on", 2)) / D.pre["sig_on"])
        with np.errstate(invalid="ignore"):
            ok = D.top(top) & ((g < 0.5) if calm else (g > 1)) & ~D.early[:, None]
    d, j = np.nonzero(ok)
    if not etf:
        k = L.split_news(D, d, j, 2, news)
        d, j = d[k], j[k]
    h, lo = np.asarray(D.m.high[:, :, :2])[d, j], np.asarray(D.m.low[:, :, :2])[d, j]
    h1, lo1 = h[:, 1].astype(np.float64), lo[:, 1].astype(np.float64)
    h, lo = (
        np.fmax.reduce(h, axis=1).astype(np.float64),
        np.fmin.reduce(lo, axis=1).astype(np.float64),
    )
    m, r = (h + lo) / 2, h - lo
    out = []
    for s in (1, -1):
        lim = m - s * share * r
        lim = np.floor(lim * 100) / 100 if s > 0 else np.ceil(lim * 100) / 100  # whole cents
        with np.errstate(invalid="ignore"):
            # it must rest: the last minute did not trade beyond it
            k = (r > 0.02) & (s * ((lo1 if s > 0 else h1) - lim) >= 0)
        out.append(D.frame(d[k], j[k], 2, np.full(k.sum(), s), limit=lim[k], target=m[k],
                           expire=np.full(k.sum(), until - 1)))  # fmt: skip
    return L.concat(D, out)


def out(m, **kw):
    return at(m, entry="limit", **kw)


M = {"minutes": True}
VARIANTS = [
    Variant(
        "TS102", "main: quarter range, to 09:45, out at the middle or 09:50", post, out(20), **M
    ),
    Variant("TS102", "live to 10:00, out by 10:05", partial(post, until=30), out(35), **M),
    Variant("TS102", "half the range (its extremes)", partial(post, share=0.5), out(20), **M),
    Variant("TS102", "no hedge", post, out(20, hedge=None), **M),
    Variant("TS102", "ranks 1-200", partial(post, top=200), out(20), **M),
    Variant("TS102", "ETFs", partial(post, etf=True), out(20, hedge=None), **M),
    Variant(
        "TS102", "gapped by a night or more (control)", partial(post, calm=False), out(20), **M
    ),
    Variant("TS102", "with news (control)", partial(post, news=True), out(20), **M),
    Variant("TS102", "to the close instead", post, Spec(entry="limit"), **M),
]
