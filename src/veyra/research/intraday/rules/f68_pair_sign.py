"""F68: how a rival moved on a company's past shocks says how it will move on today's."""

import numpy as np
import polars as pl

from . import Spec, Variant, hold, partial, sector
from . import _events as E
from .f34_shock import shocks


def learned(
    D, kind="tnic3", k=5, least=6, tstat=2.0, sign=0, z=4.0, share=0.5, results=True, top=2000
):
    """Triggers: a half-hour residual move beyond ``z`` with news, or at 09:45 a results gap beyond 3
    daily volatilities. For each of the ``k`` closest rivals: its average residual return, signed by
    the company's, on the company's past days beyond 3 volatilities (last five years, at least ``least``).
    Where the t-statistic is over ``tstat``: with the learned sign if the rival has not yet gone half
    the usual way. ``sign``: -1 only pairs that move apart."""
    x = shocks(D, 30, 2.5)
    x = x.filter((pl.col("z").abs() >= z) & (pl.col("n_win") > 0))
    x = x.unique(["d", "j"], keep="first", maintain_order=True)
    d, j, t = E.cols(x, "d", "j", "t")
    a, _, _ = E.move(D, d, j, t - 30, t, "SPY")
    t0 = t - 30
    if results:
        f, g = E.cols(E.releases(D), "d", "j")
        m, s, _ = E.move(D, f, g, -1, 15, "SPY", unit="day")
        q = np.abs(s) >= 3
        d, j, a = np.r_[d, f[q]], np.r_[j, g[q]], np.r_[a, m[q]]
        t, t0 = np.r_[t, np.full(q.sum(), 15)], np.r_[t0, np.full(q.sum(), -1)]
    r, o, _ = D.linked(d, j, kind, k)
    out = []
    for lo in range(0, r.size, 4000):  # five years a row: a few thousand at once
        i = slice(lo, lo + 4000)
        zi = D.history(d[r[i]], j[r[i]], 1250, "z")
        ei, eo = D.history(d[r[i]], j[r[i]], 1250), D.history(d[r[i]], o[i], 1250)
        with np.errstate(invalid="ignore", divide="ignore"):
            ok = (np.abs(zi) >= 3) & np.isfinite(eo)
            n = ok.sum(axis=1)
            y = np.where(ok, np.sign(zi) * np.clip(eo, -0.2, 0.2), 0)
            mu = y.sum(axis=1) / n
            sd = np.sqrt(np.maximum((y * y).sum(axis=1) / n - mu * mu, 0))
            base = np.where(ok, np.abs(ei), 0).sum(axis=1) / n
            ts = np.where(n >= least, mu / (sd / np.sqrt(n)), np.nan)
            out.append(np.stack([ts, mu / base]))
    if not out:
        return D.frame([], [], 0, [])
    ts, ratio = np.concatenate(out, axis=1)
    want = ratio * a[r]
    own, _, _ = E.move(D, d[r], o, t0[r], t[r], "SPY")
    with np.errstate(invalid="ignore"):
        ok = (
            (np.abs(ts) >= tstat)
            & (own * np.sign(want) < share * np.abs(want))
            & E.member(D, d[r], o, top)
        )
        if sign:
            ok &= np.sign(ts) == sign
    r, o, want = r[ok], o[ok], want[ok]
    x = D.frame(d[r], o, t[r], np.sign(want), want=want * 1e4).sort("session", "t", "security_id")
    return x.unique(["session", "security_id"], keep="first", maintain_order=True)


main = sector(learned)
VARIANTS = [
    Variant("LL32", "main: text rivals, learned sign, close", main, Spec()),
    Variant("LL32", "30 minutes", main, hold(30)),
    Variant("LL32", "next close", main, Spec(exit="close", days=1)),
    Variant("LL32", "pairs that move apart, close", sector(partial(learned, sign=-1)), Spec()),
    Variant("LL32", "pairs that move apart, t over 1, next close", sector(partial(learned, sign=-1, tstat=1.0)),
            Spec(exit="close", days=1)),
    Variant("LL32", "t over 3, close", sector(partial(learned, tstat=3.0)), Spec()),
    Variant("LL32", "news shocks only, close", sector(partial(learned, results=False)), Spec()),
]  # fmt: skip
