"""F1: a stock whose opening gap is short of what its sector, or bonds, oil, gold and credit, imply
closes the shortfall in the first hour."""

import numpy as np

from . import Spec, Variant, at, demean, extremes, partial, ratio, sector, sides


def sector_gap(D, z=1.5, t=5, thin=False, top=1000, lo=0, to="sector", q=0.1):
    """On days the sector ETF (or SPY) gaps more than ``z`` normal gaps: deciles, across its
    names without news, of beta x its gap less the name's own. ``thin``: only names whose opening
    auction traded less than its median."""
    g = D.opening("r_on", t)
    e = np.full(D.sector.shape, D.etf["SPY"]) if to == "spy" else D.sector
    c = np.maximum(e, 0)
    ge = np.take_along_axis(g, c, axis=1)
    ze = ratio(ge, np.take_along_axis(D.pre["sig_on"], c, axis=1))
    b = np.nan_to_num(D.pre["beta" if to == "spy" else "beta_sec"], nan=1.0)
    with np.errstate(invalid="ignore"):
        ok = D.top(top, lo) & (e >= 0) & (np.abs(ze) >= z) & D.opening("open_ok", t)
        if thin:
            ok &= D.opening("open_vol", t) < D.pre["open_vol20"]
    d, j = np.nonzero(ok)
    ok[d, j] = D.news_count(d, j, None, t) == 0
    short = np.where(ok, b * ge - g, np.nan)
    return sides(D, extremes(demean(short, e), q), t)


MACRO = ("TLT", "USO", "GLD", "HYG")


def macro_gap(D, names=MACRO, z=1.5, n=20, t=5, w=250):
    """Mornings when TLT, USO, GLD or HYG has moved (less beta x SPY) by 09:25 more than ``z``
    daily deviations: what each name's 250-day betas to them imply, less its own residual gap;
    the ``n`` largest shortfalls on each side."""
    spy = D.etf["SPY"]
    cols = [D.etf[k] for k in names if k in D.etf]
    last = np.full((D.D, D.N), np.nan)
    use = [spy, *cols]
    for k in range(48, 65):  # 08:00-09:25
        a = np.asarray(D.m.ext_close[:, use, k], np.float64)
        last[:, use] = np.where(np.isfinite(a), a, last[:, use])
    r = ratio(last, D.pre["pc"]) - 1
    f = r[:, cols] - np.nan_to_num(D.pre["beta"][:, cols], nan=0.0) * r[:, [spy]]
    own = D.resid(D.opening("r_on", t), "SPY")
    ok = D.top(1000)
    d, j = np.nonzero(ok)
    ok[d, j] = D.news_count(d, j, None, t) == 0
    out = np.zeros((D.D, D.N))
    alln = np.arange(D.N)
    for i in range(D.D):
        X = D.history(np.full(len(cols), i), np.array(cols), w).T.astype(np.float64)
        sd = np.nanstd(X, axis=0)
        if not (np.isfinite(f[i]).all() and (np.abs(f[i]) >= z * sd).any()):
            continue
        Y = D.history(np.full(D.N, i), alln, w).T.astype(np.float64)
        good = np.isfinite(X).all(axis=1)
        X, Y = X[good], np.where(np.isfinite(Y[good]), Y[good], 0)
        B = np.linalg.solve(X.T @ X + 1e-9 * np.eye(len(cols)), X.T @ Y)
        s = np.where(ok[i], f[i] @ B - own[i], np.nan)
        k = np.flatnonzero(np.isfinite(s))
        if k.size >= 100:
            o = k[np.argsort(s[k])]
            out[i, o[-n:]], out[i, o[:n]] = 1, -1
    return sides(D, out, t)


H = at(60)
m = sector(sector_gap)
VARIANTS = [
    Variant("LL8", "main: sector gap over 1.5, 10:30", m, H),
    Variant("LL8", "to 10:00", m, at(30)),
    Variant("LL8", "to 12:00", m, at(150)),
    Variant("LL8", "to the close", m, Spec()),
    Variant("LL8", "entered 09:45", sector(partial(sector_gap, t=15)), H),
    Variant("LL8", "thin auctions", sector(partial(sector_gap, thin=True)), H),
    Variant("LL8", "ranks 1001-2000", sector(partial(sector_gap, lo=1000, top=2000)), H),
    Variant("LL8", "gap of SPY", partial(sector_gap, to="spy"), H),
    Variant("LL100", "main: four macro ETFs, 10:30", macro_gap, H),
    Variant("LL100", "to 10:00", macro_gap, at(30)),
    Variant("LL100", "to the close", macro_gap, Spec()),
    Variant("LL100", "bonds alone", partial(macro_gap, names=("TLT",)), H),
    Variant("LL100", "oil alone", partial(macro_gap, names=("USO",)), H),
    Variant("LL100", "100 a side", partial(macro_gap, n=100), H),
]
