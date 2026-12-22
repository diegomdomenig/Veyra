"""F217d (round 4, CF16): after a bad day holders sell at different times: mutual funds get their orders
overnight and sell the next day, households the next morning. Ownership by kind of manager (13F, Form ADV;
61 days after the quarter) tells what is still to be sold."""

from functools import lru_cache

import numpy as np
import polars as pl

from veyra.research.intraday import r4_holder_cash as H

from . import Spec, Variant, at, demean, extremes, partial
from . import _calx as X
from .f77_retail_theme import retail_share


@lru_cache(maxsize=1)
def _table() -> pl.DataFrame:
    return pl.read_parquet(H.OUT / "owners.parquet")


def share(D, what="fund") -> np.ndarray:
    """(D, N) part of the reported 13F dollars held by this kind of manager at the last usable quarter."""
    key = f"_own_{what}"
    if key not in D.__dict__:
        out, pos, t = np.full((D.D, D.N), np.nan), X.ids(D), _table()
        first = t["period"].min()  # before it: unknown
        per = np.array([max((p for p in t["period"].unique() if (d - p).days > H.LAG), default=first)
                        for d in D.dates.astype(object)])  # fmt: skip
        per[(D.dates.astype("M8[D]") - np.datetime64(first)).astype(int) <= H.LAG] = None
        for p in {q for q in per if q is not None}:
            x = t.filter(pl.col("period") == p, pl.col("total") > 0, pl.col("security_id").is_in(list(pos)))
            v = np.full(D.N, np.nan)
            v[[pos[s] for s in x["security_id"]]] = (x[what] / x["total"]).to_numpy()
            out[per == p] = v
        D.__dict__[key] = out
    return D.__dict__[key]


def _matched(D, x, on):
    """``x`` less what beta, size, volatility and the return of the session before explain, within sectors."""
    H1 = np.full((D.D, D.N), np.nan)
    H1[1:] = D.after["ret"][:-1]
    out = np.full(x.shape, np.nan)
    f = [demean(np.where(D.top(2000), v, np.nan), D.sector) for v in
         (D.pre["beta"], np.log(np.maximum(D.pre["mcap"], 1)), D.pre["sigma"], H1)]  # fmt: skip
    y = demean(np.where(D.top(2000), x, np.nan), D.sector)
    for d in np.flatnonzero(on):
        A = np.column_stack([np.clip(v[d] / np.nanstd(v[d]), -4, 4) for v in f])
        ok = np.isfinite(A).all(axis=1) & np.isfinite(y[d])
        if ok.sum() > 200:
            b, *_ = np.linalg.lstsq(A[ok], y[d, ok], rcond=None)
            out[d, ok] = y[d, ok] - A[ok] @ b
    return out


def morning(D, what="fund", least=0.015, down=True, days=1, side=-1, t=-5, q=0.2):
    """The session after SPY lost (gained) over ``least`` (``days``: in each of the last so many): the fifth with the
    largest share of ``what`` short, the smallest long, matched on beta, size, volatility and the last return."""
    m = np.full(D.D, np.nan)
    m[1:] = D.after["ret"][:-1, D.etf["SPY"]]
    with np.errstate(invalid="ignore"):
        on = m < -least if down else m > least
    if days == 2:
        on[1:] &= np.nan_to_num(m[:-1]) < -0.005
        on[0] = False
    v = retail_share(D) if what == "retail" else share(D, what)
    return X.place(D, side * extremes(_matched(D, v, on), q), t)


M11, OC, BACK = at(90, entry="moo", hedge=None), Spec(entry="moo", hedge=None), Spec(exit="close", days=1, hedge=None)
VARIANTS = [
    Variant("CF16", "main: after SPY -1.5%, fund-held names short, open to 11:00", morning, M11),
    Variant("CF16", "to the close", morning, OC),
    Variant("CF16", "the way back: 11:00 to the next close", partial(morning, side=1, t=90), BACK),
    Variant("CF16", "after two falling days", partial(morning, days=2), M11),
    Variant("CF16", "retail-held names short, open to 10:30", partial(morning, what="retail"), at(60, entry="moo", hedge=None)),
    Variant("CF16", "hedge-fund names short, open to 11:00", partial(morning, what="hedge"), M11),
    Variant("CF16", "after SPY +1.5%: funds (control)", partial(morning, down=False), M11),
    Variant("CF16", "after SPY +1.5%: retail, to 10:30 (control)", partial(morning, what="retail", down=False), at(60, entry="moo", hedge=None)),
]  # fmt: skip
