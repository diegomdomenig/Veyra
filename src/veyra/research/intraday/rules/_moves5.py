"""Round 5, F305-F306: who trades a stock, and the days on which that can't be read.

``household(D)``: rank among members of retail's share of the signed volume over the previous 20 sessions.
``temper(D)``: how retail's side has followed the stock's own daily moves over the previous 250. Both leave out
locked sessions (Rule 201: shorts post offers, the trade signs turn over) and, with ``clean``, names whose retail
marks can't be trusted (``Data.retail_ok``). ``clean=False`` is what the pairs ran.

``short_gap`` is read from outside ``Data`` (the daily short volume files, by ``known``: the evening after)."""

from functools import lru_cache

import numpy as np
import polars as pl

from veyra.research.intraday import r3_data as RD
from veyra.research.intraday import r3_ref as R

from . import _levels as L
from . import ratio


def kept(fn):
    """Keep a (D, N) result on ``D`` by its arguments."""

    def get(D, *a, **kw):
        key = f"_m5_{fn.__name__}_{a}_{sorted(kw.items())}"
        if key not in D.__dict__:
            D.__dict__[key] = fn(D, *a, **kw)
        return D.__dict__[key]

    return get


@kept
def day_flow(D, name, w):
    """(w + D, N) the flow field ``name`` summed over the regular session; only rows before ``w + d`` are
    known before session ``d``."""
    now = np.asarray(D.flow[name]).sum(axis=1, dtype=np.float64)
    k = min(w, 250)  # the shortest year; NaN before that
    old = RD._flow_tail(D.year, name, 0, 78, k)
    return np.concatenate([np.full((w - k, D.N), np.nan), old, now])


@kept
def lows(D, w):
    """(w + D, N) the session's low over the previous close, less 1."""
    return ratio(L.hist(D, "low", w), L.hist(D, "ref", w)) - 1


@kept
def was_locked(D, w):
    """(w + D, N) Rule 201 was on during some part of the session."""
    with np.errstate(invalid="ignore"):
        return (L.hist(D, "ssr_prev", w) > 0) | (lows(D, w) <= R.SSR_DROP - 1)


def window_sum(x, w, skip=0):
    """(D, N) sum of the ``w`` rows that end ``skip`` + 1 before each of the last D (NaN counts as 0)."""
    c = np.concatenate([np.zeros((1, x.shape[1])), np.cumsum(np.nan_to_num(x), axis=0)])
    i = np.arange(w + skip, len(x))
    return c[i - skip] - c[i - skip - w]


@kept
def retail_share(D, w=20, skip=0, clean=True):
    """(D, N) retail's share of all signed volume over ``w`` sessions that end ``skip`` + 1 before this one."""
    n = w + skip
    r = day_flow(D, "rbuy", n) + day_flow(D, "rsell", n)
    t = day_flow(D, "buy", n) + day_flow(D, "sell", n)
    ok = np.isfinite(r) & np.isfinite(t)
    if clean:
        ok &= ~was_locked(D, n)
    a, b, k = (window_sum(np.where(ok, x, 0), w, skip) for x in (r, t, np.ones(r.shape)))
    s = np.where((k >= (w // 2 if clean else 1)) & (b > 0), ratio(a, b), np.nan)
    return np.where(D.top(2000) & (D.retail_ok if clean else True), s, np.nan)


def household(D, **kw):
    """(D, N) 0..1 the rank of :func:`retail_share` among the session's members."""
    return L.pct_rank(retail_share(D, **kw))


def group(x, n):
    """(D, N) which of ``n`` equal groups by rank ``x`` (0..1) falls in; -1 where unknown."""
    with np.errstate(invalid="ignore"):
        return np.where(np.isfinite(x), np.minimum(np.nan_to_num(x) * n, n - 1), -1).astype(int)


def rank_within(x, cell):
    """(D, N) rank 0..1 of ``x`` among the session's names of the same ``cell`` (-1: none)."""
    out = np.full(x.shape, np.nan)
    for c in np.unique(cell[cell >= 0]):
        r = L.pct_rank(np.where(cell == c, x, np.nan))
        out = np.where(np.isfinite(r), r, out)
    return out


def equal_cells(D, sizes=5, vols=3):
    """(D, N) cells of liquidity rank by daily volatility within it."""
    s = group(np.where(D.top(2000), D.pre["rank"] / 2000, np.nan), sizes)
    v = group(rank_within(np.where(s >= 0, D.pre["sigma"], np.nan), s), vols)
    return np.where(v >= 0, s * vols + v, -1)


@kept
def temper(D, w=250, least=100, clean=True):
    """(D, N) slope of retail's net share of a session on that session's return in daily deviations (cut at 4)
    over the previous ``w`` sessions: above 0 the crowd buys rises and sells falls."""
    b, s = day_flow(D, "rbuy", w), day_flow(D, "rsell", w)
    y = ratio(b - s, b + s)
    x = np.clip(ratio(L.hist(D, "ret", w), L.hist(D, "sigma", w)), -4, 4)
    ok = np.isfinite(x) & np.isfinite(y)
    if clean:
        ok &= ~was_locked(D, w)
    n, sx, sy, sxx, sxy = (
        window_sum(np.where(ok, q, 0), w) for q in (np.ones(x.shape), x, y, x * x, x * y)
    )
    v = np.where(n >= least, ratio(n * sxy - sx * sy, n * sxx - sx * sx), np.nan)
    return np.where(D.top(2000) & (D.retail_ok if clean else True), v, np.nan)


@lru_cache(maxsize=2)
def _short_files(year: int) -> pl.DataFrame:
    x = pl.concat([
        pl.scan_parquet(L.FINRA / "short_volume" / f"{y}.parquet")
        .filter(pl.col("security_id").is_not_null() & (pl.col("total_volume") > 0))
        .group_by("security_id", "known")
        .agg((pl.col("short_volume").sum() / pl.col("total_volume").sum()).alias("x")).collect()
        for y in (year - 1, year)
    ]).sort("security_id", "known")  # fmt: skip
    norm = pl.col("x").rolling_mean(20, min_samples=10).shift(3).over("security_id")
    return x.select("security_id", "known", (pl.col("x") - norm).alias("gap"))


@kept
def short_gap(D):
    """(D, N) short share of yesterday's off-exchange volume less its mean over the 20 files that end three
    sessions before that one (two before a fall the day before yesterday)."""
    pos = pl.DataFrame({"security_id": D.ids.astype(str), "j": np.arange(D.N)})
    day = pl.DataFrame({"known": D.dates, "d": np.arange(D.D)}).with_columns(
        pl.col("known").cast(pl.Date)
    )
    x = _short_files(D.year).join(pos, on="security_id").join(day, on="known")
    out = np.full((D.D, D.N), np.nan)
    out[x["d"].to_numpy(), x["j"].to_numpy()] = x["gap"].fill_null(np.nan).to_numpy()
    return out
