"""EV2 group, filing-behaviour ideas (docs/daily_ideas/fundamental_alt.md, section FB): FB6.

Every grid is fixed here before evaluation: one parameter x (rank, z); the base alpha
``dx_<idea>`` is the base value with rank. Per-filing measures: ``_ev2_filing``. A filing's
values enter at its ``known`` session (15:30 ET acceptance rule).
"""

from __future__ import annotations

import numpy as np
import polars as pl

from veyra.research.alphas.dx import _ev2_common as C
from veyra.research.alphas.dx import _ev2_filing as F
from veyra.research.alphas.dx import _ev_common as E

MAX_AGE = 252  # sessions a firm's latest measure stays live without a newer filing


def ffill_limit(v: np.ndarray, limit: int) -> np.ndarray:
    """Carry each finite value forward for at most ``limit`` sessions (NaN afterwards); a
    newer value replaces it."""
    T, N = v.shape
    out = np.full((T, N), np.nan)
    last = np.full(N, np.nan)
    age = np.full(N, 10**9)
    for t in range(T):
        new = np.isfinite(v[t])
        last[new] = v[t, new]
        age[new] = 0
        live = age < limit
        out[t, live] = last[live]
        age += 1
    return out


def pct_rank(x: np.ndarray) -> np.ndarray:
    """Cross-sectional percentile rank (0..1) per row over finite values; NaN elsewhere."""
    out = np.full(x.shape, np.nan)
    for t in range(x.shape[0]):
        ok = np.isfinite(x[t])
        n = int(ok.sum())
        if n >= 2:
            r = np.argsort(np.argsort(x[t, ok], kind="stable"), kind="stable")
            out[t, ok] = r / (n - 1)
    return out


# ---------------------------------------------------------------------------- FB6


def _fb6_raw(p, k: int) -> np.ndarray:
    """Per security, the mean over its last ``k`` filings of log(distinct tags) and of the
    Benford excess, placed at each filing's known session and kept up to MAX_AGE sessions;
    score = minus the mean of the two cross-sectional percentile ranks, centred."""
    m = F.measures().filter(pl.col("benford").is_not_null())
    m = E.with_security(m, "cik").sort("security_id", "known", "accn")
    m = m.unique(["security_id", "accn"], keep="first", maintain_order=True)
    m = m.with_columns(
        pl.col("n_tags").log().rolling_mean(k, min_samples=1).over("security_id").alias("lt"),
        pl.col("benford").rolling_mean(k, min_samples=1).over("security_id").alias("bf"),
    )
    r = E.rows(p, m["known"].to_numpy())
    c = E.cols(p, m["security_id"].to_list())
    lt = ffill_limit(E.scatter_nan(p, r, c, m["lt"].to_numpy()), MAX_AGE)
    bf = ffill_limit(E.scatter_nan(p, r, c, m["bf"].to_numpy()), MAX_AGE)
    live = np.isfinite(p.ret)
    lt = np.where(live, lt, np.nan)
    bf = np.where(live, bf, np.nan)
    return 0.5 - 0.5 * (pct_rank(lt) + pct_rank(bf))


def _fb6(p, c, k):
    return E.bars(p, C.cached(p, f"fb6_opacity_k{int(k)}_v1_{F.LAST_YEAR}", lambda: _fb6_raw(p, int(k))))


C.register(
    "FB6", "reporting_opacity",
    "Minus the average cross-sectional rank of reporting complexity (log distinct standard "
    "XBRL tags in the filing) and of the first-digit (Benford) deviation of its USD values "
    "(over its expected size), each averaged over the firm's last k 10-K/10-Q filings and "
    "known from acceptance (custom-tag share not available on disk)",
    "k", (2, 4, 8), 4, _fb6, horizon="6m",
)  # fmt: skip
