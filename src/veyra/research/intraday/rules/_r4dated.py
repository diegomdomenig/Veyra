"""What the round-4 flow families (F206, F216 to F219, F221) share: night betas and dated events."""

import numpy as np
import polars as pl

from veyra.research.intraday import r3_data as RD

from . import _calx as X
from . import partial, sector


def night_beta(D, w=120) -> np.ndarray:
    """(D, N) slope of the name's overnight returns on those of its sector ETF (SPY where none),
    over the previous ``w`` sessions (at least half), cut to 0..3; 1 where unknown."""
    if "_nbeta" in D.__dict__:
        return D.__dict__["_nbeta"]
    old = np.full((w, D.N), np.nan)
    try:
        x = RD._days(D.year - 1).select("security_id", "s", "r_on")
    except FileNotFoundError:
        x = None
    if x is not None and x.height:
        s1 = int(x["s"].max())
        pos = pl.DataFrame({"security_id": D.ids.astype(str), "c": np.arange(D.N)})
        x = x.filter(pl.col("s") > s1 - w).join(pos, on="security_id")
        old[w - 1 - (s1 - x["s"].to_numpy()), x["c"].to_numpy()] = (
            x["r_on"].cast(pl.Float64).fill_null(np.nan).to_numpy()
        )
    r = np.clip(np.concatenate([old, D.at_open["r_on"]]), -0.15, 0.15)
    out, i = np.full((D.D, D.N), np.nan), np.arange(D.D) + w
    s = np.where(D.sector >= 0, D.sector, D.etf["SPY"])

    def roll(q):
        c = np.concatenate([np.zeros((1, D.N)), np.cumsum(q, axis=0)])
        return c[i] - c[i - w]

    for e in np.unique(s):
        x = r[:, [e]]
        ok = np.isfinite(x) & np.isfinite(r)
        with np.errstate(invalid="ignore", divide="ignore"):
            b = roll(np.where(ok, r * x, 0)) / roll(np.where(ok, x * x, 0))
            b = np.where(roll(ok.astype(float)) >= w // 2, b, np.nan)
        out = np.where(s == e, b, out)
    D.__dict__["_nbeta"] = np.clip(np.nan_to_num(out, nan=1.0), 0, 3)
    return D.__dict__["_nbeta"]


def _with_beta(D, fn):
    x = fn(D)
    if not x.height:
        return x.with_columns(pl.lit(1.0).alias("beta"))
    d = np.searchsorted(D.dates, x["session"].to_numpy().astype(D.dates.dtype))
    pos = X.ids(D)
    j = np.array([pos[s] for s in x["security_id"].to_list()])
    return x.with_columns(pl.Series("beta", night_beta(D)[d, j]))


def night(fn):
    """The rule ``fn`` hedged with the sector ETF at the name's overnight beta."""
    return sector(partial(_with_beta, fn=fn))


def mark(D, sec, s, value=None):
    """(D, N) from rows of securities ``sec`` and session numbers ``s`` (``_calx.sessions``): True, or
    the largest ``value`` (NaN elsewhere). Rows outside the year or the grid are left out."""
    pos, a = X.ids(D), int(X.where(D)[0])
    j = np.array([pos.get(q, -1) for q in sec], np.int64)
    d = np.asarray(s, np.int64) - a
    k = (j >= 0) & (d >= 0) & (d < D.D)
    if value is None:
        out = np.zeros((D.D, D.N), bool)
        out[d[k], j[k]] = True
        return out
    out = np.full((D.D, D.N), -np.inf)
    np.maximum.at(out, (d[k], j[k]), np.asarray(value, float)[k])
    return np.where(np.isfinite(out), out, np.nan)


def nth(days, side="left"):
    """Session number of dates: the first session on or after them (``right``: after them)."""
    s = X.sessions()
    return np.searchsorted(s, np.asarray(days).astype(s.dtype), side=side)
