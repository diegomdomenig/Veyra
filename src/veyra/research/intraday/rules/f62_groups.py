"""F62: which group of peers leaves the residual that reverts best."""

import numpy as np

from . import Spec, Variant, demean, hold, partial, ratio, sides


def _group(D, r, how):
    """(D, N) average return of each member's group."""
    ok = D.top(2000)
    if how == "sic":
        return r - demean(np.where(ok, r, np.nan), D.pre["sic2"])
    if how == "sic4":
        return r - demean(np.where(ok, r, np.nan), D.pre["sic"], least=3)
    d, j = np.nonzero(D.top(1000))
    a, o, w = D.linked(d, j, how, 10)
    v = r[d[a], o]
    k = np.isfinite(v)
    n = np.bincount(a[k], minlength=d.size)
    out = np.full(r.shape, np.nan)
    m = np.bincount(a[k], w[k] * v[k], minlength=d.size)
    out[d, j] = np.where(n >= 3, ratio(m, np.bincount(a[k], w[k], minlength=d.size)), np.nan)
    return out


def fade(D, how="sic", z=2.5, news=False):
    """At 11:00 and 14:00: the return since the open less the group's, beyond ``z`` normal residual
    volatilities, faded
    in names without news."""
    import polars as pl

    out = []
    for t in (90, 270):
        r = D.ret(0, t)
        v = D.vol(0, t, resid=True)
        s = ratio(D.resid(r) if how == "etf" else r - _group(D, r, how), v)
        with np.errstate(invalid="ignore"):
            ok = D.top(1000) & (np.abs(s) >= z)
        d, j = np.nonzero(ok)
        ok[d, j] = (D.news_count(d, j, None, t) > 0) == news
        out.append(sides(D, np.where(ok, -np.sign(s), 0), t, z=s))
    return pl.concat(out)


NAMES = {"sic": "SIC2", "sic4": "SIC4", "etf": "sector ETF", "tnic3": "text peers", "corr": "most correlated",
         "own13f": "common owners", "news_bz": "co-mentioned"}  # fmt: skip
VARIANTS = [
    *[Variant("LL43", f"{n}: no news, faded to the close", partial(fade, how=k), Spec())
      for k, n in NAMES.items()],
    *[Variant("LL43", f"{n}: no news, 60 minutes", partial(fade, how=k), hold(60))
      for k, n in NAMES.items()],
    Variant("LL43", "most correlated, next close", partial(fade, how="corr"), Spec(exit="close", days=1)),
    Variant("LL43", "most correlated, news (faded too)", partial(fade, how="corr", news=True), Spec(), "control"),
]  # fmt: skip
