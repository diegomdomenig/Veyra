"""Operators on (T, N) panels: rows are sessions, columns are securities, NaN = no value.

Two kinds:
- cross-sectional (``cs_*``): act on each row separately, over the names where ``mask`` is
  true (default: every finite value). They never look at other rows.
- time-series (``ts_*``, ``delay``, ``delta``, ``ewm``): act on each column, and row t uses
  rows t-w+1..t only. None of them looks forward.

A window statistic is NaN unless at least ``min_periods`` (default: half the window, at least
2) of its inputs are finite. This is the vocabulary alphas are written in (see ``alphas``).
"""

from __future__ import annotations

import warnings

import numpy as np
from numpy.lib.stride_tricks import sliding_window_view

# --------------------------------------------------------------------------- cross-sectional


def _valid(x: np.ndarray, mask: np.ndarray | None) -> np.ndarray:
    ok = np.isfinite(x)
    return ok if mask is None else ok & mask


def cs_rank(x: np.ndarray, mask: np.ndarray | None = None) -> np.ndarray:
    """Rank within each row, scaled to [-0.5, 0.5]; ties share the average rank."""
    return RankIndex(np.where(_valid(x, mask), x, np.nan)).rank()


class RankIndex:
    """Each row of ``x`` sorted once, so that ``rank(mask)`` gives exactly
    ``cs_rank(x, mask)`` for any mask in linear time (no new sort). Ranking the same signal
    over many slightly different sets of names (one per forward horizon, liquidity bucket,
    ...) then costs one sort instead of one per set. Positions are stored in the smallest
    integer type that holds them (16 bits for the panel), so a kept index is small."""

    def __init__(self, x: np.ndarray):
        self.ok = np.isfinite(x)
        T, N = x.shape
        xf = np.where(self.ok, x, np.inf)
        order = np.argsort(xf, axis=1, kind="stable")
        s = np.take_along_axis(xf, order, axis=1)
        pos = np.broadcast_to(np.arange(N, dtype=np.int64), (T, N))
        first = np.ones((T, N), dtype=bool)  # sorted position starts a run of equal values
        first[:, 1:] = s[:, 1:] != s[:, :-1]
        last = np.ones((T, N), dtype=bool)
        last[:, :-1] = first[:, 1:]
        # for every sorted position: where its run of ties starts, and one past where it ends
        start = np.maximum.accumulate(np.where(first, pos, 0), axis=1)
        end1 = np.minimum.accumulate(np.where(last, pos, N - 1)[:, ::-1], axis=1)[:, ::-1] + 1
        small = np.min_scalar_type(N)
        self._order, self._start, self._end1 = (a.astype(small) for a in (order, start, end1))

    def _idx(self) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        return tuple(a.astype(np.intp) for a in (self._order, self._start, self._end1))

    def rank(self, mask: np.ndarray | None = None) -> np.ndarray:
        sub = self.ok if mask is None else self.ok & mask
        T, N = sub.shape
        order, start, end1 = self._idx()
        # c[i] = number of names in the set among the first i sorted positions
        c = np.zeros((T, N + 1), dtype=np.int64)
        np.cumsum(np.take_along_axis(sub, order, axis=1), axis=1, out=c[:, 1:])
        before = np.take_along_axis(c, start, axis=1)  # in the set, below the tie run
        upto = np.take_along_axis(c, end1, axis=1)  # in the set, up to its end
        ranks = np.empty((T, N), dtype=np.float64)
        np.put_along_axis(ranks, order, (before + upto - 1) / 2.0, axis=1)
        n = sub.sum(axis=1, keepdims=True).astype(np.float64)
        with np.errstate(invalid="ignore", divide="ignore"):
            out = ranks / (n - 1) - 0.5
        out[~sub | np.broadcast_to(n < 2, sub.shape)] = np.nan
        return out

    def centred(self, mask: np.ndarray | None = None) -> tuple[np.ndarray, np.ndarray]:
        """``2 * rank - (n - 1)`` over the names in ``mask`` (0 elsewhere), an exact integer
        proportional to the centred rank, and n per row. Enough for rank correlations, and
        cheaper than ``rank``: no division and no NaN."""
        sub = self.ok if mask is None else self.ok & mask
        T, N = sub.shape
        order, start, end1 = self._idx()
        c = np.zeros((T, N + 1), dtype=np.int32)
        np.cumsum(np.take_along_axis(sub, order, axis=1), axis=1, out=c[:, 1:])
        n = c[:, -1:]
        v = np.take_along_axis(c, start, axis=1) + np.take_along_axis(c, end1, axis=1)
        out = np.empty((T, N), dtype=np.int32)
        np.put_along_axis(out, order, v - n, axis=1)
        out[~sub] = 0
        return out, n[:, 0]


def cs_demean(
    x: np.ndarray, mask: np.ndarray | None = None, groups: np.ndarray | None = None
) -> np.ndarray:
    """Subtract the row mean (or, with ``groups``, the mean of each group in the row). Names
    in a group of one get 0."""
    ok = _valid(x, mask)
    out = np.where(ok, x, np.nan)
    if groups is None:
        n = ok.sum(axis=1, keepdims=True)
        mu = np.divide(np.where(ok, x, 0).sum(axis=1, keepdims=True), n, where=n > 0,
                       out=np.zeros((x.shape[0], 1)))  # fmt: skip
        return out - mu
    for t in range(x.shape[0]):
        o = ok[t]
        if not o.any():
            continue
        g = groups[t, o].astype(np.int64)
        g = g - g.min()
        s = np.bincount(g, weights=x[t, o])
        c = np.bincount(g)
        out[t, o] = x[t, o] - s[g] / c[g]
    return out


def cs_zscore(
    x: np.ndarray, mask: np.ndarray | None = None, clip: float | None = 4.0
) -> np.ndarray:
    ok = _valid(x, mask)
    v = np.where(ok, x, np.nan)
    with np.errstate(invalid="ignore", divide="ignore"):
        mu = np.nanmean(v, axis=1, keepdims=True)
        sd = np.nanstd(v, axis=1, keepdims=True)
        z = (v - mu) / np.where(sd > 0, sd, np.nan)
    return np.clip(z, -clip, clip) if clip else z


def cs_winsorize(
    x: np.ndarray, q: float = 0.01, mask: np.ndarray | None = None, nonzero: bool = False
) -> np.ndarray:
    """Clip each row at its ``q`` / ``1 - q`` quantiles. With ``nonzero`` the quantiles are
    taken over the non-zero values only and zeros are left as they are: a sparse score
    (events on a few names, 0 elsewhere) would otherwise have both quantiles at 0 and every
    event clipped away."""
    ok = _valid(x, mask)
    v = np.where(ok, x, np.nan)
    if not nonzero:
        with np.errstate(invalid="ignore"):
            lo = np.nanquantile(v, q, axis=1, keepdims=True)
            hi = np.nanquantile(v, 1 - q, axis=1, keepdims=True)
        return np.clip(v, lo, hi)
    nz = np.where(v != 0, v, np.nan)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)  # rows without a non-zero value
        lo = np.nanquantile(nz, q, axis=1, keepdims=True)
        hi = np.nanquantile(nz, 1 - q, axis=1, keepdims=True)
    return np.where(np.isfinite(nz), np.clip(v, lo, hi), v)


def cs_neutralize(
    x: np.ndarray, exposures: list[np.ndarray], mask: np.ndarray | None = None
) -> np.ndarray:
    """Residual of a per-row least-squares regression of x on an intercept and the given
    exposures (each (T, N)). Names with a missing exposure are dropped from the row."""
    ok = _valid(x, mask)
    for e in exposures:
        ok &= np.isfinite(e)
    out = np.full(x.shape, np.nan)
    k = len(exposures) + 1
    for t in range(x.shape[0]):
        o = ok[t]
        if o.sum() <= k + 2:
            continue
        A = np.column_stack([np.ones(o.sum())] + [e[t, o] for e in exposures])
        b, *_ = np.linalg.lstsq(A, x[t, o], rcond=None)
        out[t, o] = x[t, o] - A @ b
    return out


def cs_scale(x: np.ndarray, gross: float = 1.0) -> np.ndarray:
    """Scale each row so the absolute values sum to ``gross`` (NaN -> 0)."""
    v = np.nan_to_num(x)
    s = np.abs(v).sum(axis=1, keepdims=True)
    return np.divide(v * gross, s, out=np.zeros_like(v), where=s > 0)


# --------------------------------------------------------------------------- time series


def delay(x: np.ndarray, k: int = 1) -> np.ndarray:
    out = np.full(x.shape, np.nan, dtype=np.float64)
    if k < x.shape[0]:
        out[k:] = x[: x.shape[0] - k]
    return out


def delta(x: np.ndarray, k: int = 1) -> np.ndarray:
    return x - delay(x, k)


def _mp(w: int, min_periods: int | None) -> int:
    return min(w, max(2, w // 2)) if min_periods is None else min_periods


def _rolling_sum(v: np.ndarray, w: int) -> np.ndarray:
    c = np.cumsum(v, axis=0, dtype=np.float64)
    out = c.copy()
    out[w:] = c[w:] - c[:-w]
    return out


def ts_sum(x: np.ndarray, w: int, min_periods: int | None = None) -> np.ndarray:
    """Sum of the finite values among the last w rows (missing values count as 0)."""
    ok = np.isfinite(x)
    s = _rolling_sum(np.where(ok, x, 0.0), w)
    n = _rolling_sum(ok.astype(np.float64), w)
    s[n < _mp(w, min_periods)] = np.nan
    return s


def ts_mean(x: np.ndarray, w: int, min_periods: int | None = None) -> np.ndarray:
    ok = np.isfinite(x)
    s = _rolling_sum(np.where(ok, x, 0.0), w)
    n = _rolling_sum(ok.astype(np.float64), w)
    with np.errstate(invalid="ignore", divide="ignore"):
        m = s / n
    m[n < _mp(w, min_periods)] = np.nan
    return m


def ts_std(x: np.ndarray, w: int, min_periods: int | None = None) -> np.ndarray:
    ok = np.isfinite(x)
    xv = np.where(ok, x, 0.0)
    n = _rolling_sum(ok.astype(np.float64), w)
    s1 = _rolling_sum(xv, w)
    s2 = _rolling_sum(xv * xv, w)
    with np.errstate(invalid="ignore", divide="ignore"):
        var = (s2 - s1 * s1 / n) / (n - 1)
    var[n < _mp(w, min_periods)] = np.nan
    return np.sqrt(np.clip(var, 0, None))


def ts_corr(x: np.ndarray, y: np.ndarray, w: int, min_periods: int | None = None) -> np.ndarray:
    ok = np.isfinite(x) & np.isfinite(y)
    xv, yv = np.where(ok, x, 0.0), np.where(ok, y, 0.0)
    n = _rolling_sum(ok.astype(np.float64), w)
    sx, sy = _rolling_sum(xv, w), _rolling_sum(yv, w)
    sxx, syy, sxy = _rolling_sum(xv * xv, w), _rolling_sum(yv * yv, w), _rolling_sum(xv * yv, w)
    with np.errstate(invalid="ignore", divide="ignore"):
        cov = sxy - sx * sy / n
        vx = sxx - sx * sx / n
        vy = syy - sy * sy / n
        r = cov / np.sqrt(vx * vy)
    r[(n < _mp(w, min_periods)) | ~np.isfinite(r)] = np.nan
    return np.clip(r, -1, 1)


def ts_beta(y: np.ndarray, x: np.ndarray, w: int, min_periods: int | None = None) -> np.ndarray:
    """Rolling OLS slope of each column of y on x; x is (T,) or (T, N)."""
    if x.ndim == 1:
        x = np.broadcast_to(x[:, None], y.shape)
    ok = np.isfinite(x) & np.isfinite(y)
    xv, yv = np.where(ok, x, 0.0), np.where(ok, y, 0.0)
    n = _rolling_sum(ok.astype(np.float64), w)
    sx, sy = _rolling_sum(xv, w), _rolling_sum(yv, w)
    sxx, sxy = _rolling_sum(xv * xv, w), _rolling_sum(xv * yv, w)
    with np.errstate(invalid="ignore", divide="ignore"):
        b = (sxy - sx * sy / n) / (sxx - sx * sx / n)
    b[(n < _mp(w, min_periods)) | ~np.isfinite(b)] = np.nan
    return b


def _windowed(x: np.ndarray, w: int, fn, min_periods: int | None, block: int = 128) -> np.ndarray:
    """Apply ``fn(window_view)`` -> (T-w+1, n) in column blocks to bound memory."""
    T, N = x.shape
    out = np.full((T, N), np.nan)
    need = _mp(w, min_periods)
    if w > T:
        return out
    for j in range(0, N, block):
        xb = x[:, j : j + block].astype(np.float64)
        v = sliding_window_view(xb, w, axis=0)  # (T-w+1, nb, w)
        with np.errstate(invalid="ignore"):
            r = fn(v)
        cnt = np.isfinite(v).sum(axis=2)
        r[cnt < need] = np.nan
        out[w - 1 :, j : j + block] = r
    return out


def ts_max(x: np.ndarray, w: int, min_periods: int | None = None) -> np.ndarray:
    import warnings

    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        return _windowed(x, w, lambda v: np.nanmax(v, axis=2), min_periods)


def ts_min(x: np.ndarray, w: int, min_periods: int | None = None) -> np.ndarray:
    import warnings

    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        return _windowed(x, w, lambda v: np.nanmin(v, axis=2), min_periods)


def ts_rank(x: np.ndarray, w: int, min_periods: int | None = None) -> np.ndarray:
    """Percentile of the current value among the last w values of its column, in [0, 1]."""

    def f(v):
        cur = v[:, :, -1:]
        fin = np.isfinite(v)
        less = ((v < cur) & fin).sum(axis=2)
        eq = ((v == cur) & fin).sum(axis=2)
        n = fin.sum(axis=2)
        r = (less + 0.5 * (eq - 1)) / np.maximum(n - 1, 1)
        r[~np.isfinite(cur[:, :, 0])] = np.nan
        return r

    return _windowed(x, w, f, min_periods)


def ts_topk_mean(x: np.ndarray, w: int, k: int, largest: bool = True) -> np.ndarray:
    """Mean of the k largest (or smallest) finite values among the last w rows."""

    def f(v):
        s = np.where(np.isfinite(v), v, -np.inf if largest else np.inf)
        part = (
            -np.partition(-s, k - 1, axis=2)[:, :, :k]
            if largest
            else np.partition(s, k - 1, axis=2)[:, :, :k]
        )
        part = np.where(np.isfinite(part), part, np.nan)
        return np.nanmean(part, axis=2)

    import warnings

    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        return _windowed(x, w, f, max(k, w // 2))


def ewm(x: np.ndarray, halflife: float, min_periods: int = 1,
        max_gap: int | None = None) -> np.ndarray:  # fmt: skip
    """Exponentially weighted mean down each column; missing values are skipped (they do not
    decay the weights), so by default the last mean is carried through gaps of any length.

    ``max_gap``: after more than ``max_gap`` rows without data a column's output is NaN, and
    its history is dropped (the next value starts a new mean). Use it for signals that can
    lose their input, e.g. a peer mean of a name whose peers drop out (``max_gap=0``: output
    only on rows with data)."""
    if halflife <= 0:
        return x.astype(np.float64).copy()  # no smoothing, nothing carried
    a = 1.0 - 0.5 ** (1.0 / halflife)
    T, N = x.shape
    out = np.full((T, N), np.nan)
    num = np.zeros(N)
    den = np.zeros(N)
    cnt = np.zeros(N)
    last = np.full(N, -(10**9))
    for t in range(T):
        ok = np.isfinite(x[t])
        if max_gap is not None:
            fresh = ok & (t - last - 1 > max_gap)
            num[fresh] = den[fresh] = cnt[fresh] = 0.0
            last[ok] = t
        num[ok] = (1 - a) * num[ok] + a * x[t, ok]
        den[ok] = (1 - a) * den[ok] + a
        cnt[ok] += 1
        with np.errstate(invalid="ignore", divide="ignore"):
            out[t] = np.where(cnt >= min_periods, num / den, np.nan)
        if max_gap is not None:
            out[t, t - last > max_gap] = np.nan
    return out


def decay_linear(x: np.ndarray, w: int) -> np.ndarray:
    """Linearly weighted mean of the last w rows (weight w on today, 1 on the oldest)."""
    wts = np.arange(1, w + 1, dtype=np.float64)

    def f(v):
        fin = np.isfinite(v)
        num = np.where(fin, v, 0.0) @ wts
        den = fin @ wts
        return num / np.where(den > 0, den, np.nan)

    return _windowed(x, w, f, None)


def ffill(x: np.ndarray, limit: int | None = None) -> np.ndarray:
    """Carry the last finite value of each column forward (at most ``limit`` rows)."""
    T, N = x.shape
    idx = np.where(np.isfinite(x), np.arange(T)[:, None], -1)
    np.maximum.accumulate(idx, axis=0, out=idx)
    out = np.where(idx >= 0, x[np.clip(idx, 0, None), np.arange(N)[None, :]], np.nan)
    if limit is not None:
        out[(np.arange(T)[:, None] - idx) > limit] = np.nan
    return out
