"""Operators on (T, N) panels: rows are sessions, columns are securities, NaN = no value.

Two kinds:
- cross-sectional (``cs_*``): act on each row separately, over the names where ``mask`` is
  true (default: every finite value). They never look at other rows.
- time-series (``ts_*``, ``delay``, ``delta``, ``ewm``): act on each column, and row t uses
  rows t-w+1..t only. None of them looks forward.

A window statistic is NaN unless at least ``min_periods`` (default: half the window, at least
2) of its inputs are finite. This is the vocabulary alphas are written in (see ``alphas``).

Precision (decision 12, 2026-12-17): a result is float32 when its array inputs are float32
(the panel's fields and the context's shared panels are), else float64 (``out_dtype``). Sums
inside (rolling sums by cumulative-sum differences, means, regressions) are taken in float64
and rounded once at the end, so float32 inputs lose nothing but their own precision. The
time-series window statistics work in column blocks (``COL_BLOCK``): the same numbers as a
whole-array computation, with small temporaries.

Speed: the slow operators hand float32 and float64 arrays to compiled loops (``fast_ops``), which
give the same numbers; the array code here defines them, and runs for other inputs, without
numba, or with ``COMPILED`` False.
"""

from __future__ import annotations

import functools
import warnings

import numpy as np
from numpy.lib.stride_tricks import sliding_window_view

# --------------------------------------------------------------------------- precision

_SINGLE = (np.dtype(np.float32), np.dtype(np.float16))


def out_dtype(*xs: np.ndarray) -> np.dtype:
    """Float type of a result computed from the arrays ``xs``: float32 when every one is
    float32 (or float16), else float64 (as before decision 12 for any other input: float64,
    integers, booleans)."""
    single = all(np.asarray(x).dtype in _SINGLE for x in xs)
    return np.dtype(np.float32) if single and xs else np.dtype(np.float64)


COMPILED = True
FLAT = 1e-12  # a deviation up to this share of the mean is rounding: the values are equal


@functools.cache
def _loops():
    try:
        import veyra.research.fast_ops as fast_ops  # (a plain import: the cache keys follow it)
    except ImportError:  # no numba
        return None
    return fast_ops


def _fast(*xs: np.ndarray):
    """The compiled loops (``fast_ops``) when they can take ``xs``, else None."""
    f = _loops() if COMPILED else None
    return f if f is not None and f.ready(*xs) else None


COL_BLOCK = 256  # columns per block in the time-series window statistics


def _by_columns(fn, shape: tuple[int, int], dtype, *arrays: np.ndarray) -> np.ndarray:
    """``fn(*blocks)`` over blocks of ``COL_BLOCK`` columns of the (T, N) ``arrays`` (each block
    in float64), written into one (T, N) array of ``dtype``. ``fn`` must treat columns
    independently (it does in every caller), so the result is the whole-array one."""
    out = np.empty(shape, dtype=dtype)
    for j in range(0, shape[1], COL_BLOCK):
        sl = slice(j, j + COL_BLOCK)
        out[:, sl] = fn(*(np.asarray(a[:, sl], dtype=np.float64) for a in arrays))
    return out


# --------------------------------------------------------------------------- cross-sectional


def _valid(x: np.ndarray, mask: np.ndarray | None) -> np.ndarray:
    ok = np.isfinite(x)
    return ok if mask is None else ok & mask


def cs_rank(x: np.ndarray, mask: np.ndarray | None = None) -> np.ndarray:
    """Rank within each row, scaled to [-0.5, 0.5]; ties share the average rank."""
    if f := _fast(x):
        return f.cs_rank(x, _valid(x, mask), out_dtype(x))
    return RankIndex(np.where(_valid(x, mask), x, np.nan)).rank()


class RankIndex:
    """Each row of ``x`` sorted once, so that ``rank(mask)`` gives exactly
    ``cs_rank(x, mask)`` for any mask in linear time (no new sort). Ranking the same signal
    over many slightly different sets of names (one per forward horizon, liquidity bucket,
    ...) then costs one sort instead of one per set. Positions are stored in the smallest
    integer type that holds them (16 bits for the panel), so a kept index is small."""

    BLOCK = 128  # rows per block in ``centred`` (cache-sized; the result does not depend on it)
    INIT_BLOCK = 256  # rows per block when sorting and ranking (small temporaries)

    def __init__(self, x: np.ndarray):
        self.ok = np.isfinite(x)
        self.dtype = out_dtype(x)  # of ``rank``
        T, N = x.shape
        small = np.min_scalar_type(N)
        self._order = np.empty((T, N), dtype=small)
        self._start = np.empty((T, N), dtype=small)
        self._end1 = np.empty((T, N), dtype=small)
        pos = np.arange(N, dtype=np.int64)
        for lo in range(0, T, self.INIT_BLOCK):  # each row on its own: blocks change nothing
            b = slice(lo, min(lo + self.INIT_BLOCK, T))
            xf = np.where(self.ok[b], x[b], np.inf)
            order = np.argsort(xf, axis=1, kind="stable")
            s = np.take_along_axis(xf, order, axis=1)
            first = np.ones(s.shape, dtype=bool)  # sorted position starts a run of equal values
            first[:, 1:] = s[:, 1:] != s[:, :-1]
            last = np.ones(s.shape, dtype=bool)
            last[:, :-1] = first[:, 1:]
            # for every sorted position: where its run of ties starts, and one past its end
            self._start[b] = np.maximum.accumulate(np.where(first, pos, 0), axis=1)
            self._end1[b] = (
                np.minimum.accumulate(np.where(last, pos, N - 1)[:, ::-1], axis=1)[:, ::-1] + 1
            )
            self._order[b] = order

    @classmethod
    def from_arrays(cls, ok: np.ndarray, packed: np.ndarray) -> RankIndex:
        """An index from ``ok`` and ``packed()`` (e.g. memory-mapped from a disk cache)."""
        r = cls.__new__(cls)
        r.ok = ok
        r.dtype = np.dtype(np.float64)
        r._order, r._start, r._end1 = packed[0], packed[1], packed[2]
        return r

    def packed(self) -> np.ndarray:
        """(3, T, N) order, run starts and run ends, for ``from_arrays``."""
        return np.stack([self._order, self._start, self._end1])

    def _idx(self) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        return tuple(a.astype(np.intp) for a in (self._order, self._start, self._end1))

    def rank(self, mask: np.ndarray | None = None) -> np.ndarray:
        """Rank within each row over the names in ``mask`` (and finite), scaled to
        [-0.5, 0.5], NaN elsewhere; float32 for a float32 ``x`` (computed in float64), else
        float64. Row blocks, each row on its own: the same numbers as a whole-array pass."""
        T, N = self.ok.shape
        out = np.empty((T, N), dtype=self.dtype)
        for lo in range(0, T, self.INIT_BLOCK):
            b = slice(lo, min(lo + self.INIT_BLOCK, T))
            sub = self.ok[b] if mask is None else self.ok[b] & mask[b]
            r = sub.shape[0]
            order, start, end1 = (a[b].astype(np.intp) for a in
                                  (self._order, self._start, self._end1))  # fmt: skip
            # c[i] = number of names in the set among the first i sorted positions
            c = np.zeros((r, N + 1), dtype=np.int64)
            np.cumsum(np.take_along_axis(sub, order, axis=1), axis=1, out=c[:, 1:])
            before = np.take_along_axis(c, start, axis=1)  # in the set, below the tie run
            upto = np.take_along_axis(c, end1, axis=1)  # in the set, up to its end
            ranks = np.empty((r, N), dtype=np.float64)
            np.put_along_axis(ranks, order, (before + upto - 1) / 2.0, axis=1)
            n = sub.sum(axis=1, keepdims=True).astype(np.float64)
            with np.errstate(invalid="ignore", divide="ignore"):
                o = ranks / (n - 1) - 0.5
            o[~sub | np.broadcast_to(n < 2, sub.shape)] = np.nan
            out[b] = o
        return out

    def centred(
        self, mask: np.ndarray | None = None, rows: slice | None = None
    ) -> tuple[np.ndarray, np.ndarray]:
        """``2 * rank - (n - 1)`` over the names in ``mask`` (0 elsewhere), an exact integer
        proportional to the centred rank, and n per row. Enough for rank correlations, and
        cheaper than ``rank``: no division and no NaN. With ``rows``, only those rows (and
        ``mask`` holds just them). Computed in blocks of rows with flat indices: the same
        integers as a whole-array computation, faster and with small temporaries."""
        rows = slice(0, self.ok.shape[0]) if rows is None else rows
        ok = self.ok[rows]
        sub = ok if mask is None else ok & mask
        T, N = sub.shape
        out = np.empty((T, N), dtype=np.int32)
        n_out = np.empty(T, dtype=np.int32)
        for lo in range(0, T, self.BLOCK):
            hi = min(lo + self.BLOCK, T)
            r, g = hi - lo, slice(rows.start + lo, rows.start + hi)
            sb = sub[lo:hi]
            order = self._order[g] + (np.arange(r, dtype=np.intp) * N)[:, None]
            # c[i] = number of names in the set among the first i sorted positions
            c = np.zeros((r, N + 1), dtype=np.int32)
            np.cumsum(sb.ravel()[order], axis=1, out=c[:, 1:])
            n = c[:, -1:]
            off = (np.arange(r, dtype=np.intp) * (N + 1))[:, None]
            cf = c.ravel()
            v = cf[self._start[g] + off] + cf[self._end1[g] + off]
            v -= n
            o = out[lo:hi]
            o.ravel()[order] = v
            o[~sb] = 0
            n_out[lo:hi] = n[:, 0]
        return out, n_out


class Packed:
    """Each row's columns where ``mask`` is true, packed to the left: (T, W) arrays with W the
    most names of any row. Cross-sectional work that only involves those names (ranks and rank
    correlations over the universe) runs on about W instead of N columns. ``gather`` and
    ``scatter`` move a (T, N) array to this layout and back; the column order within a row is
    kept."""

    def __init__(self, mask: np.ndarray):
        T, N = mask.shape
        self.N = N
        self.n = mask.sum(axis=1)
        W = int(self.n.max()) if T else 0
        self.valid = np.arange(W)[None, :] < self.n[:, None]
        self.cols = np.empty((T, W), dtype=np.min_scalar_type(max(N - 1, 0)))
        for lo in range(0, T, RankIndex.INIT_BLOCK):  # small temporaries; rows independent
            b = slice(lo, min(lo + RankIndex.INIT_BLOCK, T))
            cols = np.argsort(~mask[b], axis=1, kind="stable")[:, :W]  # true columns first
            self.cols[b] = np.where(self.valid[b], cols, 0)

    def rows(self, rows: slice) -> Packed:
        """The layout of a block of rows."""
        r = Packed.__new__(Packed)
        r.N, r.n, r.valid, r.cols = self.N, self.n[rows], self.valid[rows], self.cols[rows]
        return r

    def gather(self, a: np.ndarray, fill=np.nan) -> np.ndarray:
        """(T, W) values of the (T, N) array ``a`` at each row's packed columns, ``fill`` in the
        padding."""
        out = np.take_along_axis(a, self.cols.astype(np.intp), axis=1)
        out[~self.valid] = fill
        return out

    def scatter(self, d: np.ndarray, fill=np.nan) -> np.ndarray:
        """(T, N) array with ``d`` (T, W) at each row's packed columns, ``fill`` elsewhere."""
        out = np.full((d.shape[0], self.N), fill, dtype=d.dtype)
        r, c = np.nonzero(self.valid)
        out[r, self.cols[r, c].astype(np.intp)] = d[r, c]
        return out


def forward_rank_index(
    ret: np.ndarray, packed: Packed, rows: slice, k: int, last_row: int
) -> RankIndex:
    """``RankIndex`` of the k-session forward return ``ret[t + k]`` on ``rows``, in the
    ``packed`` layout of those rows, NaN where t + k is past ``last_row`` (forward returns never
    reach past the evaluated window)."""
    T = ret.shape[0]
    f = np.full((rows.stop - rows.start, ret.shape[1]), np.nan, dtype=out_dtype(ret))
    src = slice(rows.start + k, min(rows.stop + k, T))
    f[: src.stop - src.start] = ret[src]
    f[max(last_row - k + 1 - rows.start, 0) :] = np.nan
    return RankIndex(packed.gather(f))


def cs_demean(
    x: np.ndarray, mask: np.ndarray | None = None, groups: np.ndarray | None = None,
    first_row: int = 0,
) -> np.ndarray:  # fmt: skip
    """Subtract the row mean (or, with ``groups``, the mean of each group in the row). Names
    in a group of one get 0. With ``groups`` and ``first_row``, rows before ``first_row`` are
    left NaN (not computed)."""
    ok = _valid(x, mask)
    out = np.where(ok, x, np.nan).astype(out_dtype(x), copy=False)
    if groups is None:
        n = ok.sum(axis=1, keepdims=True)
        mu = np.divide(np.where(ok, x, 0).sum(axis=1, keepdims=True, dtype=np.float64), n,
                       where=n > 0, out=np.zeros((x.shape[0], 1)))  # fmt: skip
        return (out - mu).astype(out.dtype, copy=False)
    if groups.dtype.kind in "iu" and groups.shape == x.shape and (f := _fast(x)):
        g0 = int(groups.min())
        size = int(groups.max()) - g0 + 1
        if size <= 4 * x.shape[1]:  # (sparse group codes stay with the array code)
            return f.demean_groups(x, ok, groups, g0, size, first_row, out.dtype)
    out[:first_row] = np.nan
    # One bincount over every (row, group) of a block of rows. Each bin adds its names in
    # column order from 0, as a per-row bincount does, so the means are the same to the bit.
    T = x.shape[0]
    for b0 in range(first_row, T, DEMEAN_BLOCK):
        t, j = np.nonzero(ok[b0 : b0 + DEMEAN_BLOCK])
        if not len(t):
            continue
        t += b0
        g = groups[t, j].astype(np.int64)
        g -= g.min()
        key = (t - b0) * (int(g.max()) + 1) + g
        if int(key.max()) > 4 * len(key) + (1 << 20):  # sparse group codes: dense bin numbers
            key = np.unique(key, return_inverse=True)[1]
        v = x[t, j]
        s = np.bincount(key, weights=v)
        c = np.bincount(key)
        out[t, j] = v - s[key] / c[key]
    return out


# Rows per block in row-blocked loops. Small blocks keep temporaries small: large fresh
# arrays cost a page fault per 4 KB on first touch, more than the arithmetic on them.
DEMEAN_BLOCK = 8


def cs_zscore(
    x: np.ndarray, mask: np.ndarray | None = None, clip: float | None = 4.0
) -> np.ndarray:
    ok = _valid(x, mask)
    dt = out_dtype(x)
    if clip and (f := _fast(x)):
        return f.cs_zscore(x, ok, clip, dt)
    v = np.where(ok, x, np.nan).astype(dt, copy=False)
    with np.errstate(invalid="ignore", divide="ignore"), warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)  # rows without a value
        mu = np.nanmean(v, axis=1, keepdims=True, dtype=np.float64)
        sd = np.nanstd(v, axis=1, keepdims=True, dtype=np.float64)
        # equal values can leave a deviation of rounding size: that is 0
        z = ((v - mu) / np.where(sd > FLAT * np.abs(mu), sd, np.nan)).astype(dt, copy=False)
    return np.clip(z, -clip, clip) if clip else z


def cs_winsorize(
    x: np.ndarray, q: float = 0.01, mask: np.ndarray | None = None, nonzero: bool = False
) -> np.ndarray:
    """Clip each row at its ``q`` / ``1 - q`` quantiles. With ``nonzero`` the quantiles are
    taken over the non-zero values only and zeros are left as they are: a sparse score
    (events on a few names, 0 elsewhere) would otherwise have both quantiles at 0 and every
    event clipped away."""
    ok = _valid(x, mask)
    if f := _fast(x):
        return f.cs_winsorize(x, ok, q, nonzero)
    v = np.where(ok, x, np.nan).astype(out_dtype(x), copy=False)
    if not nonzero:
        with np.errstate(invalid="ignore"):
            lo = np.nanquantile(v, q, axis=1, keepdims=True).astype(v.dtype, copy=False)
            hi = np.nanquantile(v, 1 - q, axis=1, keepdims=True).astype(v.dtype, copy=False)
        return np.clip(v, lo, hi)
    nz = np.where(v != 0, v, np.nan)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)  # rows without a non-zero value
        lo = np.nanquantile(nz, q, axis=1, keepdims=True).astype(v.dtype, copy=False)
        hi = np.nanquantile(nz, 1 - q, axis=1, keepdims=True).astype(v.dtype, copy=False)
    return np.where(np.isfinite(nz), np.clip(v, lo, hi), v)


def cs_neutralize(
    x: np.ndarray, exposures: list[np.ndarray], mask: np.ndarray | None = None
) -> np.ndarray:
    """Residual of a per-row least-squares regression of x on an intercept and the given
    exposures (each (T, N)). Names with a missing exposure are dropped from the row. The
    regression is in float64; the residual is float32 when x is."""
    ok = _valid(x, mask)
    for e in exposures:
        ok &= np.isfinite(e)
    out = np.full(x.shape, np.nan, dtype=out_dtype(x))
    k = len(exposures) + 1
    for t in range(x.shape[0]):
        o = ok[t]
        if o.sum() <= k + 2:
            continue
        A = np.column_stack([np.ones(o.sum())] + [e[t, o] for e in exposures])
        y = x[t, o].astype(np.float64)
        b, *_ = np.linalg.lstsq(A, y, rcond=None)
        out[t, o] = y - A @ b
    return out


def cs_scale(x: np.ndarray, gross: float = 1.0) -> np.ndarray:
    """Scale each row so the absolute values sum to ``gross`` (NaN -> 0)."""
    if x.flags.c_contiguous and x.dtype.kind == "f":  # in blocks of rows, each in the cache
        out = np.empty(x.shape, dtype=x.dtype)
        for b0 in range(0, x.shape[0], SCALE_BLOCK):
            out[b0 : b0 + SCALE_BLOCK] = _cs_scale(x[b0 : b0 + SCALE_BLOCK], gross)
        return out
    return _cs_scale(x, gross)  # (the memory order sets the order of the sums: kept)


def _cs_scale(x: np.ndarray, gross: float) -> np.ndarray:
    v = np.nan_to_num(x)
    s = np.abs(v).sum(axis=1, keepdims=True, dtype=np.float64)
    if gross != 1.0:  # (v * 1.0 is v)
        np.multiply(v, gross, out=v)
    pos = s > 0
    np.divide(v, s, out=v, where=pos)
    v[~pos[:, 0]] = 0.0
    return v


SCALE_BLOCK = 16


# --------------------------------------------------------------------------- time series


def delay(x: np.ndarray, k: int = 1) -> np.ndarray:
    """x shifted down k rows (NaN in the first k): float32 for float32 x, else float64."""
    out = np.full(x.shape, np.nan, dtype=out_dtype(x))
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
    mp = _mp(w, min_periods)
    if w > 0 and (c := _fast(x)):
        return c.moments(x, w, mp, c.SUM, out_dtype(x))

    def f(x):
        ok = np.isfinite(x)
        s = _rolling_sum(np.where(ok, x, 0.0), w)
        n = _rolling_sum(ok.astype(np.float64), w)
        s[n < mp] = np.nan
        return s

    return _by_columns(f, x.shape, out_dtype(x), x)


def ts_mean(x: np.ndarray, w: int, min_periods: int | None = None) -> np.ndarray:
    mp = _mp(w, min_periods)
    if w > 0 and (c := _fast(x)):
        return c.moments(x, w, mp, c.MEAN, out_dtype(x))

    def f(x):
        ok = np.isfinite(x)
        s = _rolling_sum(np.where(ok, x, 0.0), w)
        n = _rolling_sum(ok.astype(np.float64), w)
        with np.errstate(invalid="ignore", divide="ignore"):
            m = s / n
        m[n < mp] = np.nan
        return m

    return _by_columns(f, x.shape, out_dtype(x), x)


def ts_std(x: np.ndarray, w: int, min_periods: int | None = None) -> np.ndarray:
    mp = _mp(w, min_periods)
    if w > 0 and (c := _fast(x)):
        return c.moments(x, w, mp, c.STD, out_dtype(x))

    def f(x):
        ok = np.isfinite(x)
        xv = np.where(ok, x, 0.0)
        n = _rolling_sum(ok.astype(np.float64), w)
        s1 = _rolling_sum(xv, w)
        s2 = _rolling_sum(xv * xv, w)
        with np.errstate(invalid="ignore", divide="ignore"):
            var = (s2 - s1 * s1 / n) / (n - 1)
        var[n < mp] = np.nan
        return np.sqrt(np.clip(var, 0, None))

    return _by_columns(f, x.shape, out_dtype(x), x)


def ts_corr(x: np.ndarray, y: np.ndarray, w: int, min_periods: int | None = None) -> np.ndarray:
    mp = _mp(w, min_periods)
    if w > 0 and x.shape == y.shape and (c := _fast(x, y)):
        return c.pairs(y, x, w, mp, c.CORR, out_dtype(x, y))

    def f(x, y):
        ok = np.isfinite(x) & np.isfinite(y)
        xv, yv = np.where(ok, x, 0.0), np.where(ok, y, 0.0)
        n = _rolling_sum(ok.astype(np.float64), w)
        sx, sy = _rolling_sum(xv, w), _rolling_sum(yv, w)
        sxx, syy = _rolling_sum(xv * xv, w), _rolling_sum(yv * yv, w)
        sxy = _rolling_sum(xv * yv, w)
        with np.errstate(invalid="ignore", divide="ignore"):
            cov = sxy - sx * sy / n
            vx = sxx - sx * sx / n
            vy = syy - sy * sy / n
            r = cov / np.sqrt(vx * vy)
        r[(n < mp) | ~np.isfinite(r)] = np.nan
        return np.clip(r, -1, 1)

    return _by_columns(f, x.shape, out_dtype(x, y), x, y)


def ts_beta(y: np.ndarray, x: np.ndarray, w: int, min_periods: int | None = None) -> np.ndarray:
    """Rolling OLS slope of each column of y on x; x is (T,) or (T, N). Float32 when y (and a
    (T, N) x) is float32."""
    dt = out_dtype(y) if x.ndim == 1 else out_dtype(y, x)
    mp = _mp(w, min_periods)
    x2 = x[:, None] if x.ndim == 1 else x
    if w > 0 and x2.shape in (y.shape, (len(y), 1)) and (c := _fast(y, x2)):
        return c.pairs(y, x2, w, mp, c.BETA, dt)
    if x.ndim == 1:
        x = np.broadcast_to(x[:, None], y.shape)

    def f(y, x):
        ok = np.isfinite(x) & np.isfinite(y)
        xv, yv = np.where(ok, x, 0.0), np.where(ok, y, 0.0)
        n = _rolling_sum(ok.astype(np.float64), w)
        sx, sy = _rolling_sum(xv, w), _rolling_sum(yv, w)
        sxx, sxy = _rolling_sum(xv * xv, w), _rolling_sum(xv * yv, w)
        with np.errstate(invalid="ignore", divide="ignore"):
            b = (sxy - sx * sy / n) / (sxx - sx * sx / n)
        b[(n < mp) | ~np.isfinite(b)] = np.nan
        return b

    return _by_columns(f, y.shape, dt, y, x)


def _windowed(x: np.ndarray, w: int, fn, min_periods: int | None, block: int = 128) -> np.ndarray:
    """Apply ``fn(window_view)`` -> (T-w+1, n) in column blocks to bound memory."""
    T, N = x.shape
    out = np.full((T, N), np.nan, dtype=out_dtype(x))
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
    if w > 0 and (c := _fast(x)):
        return c.extreme(x, w, _mp(w, min_periods), 1.0, out_dtype(x))
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        return _windowed(x, w, lambda v: np.nanmax(v, axis=2), min_periods)


def ts_min(x: np.ndarray, w: int, min_periods: int | None = None) -> np.ndarray:
    if w > 0 and (c := _fast(x)):
        return c.extreme(x, w, _mp(w, min_periods), -1.0, out_dtype(x))
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        return _windowed(x, w, lambda v: np.nanmin(v, axis=2), min_periods)


def ts_rank(x: np.ndarray, w: int, min_periods: int | None = None) -> np.ndarray:
    """Percentile of the current value among the last w values of its column, in [0, 1]."""
    if w > 0 and (c := _fast(x)):
        return c.ts_rank(x, w, _mp(w, min_periods), out_dtype(x))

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
    if 0 < k <= w and (c := _fast(x)):
        return c.topk_mean(x, w, k, max(k, w // 2), 1.0 if largest else -1.0, out_dtype(x))

    def f(v):
        s = np.where(np.isfinite(v), v, -np.inf if largest else np.inf)
        part = (
            -np.partition(-s, k - 1, axis=2)[:, :, :k]
            if largest
            else np.partition(s, k - 1, axis=2)[:, :, :k]
        )
        part = np.where(np.isfinite(part), part, np.nan)
        return np.nanmean(part, axis=2)

    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        return _windowed(x, w, f, max(k, w // 2))


def ewm(x: np.ndarray, halflife: float, min_periods: int = 1,
        max_gap: int | None = None, rows: slice | None = None) -> np.ndarray:  # fmt: skip
    """Exponentially weighted mean down each column; missing values are skipped (they do not
    decay the weights), so by default the last mean is carried through gaps of any length.

    ``max_gap``: after more than ``max_gap`` rows without data a column's output is NaN, and
    its history is dropped (the next value starts a new mean). Use it for signals that can
    lose their input, e.g. a peer mean of a name whose peers drop out (``max_gap=0``: output
    only on rows with data).

    ``rows``: return only these rows (the mean still runs over every earlier row; later rows
    are not read)."""
    rows = slice(0, x.shape[0]) if rows is None else rows
    dt = out_dtype(x)  # the means run in float64; the result is float32 for float32 x
    if halflife <= 0:
        return x[rows].astype(dt)  # no smoothing, nothing carried (a copy)
    if 0 <= rows.start < rows.stop <= x.shape[0] and (c := _fast(x)):
        return c.ewm(x, halflife, min_periods, max_gap, rows, dt)
    a = 1.0 - 0.5 ** (1.0 / halflife)
    b = 1 - a
    N = x.shape[1]
    r0 = rows.start
    out = np.full((rows.stop - r0, N), np.nan, dtype=dt)
    num = np.zeros(N)
    den = np.zeros(N)
    cnt = np.zeros(N, dtype=np.int64)
    last = np.full(N, -(10**9))
    cur = np.full(N, np.nan, dtype=dt)  # each column's mean as of its last row with data
    for t in range(rows.stop):
        i = np.flatnonzero(np.isfinite(x[t]))  # only the columns with data change
        if len(i):
            n, d, c = num[i], den[i], cnt[i]
            if max_gap is not None:
                fresh = t - last[i] - 1 > max_gap
                if fresh.any():
                    n[fresh] = d[fresh] = 0.0
                    c[fresh] = 0
                last[i] = t
            n = b * n + a * x[t][i]
            d = b * d + a
            c += 1
            num[i], den[i], cnt[i] = n, d, c
            n /= d
            if min_periods > 1:
                n[c < min_periods] = np.nan
            cur[i] = n
        if t >= r0:
            row = out[t - r0]
            row[:] = cur
            if max_gap is not None:
                row[last < t - max_gap] = np.nan
    return out


def decay_linear(x: np.ndarray, w: int) -> np.ndarray:
    """Linearly weighted mean of the last w rows (weight w on today, 1 on the oldest)."""
    if w > 0 and (c := _fast(x)):
        return c.decay_linear(x, w, _mp(w, None), out_dtype(x))
    wts = np.arange(1, w + 1, dtype=np.float64)

    def f(v):
        fin = np.isfinite(v)
        num = np.where(fin, v, 0.0) @ wts
        den = fin @ wts
        return num / np.where(den > 0, den, np.nan)

    return _windowed(x, w, f, None)


def ffill(x: np.ndarray, limit: int | None = None) -> np.ndarray:
    """Carry the last finite value of each column forward (at most ``limit`` rows)."""
    if c := _fast(x):
        return c.ffill(x, limit)
    T, N = x.shape
    it = np.int32 if T < 2**31 else np.int64
    idx = np.where(np.isfinite(x), np.arange(T, dtype=it)[:, None], it(-1))
    np.maximum.accumulate(idx, axis=0, out=idx)
    out = np.where(idx >= 0, x[np.clip(idx, 0, None), np.arange(N)[None, :]], np.nan)
    if limit is not None:
        out[(np.arange(T)[:, None] - idx) > limit] = np.nan
    return out


def gate(x: np.ndarray, mask: np.ndarray, hold: int = 0) -> np.ndarray:
    """``x`` where ``mask`` (the subset a signal applies to), NaN elsewhere. With ``hold`` k a
    name stays in for k sessions after it leaves the subset, at its last value inside it
    (only earlier rows are read). Register the alpha with ``gated=True`` so that the
    evaluator gives the names outside a neutral score instead of no position
    (``Alpha.gated``): without it, names entering and leaving the subset churn the book."""
    g = np.where(mask, x, np.nan)
    if not hold:
        return g
    # row numbers are exact in float32 (below 2**24)
    rows = np.arange(x.shape[0], dtype=np.float32)[:, None]
    last_in = ffill(np.where(mask, rows, np.float32(np.nan)))
    since = rows - last_in
    held = ffill(g)
    return np.where(mask, g, np.where(since <= hold, held, np.nan))
