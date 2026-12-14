"""Time-of-day normalisation for 5-minute bars (idea J0): without it most intraday signals mostly
measure the time of day (volatility and volume are several times higher after the open and
before the close than at midday).

- :func:`ret5` - 5-minute log returns from bucket closes; bucket 0 is measured from the
  official open (so the opening jump is not in it) and the previous close -> open move is
  ``panel.r_on``;
- :func:`slot_profile` - per stock and bucket, a statistic of the previous ``window``
  sessions only (never session d itself): the RMS return (``"rms"``) or the mean volume
  (``"mean"``);
- :func:`ztod` - returns over their slot RMS (a time-of-day z-score);
- :func:`volume_surprise` - bucket volume over its slot mean.

``prev`` (the previous year's bars) supplies the look-back for the first sessions of a year;
without it those sessions are NaN until ``window`` sessions have passed.
"""

from __future__ import annotations

import warnings

import numpy as np

from veyra.research import panel as P
from veyra.research.intraday import bars as B


def ret5(b: B.Bars, p: P.Panel | None = None) -> np.ndarray:
    """(D, 78, N) log return of each bucket (close of k-1 -> close of k; bucket 0 from the
    official open when the daily panel is given, else NaN)."""
    c = np.log(np.asarray(b.close, dtype=np.float64))
    r = np.full(c.shape, np.nan)
    r[:, 1:, :] = c[:, 1:, :] - c[:, :-1, :]
    if p is not None:
        with np.errstate(invalid="ignore", divide="ignore"):
            o = np.log(b.daily(p, p.open))
        r[:, 0, :] = c[:, 0, :] - o
    r[b.early, B.NB_EARLY :, :] = np.nan
    return r


def _past_mean(x: np.ndarray, window: int, min_obs: int) -> np.ndarray:
    """Mean over the previous ``window`` sessions along axis 0 (NaN skipped; NaN with fewer
    than ``min_obs`` observations)."""
    ok = np.isfinite(x)
    s = np.cumsum(np.where(ok, x, 0.0), axis=0)
    n = np.cumsum(ok, axis=0, dtype=np.int32)
    s = np.concatenate([np.zeros_like(s[:1]), s])
    n = np.concatenate([np.zeros_like(n[:1]), n])
    hi = np.arange(x.shape[0])
    lo = np.maximum(hi - window, 0)
    ss, nn = s[hi] - s[lo], n[hi] - n[lo]
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(nn >= min_obs, ss / nn, np.nan)


def _stack_prev(cur: np.ndarray, b: B.Bars, prev: B.Bars | None, prev_arr, k: int):
    if prev is None:
        return cur, 0
    pos = {s: i for i, s in enumerate(prev.ids)}
    take = np.array([pos.get(s, -1) for s in b.ids])
    pa = prev_arr[-k:]
    lead = np.full((pa.shape[0],) + cur.shape[1:], np.nan)
    ok = take >= 0
    lead[..., ok] = pa[..., take[ok]]
    return np.concatenate([lead, cur]), pa.shape[0]


def slot_profile(x: np.ndarray, b: B.Bars, how: str = "rms", window: int = 60,
                 prev: B.Bars | None = None, prev_x: np.ndarray | None = None,
                 min_obs: int | None = None) -> np.ndarray:  # fmt: skip
    """(D, 78, N) per stock and bucket: RMS (``how="rms"``) or mean (``"mean"``) of x over
    the previous ``window`` sessions. ``prev_x`` is the same statistic's input for ``prev``."""
    v = x * x if how == "rms" else x
    pv = None if prev_x is None else (prev_x * prev_x if how == "rms" else prev_x)
    full, lead = _stack_prev(v, b, prev if pv is not None else None, pv, window)
    m = _past_mean(full, window, min_obs or window // 2)[lead:]
    return np.sqrt(m) if how == "rms" else m


def ztod(r: np.ndarray, prof: np.ndarray) -> np.ndarray:
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        return np.where(prof > 0, r / prof, np.nan)


def volume_surprise(b: B.Bars, window: int = 20, prev: B.Bars | None = None) -> np.ndarray:
    v = np.asarray(b.volume, dtype=np.float64)
    pv = None if prev is None else np.asarray(prev.volume, dtype=np.float64)
    prof = slot_profile(v, b, "mean", window, prev, pv)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        return np.where(prof > 0, v / prof, np.nan)
