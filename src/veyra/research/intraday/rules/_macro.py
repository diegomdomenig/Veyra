"""Scheduled releases, FOMC days and slow regimes, as known before the session."""

from functools import lru_cache

import numpy as np
import polars as pl

from veyra import config
from veyra.research.intraday.r3_data import _vix

MACRO = config.DATA_DIR / "clean" / "macro"
CPI, JOBS, PPI, RETAIL, GDP, CLAIMS = 10, 50, 46, 9, 53, 180
HEADLINE = (CPI, JOBS, PPI, RETAIL, GDP)  # 08:30
TEN = (91, 192, 229, 97)  # 10:00: consumer sentiment, job openings, construction, new homes


@lru_cache(maxsize=1)
def _releases() -> pl.DataFrame:
    return pl.read_parquet(MACRO / "releases.parquet", columns=["release_id", "date"])


def release_day(D, ids=HEADLINE) -> np.ndarray:
    """(D,) sessions with one of these releases (their dates are published ahead)."""
    x = _releases().filter(pl.col("release_id").is_in(list(ids)))["date"].unique()
    return np.isin(D.dates, x.to_numpy().astype(D.dates.dtype))


def fomc(D, what="statement") -> np.ndarray:
    """(D,) minute after 09:30 of the scheduled FOMC statement or minutes, -1 on other days."""
    f = pl.read_parquet(MACRO / "fomc.parquet")
    out = np.full(D.D, -1)
    if what == "minutes":
        f = f.filter(pl.col("minutes_released").is_not_null())
        out[np.isin(D.dates, f["minutes_released"].to_numpy().astype(D.dates.dtype))] = 270
        return out
    f = f.filter((pl.col("type") == "meeting") & pl.col("statement_et").is_not_null())
    for d, t in zip(f["statement_date"], f["statement_et"], strict=True):
        h, m = map(int, t.split(":"))
        out[D.dates == np.datetime64(d)] = h * 60 + m - 570
    return out


def vix_rank(D, w=252) -> np.ndarray:
    """(D,) share of the last ``w`` closes of the VIX below the last one, the day before."""
    v = _vix()
    x = v["close"].to_numpy()
    i = np.searchsorted(v["date"].to_numpy().astype("datetime64[D]"), D.dates) - 1
    return np.array([(x[max(k - w + 1, 0) : k + 1] < x[k]).mean() for k in i])


def last_ext(D, k0: int, k1: int) -> np.ndarray:
    """(D, N) last price in the extended-hours buckets [k0, k1) (0: 04:00, 66: 16:00)."""
    x = D.m.ext_close[:, :, k0:k1]
    out = np.full(x.shape[:2], np.nan)
    for k in range(x.shape[2]):
        a = np.asarray(x[:, :, k])
        out = np.where(np.isfinite(a), a, out)
    return out


def only(D, names) -> np.ndarray:
    """(N,) the columns of these ETFs."""
    u = np.zeros(D.N, bool)
    u[D.etfs(*names)] = True
    return u


def day_vwap(D, t: int) -> np.ndarray:
    """(D, N) volume-weighted price of the session up to minute ``t``."""
    k = slice(0, t // 5)
    v, p = np.asarray(D.b.volume[:, k], np.float64), np.asarray(D.b.vwap[:, k], np.float64)
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.nansum(v * p, axis=1) / np.nansum(np.where(np.isfinite(p), v, 0), axis=1)
