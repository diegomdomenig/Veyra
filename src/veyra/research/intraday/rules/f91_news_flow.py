"""F91: when retail and the exchanges disagree after news, the exchanges are right."""

import numpy as np
import polars as pl

from . import Spec, Variant, partial, ratio
from . import _events as E
from . import _flow_more as F


def _sides(D, a, t, w):
    """(w + D, N) imbalance of retail, and of the rest of the signed flow."""
    b, s, rb, rs = (F.window(D, f, a, t, w) for f in ("buy", "sell", "rbuy", "rsell"))
    r = np.where(rb + rs > 0, ratio(rb - rs, np.where(rb + rs > 0, rb + rs, 1)), np.nan)
    x, v = b - s - (rb - rs), b + s - (rb + rs)
    return r, np.where(v > 0, ratio(x, np.where(v > 0, v, 1)), np.nan)


def disagree(D, w=30, pre=False, least=0.7, side=1, top=1000):
    """``w`` minutes after a story or 8-K (the first of the session, 09:40-15:00; ``pre``: out before the open, flow from
    09:30): retail and exchange imbalances of opposite sign, each beyond its own 70th percentile of size in 60
    sessions: with the exchanges."""
    n = 60
    e = E.once(D.events("story", "8-K"))
    if pre:
        e = e.filter(pl.col("t") <= -5).with_columns(a=0)
    else:
        e = e.filter(pl.col("t").is_between(10, 330)).with_columns(a=-(-pl.col("t") // 5) * 5)
        e = e.filter(pl.col("a") + w <= 365)
    d, j, a = E.cols(e, "d", "j", "a")
    k = E.member(D, d, j, top) & ~D.early[d]
    d, j, a = d[k], j[k], a[k]
    out = []
    for q in np.unique(a):
        i = np.flatnonzero(a == q)
        r, x = _sides(D, int(q), int(q) + w, n)
        dd, jj = d[i], j[i]
        past = dd[:, None] + np.arange(n)
        ok = np.ones(i.size, bool)
        for y in (r, x):
            h = np.sort(np.abs(y[past, jj[:, None]]), axis=1)
            m = np.isfinite(h).sum(axis=1)
            lim = h[np.arange(i.size), np.floor(least * np.maximum(m - 1, 0)).astype(int)]
            with np.errstate(invalid="ignore"):
                ok &= (m >= n // 2) & (np.abs(y[n + dd, jj]) >= lim)
        r, x = r[n + dd, jj], x[n + dd, jj]
        with np.errstate(invalid="ignore"):
            ok &= r * x < 0
        out.append(D.frame(dd[ok], jj[ok], int(q) + w, side * np.sign(x[ok])))
    return pl.concat(out) if out else D.frame([], [], 0, [])


def earnings(D, half="faded", z=1.5, only=0, side=1, t=30):
    """At 10:00, reporters whose gap was beyond 1.5 of their nights: those retail traded against most in the first half
    hour (``faded``: the session's upper half of 4 or more, or simply against), with the gap. ``chased``: the
    others."""
    e = E.releases(D)
    d, j = E.cols(e, "d", "j")
    k = E.member(D, d, j, 1000)
    d, j = d[k], j[k]
    g = ratio(D.resid(D.opening("r_on", t)), D.pre["sig_on"])[d, j]
    r = _sides(D, 0, t, 0)[0][d, j]
    with np.errstate(invalid="ignore"):
        k = (np.abs(g) >= z) & np.isfinite(r) & ((only == 0) | (np.sign(g) == only))
    d, j, g, r = d[k], j[k], g[k], r[k]
    x = pl.DataFrame({"d": d, "j": j, "s": np.sign(g), "c": -np.sign(g) * r})
    med = pl.when(pl.len().over("d") >= 4).then(pl.col("c").median().over("d")).otherwise(0.0)
    x = x.filter((pl.col("c") > med) if half == "faded" else (pl.col("c") <= med))
    d, j, s = E.cols(x, "d", "j", "s")
    return D.frame(d, j, t, side * s)


def C(n):
    return Spec(exit="close", days=n)


day = partial(disagree, pre=True)
VARIANTS = [
    Variant("EV18", "main: with the exchanges, 30 minutes after, to the close", disagree, Spec()),
    Variant("EV18", "next close", disagree, C(1)),
    Variant("EV18", "15 minutes after", partial(disagree, w=15), Spec()),
    Variant("EV18", "60 minutes after", partial(disagree, w=60), Spec()),
    Variant("EV18", "news before the open, 10:00 to close", day, Spec()),
    Variant("EV18", "news before the open, 10:00 to next close", day, C(1)),
    Variant("EV72", "main: gap retail fades, with it, next close", earnings, C(1)),
    Variant("EV72", "same close", earnings, Spec()),
    Variant("EV72", "3 sessions", earnings, C(3)),
    Variant("EV72", "falls that retail buys, next close", partial(earnings, only=-1), C(1)),
    Variant(
        "EV72",
        "gap retail chases, with it, next close (control)",
        partial(earnings, half="chased"),
        C(1),
    ),
    Variant(
        "EV72",
        "gap retail chases, faded, same close",
        partial(earnings, half="chased", side=-1),
        Spec(),
    ),
]
