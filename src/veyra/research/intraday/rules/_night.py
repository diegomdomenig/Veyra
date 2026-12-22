"""Prices between two sessions: the evening before (16:00-20:00) and the morning (04:00-09:25) in one row
of five-minute buckets, 0-47 and 48-112."""

import numpy as np

NEVE, NALL = 48, 113


def rows(D, d, j):
    """(n, 113) last prices of the buckets before sessions ``d`` (NaN: no trade; no evening on the
    year's first session)."""
    d, j = np.asarray(d, np.int64), np.asarray(j, np.int64)
    x = D.m.ext_close
    a = np.asarray(x[np.maximum(d - 1, 0), j, 66:114], np.float64)
    a[d == 0] = np.nan
    return np.concatenate([a, np.asarray(x[d, j, :65], np.float64)], axis=1)


def bucket(m):
    """The bucket of minute ``m`` after 09:30 of a session: evening (``m % 1440`` from 390) or morning."""
    m = np.asarray(m, np.int64)
    e = m % 1440
    return np.where((e >= 390) & (e < 640), (e - 390) // 5, NEVE + (m + 330) // 5)


def last(x, lo, hi, base=None):
    """Per row the last price in buckets [lo, hi), else ``base``; and how many buckets traded."""
    i = np.arange(x.shape[1])[None, :]
    lo, hi = (np.broadcast_to(np.asarray(v), (len(x),))[:, None] for v in (lo, hi))
    ok = np.isfinite(x) & (i >= lo) & (i < hi)
    n = np.where(ok, i, -1).max(axis=1, initial=-1)
    out = np.where(n >= 0, x[np.arange(len(x)), np.maximum(n, 0)], np.nan if base is None else base)
    return out, ok.sum(axis=1)


def close_before(D, d, j):
    """The close of the session before, in this session's prices before the open."""
    return D.pre["pc"][d, j] + D.pre["dps"][d, j]


def move(D, d, j, lo, hi, least=1, base=None):
    """Return less beta x SPY from the last price before bucket ``lo`` (the close if nothing traded) to the
    last in [lo, hi), NaN with fewer than ``least`` buckets with trades; and the two prices."""
    x, c = rows(D, d, j), close_before(D, d, j)
    q = np.full(len(x), D.etf["SPY"])
    y, cy = rows(D, d, q), close_before(D, d, q)
    p0, _ = last(x, 0, lo, c)
    p1, n = last(x, lo, hi)
    s0, _ = last(y, 0, lo, cy)
    s1, _ = last(y, lo, hi)
    with np.errstate(invalid="ignore", divide="ignore"):
        m = np.nan_to_num(s1 / s0 - 1)
        r = p1 / p0 - 1 - np.nan_to_num(D.pre["beta"][d, j], nan=1.0) * m
    return np.where(n >= least, r, np.nan), p0, p1
