"""Data builders for the ``fn`` daily-idea alphas (group FN; not auto-imported).

Fundamentals come from two tables with one layout (cik, item, end, value, filed, avail):
``veyra.sec.fundamentals`` (``fundamentals.parquet``; earnings items may be dated from the
8-K release) and ``veyra.sec.fundamentals_ext`` (48 more items, usable from filed + 1).
Quarter-level quantities (seasonal differences, ratios of several items) are computed per
(cik, period end) and dated by the LATEST ``avail`` of every input they use, then laid on the
panel with ``fundamentals.asof`` (each session sees the latest period available by then,
through every CIK the security filed under; a period older than 500 days is NaN).

Arrays are cached as float32 ``.npy`` under ``<research dir>/dx_fn/<key>/`` (``_cache.key``:
the panel's content, the input tables, the group's code and ``VERSION``). Every array is point in time row by row:
row t uses only inputs available by session t, so the in-sample rows never see later data.
"""

from __future__ import annotations

import os
from collections.abc import Callable
from datetime import date

import numpy as np
import polars as pl

from veyra import config
from veyra.research import panel as P
from veyra.research.alphas.base import alpha
from veyra.research.alphas.dx import _cache as K
from veyra.research.panel import Panel

ROOT = P.research_dir() / "dx_fn"  # per universe (data/research for the top 1000)
VERSION = 1


def _key(p: Panel) -> str:
    return K.key(p, "fn", VERSION)


def cached(p: Panel, name: str, fn: Callable[[], np.ndarray]) -> np.ndarray:
    """``fn()`` as float64, cached on disk as float32 under the panel's key."""
    path = ROOT / _key(p) / f"{name}.npy"
    if path.exists():
        return np.load(path).astype(np.float64)
    a = np.asarray(fn(), dtype=np.float32)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f"{name}.{os.getpid()}.tmp.npy")
    np.save(tmp, a)
    tmp.replace(path)
    return a.astype(np.float64)


def register(
    grid: dict,
    idea_id: str,
    name: str,
    desc: str,
    horizon: str,
    build,
    neutral: str = "industry+style",
):
    """Registers the base alpha and the six grid cells of ``GRID[name]``; ``build(p, c, v)``
    returns the raw score for parameter value v."""
    g = grid[name]
    for v in g["values"]:
        for tr in ("rank", "z"):
            nm = (
                f"dx_{name}"
                if (v == g["base"] and tr == "rank")
                else f"dx_{name}__{g['param']}{v}_{tr}"
            )
            d = f"{desc} [{g['param']}={v}, {tr}]"
            alpha(nm, "D", idea_id, d, neutral=neutral, horizon=horizon, transform=tr)(
                lambda p, c, v=v: build(p, c, v)
            )


# --------------------------------------------------------------------------- quarterly frames

_CIKS: dict = {}


def _ciks(p: Panel):
    k = (len(p.ids), p.ids[0], p.ids[-1])
    if k not in _CIKS:
        from veyra.sec import ciks as cik_hist

        _CIKS.clear()
        _CIKS[k] = cik_hist.for_ids(p.ids)
    return _CIKS[k]


def long_items(items: list[str]) -> pl.DataFrame:
    """Rows of ``items`` from both fundamentals tables (cik, item, end, value, avail)."""
    from veyra.sec import fundamentals as F
    from veyra.sec import fundamentals_ext as FX

    cols = ["cik", "item", "end", "value", "avail"]
    a = pl.scan_parquet(F.FUND_PATH).filter(pl.col("item").is_in(items)).select(cols)
    b = pl.scan_parquet(FX.FUND_EXT_PATH).filter(pl.col("item").is_in(items)).select(cols)
    return pl.concat([a.collect(), b.collect()])


def wide(items: list[str]) -> pl.DataFrame:
    """One row per (cik, end) with a value column and an ``<item>__av`` availability column
    per item (null where the item is missing for that period)."""
    df = long_items(items)
    out = None
    for it in items:
        part = df.filter(pl.col("item") == it).select(
            "cik", "end", pl.col("value").alias(it), pl.col("avail").alias(f"{it}__av")
        )
        out = part if out is None else out.join(part, on=["cik", "end"], how="full", coalesce=True)
    return out.sort("cik", "end")


def _first_published(r: pl.DataFrame, av: str, tol_days: int) -> pl.DataFrame:
    """Rows of ``r`` (cik, end, payload, ``av``) with ``_m``: each row's own period end, and
    the payload (``end`` included) of its period's first-published row. Per cik, period ends
    within ``tol_days`` of the previous one are one period (52/53-week fiscal years and
    restated ends); its first-published row has the earliest ``av`` (then the earliest end)."""
    r = r.sort("cik", "end")
    gap = pl.col("end").diff().over("cik").dt.total_days()
    r = r.with_columns(
        (gap.is_null() | (gap > tol_days)).cast(pl.Int64).cum_sum().over("cik").alias("_cl")
    )
    rep = r.sort(av, "end", nulls_last=True).group_by("cik", "_cl").first()
    members = r.select("cik", "_cl", pl.col("end").alias("_m"))
    return members.join(rep, on=["cik", "_cl"], how="left").drop("_cl").sort("_m")


def lag_join(df: pl.DataFrame, cols: list[str], quarters: int, tol_days: int = 20) -> pl.DataFrame:
    """Adds ``<col>__l`` and ``<col>__av__l``: the same firm's values for the period ending
    ``quarters`` quarters earlier (period end within ``tol_days`` of end - 91.3 x quarters),
    and ``end_l``, that period's end.

    Each column is matched on its own, over the rows where it is present, so a period end
    that carries only other items does not hide the lagged quarter. Period ends within
    ``tol_days`` of each other count as one period, represented by its first-published row,
    so a later-published near-duplicate end (a 52/53-week year) never wins the match.
    ``end_l`` is the matched period's end over rows with any of ``cols`` present."""
    days = int(round(91.31 * quarters))
    tol = f"{tol_days}d"
    out = df.with_columns((pl.col("end") - pl.duration(days=days)).alias("_t")).sort("_t")

    def attach(out: pl.DataFrame, r: pl.DataFrame) -> pl.DataFrame:
        return out.join_asof(
            r, left_on="_t", right_on="_m", by="cik", strategy="nearest", tolerance=tol,
            check_sortedness=False,
        ).drop("_m")  # fmt: skip

    present = pl.any_horizontal(*[pl.col(c).is_not_null() for c in cols])
    first_av = pl.min_horizontal(*[pl.col(f"{c}__av") for c in cols]).alias("_av")
    r = df.filter(present).select("cik", "end", first_av)
    out = attach(out, _first_published(r, "_av", tol_days).select("cik", "_m", end_l="end"))
    for c in cols:
        r = df.filter(pl.col(c).is_not_null()).select(
            "cik", "end", pl.col(c).alias(f"{c}__l"), pl.col(f"{c}__av").alias(f"{c}__av__l")
        )
        r = _first_published(r, f"{c}__av__l", tol_days).drop("end")
        out = attach(out, r)
    order = [*df.columns, "end_l", *[f"{c}__l" for c in cols], *[f"{c}__av__l" for c in cols]]
    return out.select(order).sort("cik", "end")


def lay(
    p: Panel, df: pl.DataFrame, value: str = "x", avail: str = "avail", ciks=None
) -> tuple[np.ndarray, np.ndarray]:
    """Lay a per-(cik, end) quantity on the panel: (values, since), ``since`` the session
    index from which the shown value was available (-1 where none). Rows with a null
    ``avail`` are dropped; NaN values are kept (they hide an older period)."""
    from veyra.sec import fundamentals as F

    d = (
        df.filter(pl.col(avail).is_not_null()).select(
            "cik",
            pl.lit("x").alias("item"),
            "end",
            pl.col(value).cast(pl.Float64).fill_null(float("nan")).alias("value"),
            pl.col(avail).alias("avail"),
        )  # fmt: skip
    )
    return F.asof(d, "x", p.dates, _ciks(p) if ciks is None else ciks)


def max_avail(*cols: str) -> pl.Expr:
    """Latest availability over the given columns (null if any is null)."""
    e = pl.col(cols[0])
    for c in cols[1:]:
        e = (
            pl.when(pl.col(c).is_null() | e.is_null())
            .then(None)
            .otherwise(pl.max_horizontal(e, pl.col(c)))
        )
    return e


def straddles(end_l: str, end: str, d: date) -> pl.Expr:
    """True where the comparison period [end_l, end] straddles date d."""
    return (pl.col(end_l) < pl.lit(d)) & (pl.col(end) >= pl.lit(d))


# --------------------------------------------------------------------------- panel helpers


def age(since: np.ndarray) -> np.ndarray:
    """Sessions since the shown value became available (NaN where none)."""
    t = np.arange(since.shape[0])[:, None]
    return np.where(since >= 0, t - since, np.nan).astype(np.float64)


def age_of_change(x: np.ndarray) -> np.ndarray:
    """Sessions since x last changed to a new finite value (NaN before any); as
    ``alphas.fundamental._age``."""
    prev = np.vstack([np.full((1, x.shape[1]), np.nan), x[:-1]])
    new = np.isfinite(x) & ~(np.isfinite(prev) & (x == prev))
    idx = np.where(new, np.arange(x.shape[0])[:, None], -1)
    last = np.maximum.accumulate(idx, axis=0)
    a = np.arange(x.shape[0])[:, None] - last
    return np.where((last >= 0) & np.isfinite(x), a, np.nan).astype(np.float64)


def cs_resid(y: np.ndarray, x: np.ndarray, mask: np.ndarray) -> np.ndarray:
    """Per session, y minus its OLS fit on x over names where both are finite (and in
    ``mask``); y unchanged where x is missing."""
    out = y.copy()
    for t in range(y.shape[0]):
        ok = mask[t] & np.isfinite(y[t]) & np.isfinite(x[t])
        if ok.sum() < 30:
            continue
        xv, yv = x[t, ok], y[t, ok]
        xc = xv - xv.mean()
        b = (xc @ (yv - yv.mean())) / max(xc @ xc, 1e-12)
        out[t, ok] = yv - yv.mean() - b * xc
    return out


def masked_center(x: np.ndarray, active: np.ndarray, mask: np.ndarray) -> np.ndarray:
    """For sparse event signals: the cross-sectional rank of x over the universe (centred,
    in [-0.5, 0.5]) where ``active``, 0 elsewhere in the universe. Inactive names sit in
    the middle of the book instead of beside the active ones with the smallest scores."""
    from veyra.research import ops

    r = ops.cs_rank(x, mask & np.isfinite(x))
    return np.where(mask, np.where(active & np.isfinite(r), r, 0.0), np.nan)


def etf_returns(
    tickers: list[str], dates: np.ndarray, years=range(2004, P.DEV_END.year + 1)
) -> dict[str, np.ndarray]:
    """Daily total returns of the given ETFs (clean bars) on the panel's sessions (NaN where
    the ETF has no bar). Matched by ticker; years after the panel end are not read."""
    frames = []
    for y in years:
        d = config.DATA_DIR / "clean" / "bars" / str(y)
        if d.exists():
            frames.append(
                pl.scan_parquet(str(d / "*.parquet"))
                .filter(pl.col("ticker").is_in(tickers))
                .select("date", "ticker", "ret", "security_id")
                .collect()
            )
    b = pl.concat(frames)
    d64 = dates.astype("datetime64[D]")
    out = {}
    for tk in tickers:
        s = b.filter(pl.col("ticker") == tk)
        if s.is_empty():
            continue
        # the ETF line with the most bars (tickers are reused, e.g. EDEN)
        sid = s.group_by("security_id").len().sort("len", descending=True)["security_id"][0]
        s = s.filter(pl.col("security_id") == sid).sort("date")
        dd = s["date"].to_numpy().astype("datetime64[D]")
        r = s["ret"].to_numpy().astype(np.float64)
        v = np.full(len(d64), np.nan)
        i = np.searchsorted(d64, dd)
        ok = (i < len(d64)) & (d64[np.clip(i, 0, len(d64) - 1)] == dd)
        v[i[ok]] = r[ok]
        out[tk] = v
    return out


def event_counts(p: Panel, sids, known, weights=None) -> np.ndarray:
    """(T, N) sum of ``weights`` (default 1) of events per security and session, each placed
    on the first session on or after its ``known`` date (the first session a 15:30 decision
    may use it). Securities not on the panel and dates after it are dropped."""
    col = {s: j for j, s in enumerate(p.ids)}
    sids = list(sids)
    j = np.array([col.get(s, -1) for s in sids], dtype=np.int64)
    k = np.asarray(known).astype("datetime64[D]")
    i = np.searchsorted(p.dates.astype("datetime64[D]"), k, side="left")
    w = np.ones(len(sids)) if weights is None else np.asarray(weights, dtype=np.float64)
    ok = (j >= 0) & (i < len(p.dates))
    out = np.zeros((len(p.dates), len(p.ids)))
    np.add.at(out, (i[ok], j[ok]), w[ok])
    return out


def since_last(events: np.ndarray) -> np.ndarray:
    """Sessions since the last session with events > 0 (0 on that session; NaN before any)."""
    T = events.shape[0]
    idx = np.where(events > 0, np.arange(T)[:, None], -1)
    last = np.maximum.accumulate(idx, axis=0)
    return np.where(last >= 0, np.arange(T)[:, None] - last, np.nan).astype(np.float64)


def cs_resid_multi(
    y: np.ndarray, xs: list[np.ndarray], mask: np.ndarray, min_n: int = 30
) -> np.ndarray:
    """Per session, the residual of y on the regressors ``xs`` (with an intercept) over names
    where y and every x are finite; NaN for names missing a regressor."""
    out = np.full(y.shape, np.nan)
    X = np.stack(xs, axis=-1)
    for t in range(y.shape[0]):
        ok = mask[t] & np.isfinite(y[t]) & np.isfinite(X[t]).all(axis=-1)
        if ok.sum() < min_n:
            continue
        A = np.column_stack([np.ones(ok.sum()), X[t, ok]])
        b, *_ = np.linalg.lstsq(A, y[t, ok], rcond=None)
        out[t, ok] = y[t, ok] - A @ b
    return out
