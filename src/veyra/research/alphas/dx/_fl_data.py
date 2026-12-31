"""Data panels that the borrow rates and the intraday rules read: short selling (FINRA), the
tick-trade summary, news counts and the members of the S&P 500.

Every panel is (T, N) on the daily panel's rows (sessions) and columns (securities) and is
cached as float32 ``.npy`` under ``<research dir>/dx_fl/<key>/`` (``_cache.key``: the panel's
content, the input tables, the group's code and ``VERSION``, plus the ix group's input files,
``_ix_data.input_stamp``, for the arrays built from trade columns; so a rebuilt table or a
change to a builder starts a fresh folder).

**Point in time.**

- FINRA daily short volume for day d is posted by 18:00 and is ``known`` the next session.
  :func:`finra` lays the values on the row of day d itself (the "as-of" row), so derived
  signals must be delayed one row (:func:`lag_known`) before they are used.
- The tick-trade summary columns (``veyra.intraday.trades``, through ``ix/_ix_data``) are on
  the row of their session; whole-session values are known after the close, ``_1530`` ones by
  15:30. They are only read from columns the ix group already cached.
- News counts use Benzinga's ``known`` (the first session a 15:30 decision can use the
  article).
"""

from __future__ import annotations

import hashlib
import os
import warnings
from collections.abc import Callable
from pathlib import Path

import numpy as np
import polars as pl

from veyra import config
from veyra.research import ops
from veyra.research import panel as P
from veyra.research.alphas.dx import _cache as K
from veyra.research.panel import Panel

ROOT = P.research_dir() / "dx_fl"  # per universe (data/research for the top 1000)
VERSION = 1
FINRA_DIR = config.DATA_DIR / "clean" / "finra" / "short_volume"
NEWS_TICKERS = config.DATA_DIR / "clean" / "benzinga" / "news_tickers.parquet"


def _key(p: Panel) -> str:
    from veyra.research.alphas.ix import _ix_data as X

    # trade-summary columns come from the ix cache, whose inputs are not in
    # ``sources.research_inputs``: their files are part of this key too
    return K.key(p, "fl", f"{VERSION}|{X.input_stamp()}")


def path(p: Panel, name: str) -> Path:
    """File of ``cached(p, name, ...)``."""
    return ROOT / _key(p) / f"{name}.npy"


def _grid_key(p: Panel) -> str:
    """The panel's sessions and securities only (``memo``)."""
    h = hashlib.blake2b(digest_size=8)
    h.update(f"fl-v{VERSION}".encode())
    h.update(np.ascontiguousarray(p.dates).view(np.uint8))
    h.update("|".join(p.ids).encode())
    return h.hexdigest()


def cached(p: Panel, name: str, fn: Callable[[], np.ndarray]) -> np.ndarray:
    """``fn()`` cached as ``ROOT/<key>/<name>.npy`` (float32, returned as float64)."""
    f = path(p, name)
    if f.exists():
        return np.load(f).astype(np.float64)
    a = np.asarray(fn(), dtype=np.float32)
    f.parent.mkdir(parents=True, exist_ok=True)
    tmp = f.with_name(f"{name}.{os.getpid()}.tmp.npy")
    np.save(tmp, a)
    try:
        os.replace(tmp, f)
    except OSError:
        tmp.unlink(missing_ok=True)
    return a.astype(np.float64)


_MEMO: dict[tuple[str, str], object] = {}


def memo(p: Panel, name: str, fn: Callable[[], object]) -> object:
    """``fn()`` kept for the life of the process per (panel key, ``name``): for intermediates
    built from the panel's sessions and securities only (peer graphs, event tables), which the
    close and 15:30 panels of one universe share but another panel must not reuse."""
    k = (_grid_key(p), name)
    if k not in _MEMO:
        _MEMO[k] = fn()
    return _MEMO[k]


def lay(p: Panel, df: pl.DataFrame, cols: list[str], date_col: str,
        agg: str = "last") -> dict[str, np.ndarray]:  # fmt: skip
    """Long (security_id, date_col, cols...) -> {col: (T, N)}; rows whose date is not a panel
    session or whose security is not a panel column are dropped. Duplicates of one
    (security, session) are summed (``agg="sum"``) or the last kept."""
    pos = pl.DataFrame({"security_id": p.ids, "_c": np.arange(p.N, dtype=np.int64)})
    df = df.filter(pl.col("security_id").is_not_null())
    if agg == "sum":
        df = df.group_by("security_id", date_col).agg([pl.col(c).sum() for c in cols])
    else:
        df = df.unique(["security_id", date_col], keep="last", maintain_order=True)
    df = df.join(pos, on="security_id", how="inner")
    d = df[date_col].cast(pl.Date).to_numpy().astype("datetime64[D]")
    dates = p.dates.astype("datetime64[D]")
    r = np.searchsorted(dates, d)
    ok = (r < p.T) & (dates[np.minimum(r, p.T - 1)] == d)
    c = df["_c"].to_numpy()
    out = {}
    for col in cols:
        a = np.full((p.T, p.N), np.nan)
        v = df[col].cast(pl.Float64).to_numpy()
        a[r[ok], c[ok]] = v[ok]
        out[col] = a
    return out


def z_own(x: np.ndarray, w: int = 63) -> np.ndarray:
    """x against its own mean and deviation over the ``w`` rows before (not including) t."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        mu = ops.delay(ops.ts_mean(x, w, w // 2), 1)
        sd = ops.delay(ops.ts_std(x, w, w // 2), 1)
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.where(sd > 0, (x - mu) / sd, np.nan)


def lag_known(x: np.ndarray, k: int = 1) -> np.ndarray:
    """Move an as-of-day panel to the row where it is known (``k`` sessions later)."""
    return ops.delay(x, k)


# --------------------------------------------------------------------------- FINRA


FINRA_COLS = ("short_volume", "short_exempt_volume", "total_volume")


def _finra_frame(p: Panel) -> pl.DataFrame:
    last = p.dates[-1].astype("datetime64[D]").item()
    files = sorted(FINRA_DIR.glob("*.parquet"))
    files = [f for f in files if int(f.stem) <= last.year]
    return (
        pl.scan_parquet(files)
        .filter(pl.col("date") <= last)
        .select("security_id", "date", *FINRA_COLS)
        .collect()
    )


def finra(p: Panel, col: str) -> np.ndarray:
    """FINRA off-exchange ``col`` (short_volume, short_exempt_volume, total_volume) of day d
    on day d's row (known the session after: use :func:`lag_known`)."""
    if col not in FINRA_COLS:
        raise ValueError(col)

    def f():
        return lay(p, _finra_frame(p), [col], "date", agg="sum")[col]

    return cached(p, f"finra_{col}", f)


def svr(p: Panel) -> np.ndarray:
    """Short volume over total volume of the FINRA file (day d's row), NaN below 100 shares
    of total volume."""
    sv, tv = finra(p, "short_volume"), finra(p, "total_volume")
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(tv >= 100, np.clip(sv / tv, 0.0, 1.0), np.nan)


# --------------------------------------------------------------------------- tick summary


def trades(p: Panel, col: str) -> np.ndarray:
    """A tick-trade-summary column, from the ix group's cache (built there if missing)."""
    from veyra.research.alphas.ix import _ix_data as X

    return np.asarray(X.trades(p, col), dtype=np.float64)


# --------------------------------------------------------------------------- news


def news_count(p: Panel, max_tickers: int = 3) -> np.ndarray:
    """Benzinga articles per security and ``known`` session that tag at most ``max_tickers``
    tickers (firm-specific news); 0 where none, NaN before the archive (2009-04)."""

    def f():
        last = p.dates[-1].astype("datetime64[D]").item()
        df = (
            pl.scan_parquet(NEWS_TICKERS)
            .filter(
                pl.col("security_id").is_not_null()
                & (pl.col("known") <= last)
                & (pl.col("n_tickers") <= max_tickers)
            )  # fmt: skip
            .group_by("id", "security_id")
            .agg(pl.col("known").min())
            .group_by("security_id", "known")
            .agg(pl.len().cast(pl.Float64).alias("n"))
            .collect()
        )
        a = lay(p, df, ["n"], "known")["n"]
        a = np.where(np.isfinite(a), a, 0.0)
        first = np.searchsorted(p.dates, np.datetime64("2009-05-01"))
        a[:first] = np.nan
        return a

    return cached(p, f"news_n{max_tickers}", f)


# --------------------------------------------------------------------------- short interest
# FINRA short interest exists from settlement 2017-12-29 only

SI_PATH = config.DATA_DIR / "clean" / "finra" / "short_interest.parquet"
SI_MAX_AGE = 25  # sessions a report is carried (they come twice a month)


def short_interest(p, c) -> np.ndarray:
    """(T, N) latest short interest (shares) known at t, carried at most ``SI_MAX_AGE``
    sessions; several symbols of one security summed."""

    def f():
        last = p.dates[-1].astype("datetime64[D]").item()
        d = (pl.read_parquet(SI_PATH, columns=["security_id", "known", "short_interest"])
             .filter(pl.col("security_id").is_not_null() & (pl.col("known") <= last))
             .with_columns(pl.col("short_interest").cast(pl.Float64)))  # fmt: skip
        a = lay(p, d, ["short_interest"], "known", agg="sum")["short_interest"]
        return ops.ffill(a, limit=SI_MAX_AGE)

    return c.get("fl_si", lambda: cached(p, "short_interest", f))


# --------------------------------------------------------------------------- S&P 500

SP500 = config.DATA_DIR / "clean" / "sec" / "events_sp500.parquet"


def sp500_members_pit(dates: np.ndarray, ids: list[str], mcap: np.ndarray,
                      size: int = 500, among: np.ndarray | None = None) -> np.ndarray:  # fmt: skip
    """(T, N) point-in-time S&P 500 membership estimate: a security's status at t is that of
    its latest change *public* by t (add -> in, delete -> out, from the earlier of the
    ``known`` and ``effective`` sessions); securities with no change public yet are filled
    by market cap at t up to ``size`` members. Unlike ``r2_flows.sp500_members`` (which sets
    the status before a security's first change from that change, i.e. knows which names
    will be added later), nothing after t is used. ``among`` (T, N): only these cells count (the
    universe of the day: a column that joins it later does not exist yet)."""
    e = pl.read_parquet(SP500).filter(pl.col("security_id").is_not_null())
    e = e.with_columns(pl.min_horizontal(pl.col("known").fill_null(pl.col("effective")),
                                         pl.col("effective")).alias("d")).sort("d")  # fmt: skip
    pos = {s: i for i, s in enumerate(ids)}
    T, N = len(dates), len(ids)
    status = np.full((T, N), -1, np.int8)  # -1 no public change yet, 0 out, 1 in
    for r in e.iter_rows(named=True):
        j = pos.get(r["security_id"])
        if j is None or r["d"] is None:
            continue
        k = np.searchsorted(dates, np.datetime64(r["d"], "D"))
        status[k:, j] = 1 if r["action"] == "add" else 0
    if among is not None:
        mcap = np.where(among, mcap, np.nan)
        status[~among] = 0
    mem = status == 1
    for t in range(T):
        need = size - int(mem[t].sum())
        if need <= 0:
            continue
        cand = np.where((status[t] == -1) & np.isfinite(mcap[t]), mcap[t], -np.inf)
        top = np.argsort(-cand)[:need]
        mem[t, top[np.isfinite(cand[top])]] = True
    return mem
