"""F121: after an evening release the move during the call says more about the next session than the
first reaction."""

import numpy as np
import polars as pl

from . import Spec, Variant, partial, sector
from . import _events as E

NPRE = 66


def path(D, how="disagree", least=0.015, active=6, top=1000, lo=0):
    """Results out 16:00-16:30: the first half hour's move and the one from there to the last
    after-hours trade (at least ``active`` five-minute buckets with trades). ``disagree``: with the
    second where it goes the other way by ``least``; ``agree``: with both where the gap to expect
    at 09:25 is smaller; ``head`` / ``call``: with one of them, whatever the other did."""
    e = E.releases(D, "post").with_columns(m=pl.col("t") % 1440).filter(
        pl.col("m").is_between(390, 421) & (pl.col("d") > 0)
    )  # fmt: skip
    d, j, m = E.cols(e, "d", "j", "m")
    x = np.asarray(D.m.ext_close[:, :, NPRE:])[d - 1, j].astype(np.float64)
    c = D.after["close"][d - 1, j]
    k0 = np.minimum((m - 390) // 5 + 6, 47)  # the bucket that ends half an hour after the news
    i = np.arange(48)[None, :]
    ok = np.isfinite(x)

    def last(sel):
        n = np.where(sel, i, -1).max(axis=1, initial=-1)
        return np.where(n >= 0, x[np.arange(d.size), np.maximum(n, 0)], np.nan)

    head, end = last(ok & (i < k0[:, None])), last(ok & (i >= k0[:, None]))
    with np.errstate(invalid="ignore", divide="ignore"):
        a, b = head / c - 1, end / head - 1
        k = ((ok & (i >= k0[:, None])).sum(axis=1) >= active) & E.member(D, d, j, top, lo)
        if how == "disagree":
            k &= (a * b < 0) & (np.abs(b) >= least)
        elif how == "agree":
            g = (E.premarket(D) / D.pre["pc"] - 1)[d, j]
            k &= (a * b > 0) & (np.abs(b) >= least) & (g * np.sign(b) < np.abs(end / c - 1))
        else:
            k &= np.abs(a if how == "head" else b) >= least
    s = a if how == "head" else b
    k &= np.isfinite(s)
    return D.frame(d[k], j[k], -5, np.sign(s[k]), head=a[k], call=b[k])


main = sector(path)
VARIANTS = [
    Variant("EV59", "main: call against first reaction, open to close", main, Spec(entry="moo")),
    Variant("EV59", "to 10:30", main, Spec(entry="moo", exit="minute", at=60)),
    Variant("EV59", "to the next close", main, Spec(entry="moo", exit="close", days=1)),
    Variant("EV59", "both agree, gap smaller", sector(partial(path, how="agree")), Spec(entry="moo")),
    Variant("EV59", "the call's move alone", sector(partial(path, how="call")), Spec(entry="moo")),
    Variant("EV59", "the first reaction alone (control)", sector(partial(path, how="head")), Spec(entry="moo")),
    Variant("EV59", "ranks 1001-2000", sector(partial(path, top=2000, lo=1000)), Spec(entry="moo")),
]  # fmt: skip
