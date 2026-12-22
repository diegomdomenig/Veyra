"""F64: two share classes of one company drift apart for minutes and come back."""

from functools import lru_cache

import numpy as np
import polars as pl

from . import Spec, Variant, hold, partial


@lru_cache(maxsize=1)
def _pairs():
    from veyra.links import common

    p = common.company_pairs()
    return p.filter(pl.col("a") < pl.col("b"))


def spread(D, k=4.0, least=5e-4, back=5, every=5, legs="both"):
    """Every ``every`` minutes 09:45-15:30: the log price ratio of two classes against its median
    over the previous ``back`` sessions, beyond ``k`` median absolute deviations and ``least``. The
    cheap class is bought and the dear one sold. ``legs``: ``thin`` trades only the less liquid
    one. A pair trades again only after the gap has closed to half."""
    pos = {s: i for i, s in enumerate(D.ids)}
    out = []
    for a, b in _pairs().iter_rows():
        if a not in pos or b not in pos:
            continue
        i, j = pos[a], pos[b]
        both = D.top(2000)[:, i] & D.top(2000)[:, j]
        x = np.log(np.asarray(D.m.px[:, i], np.float64)) - np.log(
            np.asarray(D.m.px[:, j], np.float64)
        )
        for d in np.flatnonzero(both):
            if d < back or D.early[d]:
                continue
            h = x[d - back : d].ravel()
            h = h[np.isfinite(h)]
            if h.size < 200:
                continue
            m = np.median(h)
            mad = np.median(np.abs(h - m))
            if abs(m) > 0.25 or mad > 0.01:  # not twins: a predecessor, or another claim
                continue
            on = False
            lim = max(k * mad, least)
            for t in range(15, 361, every):
                last = x[d, t - 2 : t]  # both traded within two minutes
                v = last[np.isfinite(last)]
                if not v.size:
                    continue
                e = v[-1] - m
                if on and abs(e) < lim / 2:
                    on = False
                if not on and abs(e) >= lim:
                    on = True
                    sg = -np.sign(e)
                    thin = i if D.pre["adv"][d, i] < D.pre["adv"][d, j] else j
                    for c, s in ((i, sg), (j, -sg)):
                        if legs == "both" or c == thin:
                            out.append((d, c, t, s, e * 1e4))
    if not out:
        return D.frame([], [], 0, [], gap=np.zeros(0))
    d, c, t, s, e = np.array(out).T
    return D.frame(d.astype(int), c.astype(int), t.astype(int), s, gap=e)


U = {"hedge": None}
M = {"minutes": True}
VARIANTS = [
    Variant("LL56", "main: 4 MAD, both legs, to the close", spread, Spec(**U), "each leg counts as a trade: a pair earns twice this", **M),
    Variant("LL56", "60 minutes", spread, hold(60, **U), **M),
    Variant("LL56", "15 minutes", spread, hold(15, **U), **M),
    Variant("LL56", "6 MAD, to the close", partial(spread, k=6.0), Spec(**U), **M),
    Variant("LL56", "10 bp at least, to the close", partial(spread, least=1e-3), Spec(**U), **M),
    Variant("LL56", "20 bp at least, to the close", partial(spread, least=2e-3), Spec(**U), **M),
    Variant("LL56", "entered 2 minutes later, 60 minutes", spread, hold(60, delay=2, **U), "a gain that vanishes was the bounce", **M),
    Variant("LL56", "the less liquid class alone, 60 minutes", partial(spread, legs="thin"), hold(60, **U), **M),
    Variant("LL56", "to the next close", spread, Spec(exit="close", days=1, **U), **M),
]  # fmt: skip
