"""Compiled loops behind the slow operators of ``ops`` (which calls them; use ``ops``).

Each loop does the same operations in the same order and precision as the array code it stands
for (float64 inside, rounded once to the result's type), so the numbers are equal to the bit,
except where a docstring says otherwise. ``tests/test_fast_ops.py`` holds the two together: with
``ops.COMPILED = False`` every operator runs its array code.

Inputs are C-ordered (T, N) float32 or float64 arrays (``ready``); anything else stays with the
array code. The time-series loops walk the rows of a block of columns, so that what they keep per
column (running sums, the last ``w`` of them) stays in the processor's cache.
"""

from __future__ import annotations

import os
import threading

from veyra import config

os.environ.setdefault("NUMBA_CACHE_DIR", str(config.DATA_DIR / "research" / "numba_cache"))

import numba  # noqa: E402
import numpy as np  # noqa: E402
from numba import njit, prange  # noqa: E402

B = 64  # columns per block
THREADS = 8  # more only compete for memory bandwidth
_OPTS = {"parallel": True, "cache": True, "error_model": "numpy"}
_FLOATS = (np.dtype(np.float32), np.dtype(np.float64))


def ready(*xs) -> bool:
    """Whether the loops can take ``xs``: plain non-empty float arrays of two dimensions."""
    return all(
        type(x) in (np.ndarray, np.memmap) and x.ndim == 2 and x.dtype in _FLOATS and x.size
        and x.dtype.isnative for x in xs
    )  # fmt: skip


def _in(a: np.ndarray) -> np.ndarray:
    """An input as the loops take it: C order, and read-only whether or not ``a`` is (numba
    compiles a loop once per kind of array)."""
    v = np.ascontiguousarray(a).view()
    v.flags.writeable = False
    return v


_LOCK = threading.Lock()  # numba's own thread pool takes one caller at a time


def _run(fn, *args) -> None:
    """``fn(*args)`` on at most ``THREADS`` threads (fewer if the process was set to fewer)."""
    with _LOCK:
        n = numba.get_num_threads()
        numba.set_num_threads(min(n, THREADS))
        try:
            fn(*args)
        finally:
            numba.set_num_threads(n)


# --------------------------------------------------------------------------- rolling sums

SUM, MEAN, STD = 0, 1, 2


@njit(**_OPTS)
def _moments(x, w, mp, kind, out):
    T, N = x.shape
    for b in prange((N + B - 1) // B):
        j0 = b * B
        m = min(B, N - j0)
        cn, c1, c2 = np.zeros(m), np.zeros(m), np.zeros(m)
        # the sums as of the last w rows: the window is the difference of two of them
        rn, r1 = np.zeros((w, m)), np.zeros((w, m))
        r2 = np.zeros((w if kind == STD else 1, m))
        for t in range(T):
            k = t % w
            row, o = x[t, j0 : j0 + m], out[t, j0 : j0 + m]
            pn, p1 = rn[k], r1[k]
            if kind == STD:
                p2 = r2[k]
                for j in range(m):
                    v = np.float64(row[j])
                    ok = np.isfinite(v)
                    v = v if ok else 0.0
                    cn[j] += 1.0 if ok else 0.0
                    c1[j] += v
                    c2[j] += v * v
                    n, s1, s2 = cn[j] - pn[j], c1[j] - p1[j], c2[j] - p2[j]
                    pn[j], p1[j], p2[j] = cn[j], c1[j], c2[j]
                    var = (s2 - s1 * s1 / n) / (n - 1)
                    var = 0.0 if var < 0 else var
                    o[j] = np.sqrt(var) if n >= mp else np.nan
            else:
                for j in range(m):
                    v = np.float64(row[j])
                    ok = np.isfinite(v)
                    cn[j] += 1.0 if ok else 0.0
                    c1[j] += v if ok else 0.0
                    n, s1 = cn[j] - pn[j], c1[j] - p1[j]
                    pn[j], p1[j] = cn[j], c1[j]
                    r = s1 / n if kind == MEAN else s1
                    o[j] = r if n >= mp else np.nan


def moments(x: np.ndarray, w: int, mp: int, kind: int, dtype) -> np.ndarray:
    """Rolling ``SUM``, ``MEAN`` or ``STD`` over the finite values of the last ``w`` rows, NaN
    where fewer than ``mp``."""
    out = np.empty(x.shape, dtype=dtype)
    _run(_moments, _in(x), min(w, x.shape[0]), mp, kind, out)
    return out


CORR, BETA = 0, 1


@njit(**_OPTS)
def _pairs(y, x, w, mp, kind, out):
    """``x`` (T, N), or (T, 1) for one series against every column of ``y``."""
    T, N = y.shape
    one = x.shape[1] == 1 and N != 1
    for b in prange((N + B - 1) // B):
        j0 = b * B
        m = min(B, N - j0)
        c = np.zeros((6, m))
        ring = np.zeros((w, 6, m))
        for t in range(T):
            p = ring[t % w]
            for j in range(m):
                a = np.float64(x[t, 0 if one else j0 + j])
                v = np.float64(y[t, j0 + j])
                ok = np.isfinite(a) and np.isfinite(v)
                a, v = (a if ok else 0.0), (v if ok else 0.0)
                c[0, j] += 1.0 if ok else 0.0
                c[1, j] += a
                c[2, j] += v
                c[3, j] += a * a
                c[4, j] += v * v
                c[5, j] += a * v
                n, sx, sy = c[0, j] - p[0, j], c[1, j] - p[1, j], c[2, j] - p[2, j]
                sxx, syy, sxy = c[3, j] - p[3, j], c[4, j] - p[4, j], c[5, j] - p[5, j]
                for q in range(6):
                    p[q, j] = c[q, j]
                if kind == CORR:
                    r = (sxy - sx * sy / n) / np.sqrt((sxx - sx * sx / n) * (syy - sy * sy / n))
                    r = r if np.isfinite(r) else np.nan
                    r = -1.0 if r < -1 else (1.0 if r > 1 else r)
                else:
                    r = (sxy - sx * sy / n) / (sxx - sx * sx / n)
                    r = r if np.isfinite(r) else np.nan
                out[t, j0 + j] = r if n >= mp else np.nan


def pairs(y: np.ndarray, x: np.ndarray, w: int, mp: int, kind: int, dtype) -> np.ndarray:
    """Rolling correlation of ``x`` and ``y`` (``CORR``) or slope of ``y`` on ``x`` (``BETA``)."""
    out = np.empty(y.shape, dtype=dtype)
    y, x = _in(y), _in(x)
    _run(_pairs, y, x, min(w, y.shape[0]), mp, kind, out)
    return out


# --------------------------------------------------------------------------- windows


@njit(**_OPTS)
def _extreme(x, w, need, sign, out):
    T, N = x.shape
    for b in prange((N + B - 1) // B):
        j0 = b * B
        m = min(B, N - j0)
        v = np.empty((m, T))
        for t in range(T):
            for j in range(m):
                v[j, t] = sign * np.float64(x[t, j0 + j])
        q = np.empty(T, dtype=np.int64)  # rows still able to be the largest, by falling value
        for j in range(m):
            s = v[j]
            a = e = n = 0
            for t in range(T):
                n += np.isfinite(s[t])
                if t >= w:
                    n -= np.isfinite(s[t - w])
                    if a < e and q[a] == t - w:
                        a += 1
                if s[t] == s[t]:
                    while a < e and s[q[e - 1]] <= s[t]:
                        e -= 1
                    q[e] = t
                    e += 1
                out[t, j0 + j] = sign * s[q[a]] if t >= w - 1 and n >= need and a < e else np.nan


def extreme(x: np.ndarray, w: int, need: int, sign: float, dtype) -> np.ndarray:
    """Largest (``sign`` 1) or smallest (-1) value of the last ``w`` rows, once there are ``w``
    rows with ``need`` finite values among them."""
    out = np.empty(x.shape, dtype=dtype)
    _run(_extreme, _in(x), w, need, sign, out)
    return out


@njit(**_OPTS)
def _ts_rank(x, w, need, out):
    T, N = x.shape
    for b in prange((N + B - 1) // B):
        j0 = b * B
        m = min(B, N - j0)
        v = np.empty((m, T), dtype=x.dtype)
        for t in range(T):
            for j in range(m):
                v[j, t] = x[t, j0 + j] if np.isfinite(x[t, j0 + j]) else np.nan
        for j in range(m):
            s = v[j]
            n = 0
            for t in range(T):
                n += s[t] == s[t]
                if t >= w:
                    n -= s[t - w] == s[t - w]
                r = np.nan
                cur = s[t]
                if t >= w - 1 and n >= need and cur == cur:
                    less = np.int32(0)
                    eq = np.int32(0)
                    win = s[t - w + 1 : t + 1]
                    for i in range(w):  # (NaN compares false)
                        less += np.int32(win[i] < cur)
                        eq += np.int32(win[i] == cur)
                    r = (less + 0.5 * (eq - 1)) / max(n - 1, 1)
                out[t, j0 + j] = r


def ts_rank(x: np.ndarray, w: int, need: int, dtype) -> np.ndarray:
    out = np.empty(x.shape, dtype=dtype)
    _run(_ts_rank, _in(x), w, need, out)
    return out


# --------------------------------------------------------------------------- carried values


@njit(**_OPTS)
def _ffill(x, limit, out):
    T, N = x.shape
    for b in prange((N + B - 1) // B):
        j0 = b * B
        m = min(B, N - j0)
        last = np.full(m, -1)
        val = np.full(m, np.nan, dtype=x.dtype)
        for t in range(T):
            for j in range(m):
                v = x[t, j0 + j]
                if np.isfinite(v):
                    val[j], last[j] = v, t
                out[t, j0 + j] = val[j] if t - last[j] <= limit else np.nan


def ffill(x: np.ndarray, limit: int | None) -> np.ndarray:
    out = np.empty(x.shape, dtype=x.dtype)
    _run(_ffill, _in(x), 2 * x.shape[0] if limit is None else limit, out)
    return out


@njit(**_OPTS)
def _ewm(x, a, halflife_b, min_periods, max_gap, r0, out):
    T, N = x.shape
    T = r0 + out.shape[0]
    f = x.dtype.type
    af = f(a)  # numpy multiplies a float32 row in float32
    for b in prange((N + B - 1) // B):
        j0 = b * B
        m = min(B, N - j0)
        num, den = np.zeros(m), np.zeros(m)
        cnt = np.zeros(m, dtype=np.int64)
        last = np.full(m, -(10**9))
        cur = np.full(m, np.nan, dtype=out.dtype)
        for t in range(T):
            for j in range(m):
                v = x[t, j0 + j]
                if not np.isfinite(v):
                    continue
                if max_gap >= 0 and t - last[j] - 1 > max_gap:
                    num[j] = den[j] = 0.0
                    cnt[j] = 0
                last[j] = t
                num[j] = halflife_b * num[j] + np.float64(f(af * v))
                den[j] = halflife_b * den[j] + a
                cnt[j] += 1
                cur[j] = num[j] / den[j] if cnt[j] >= min_periods else np.nan
            if t >= r0:
                for j in range(m):
                    gone = max_gap >= 0 and last[j] < t - max_gap
                    out[t - r0, j0 + j] = np.nan if gone else cur[j]


def ewm(x: np.ndarray, halflife: float, min_periods: int, max_gap: int | None, rows: slice,
        dtype) -> np.ndarray:  # fmt: skip
    a = 1.0 - 0.5 ** (1.0 / halflife)
    out = np.empty((rows.stop - rows.start, x.shape[1]), dtype=dtype)
    gap = -1 if max_gap is None else max_gap
    _run(_ewm, _in(x), a, 1 - a, min_periods, gap, rows.start, out)
    return out


# --------------------------------------------------------------------------- across names


@njit(**_OPTS)
def _keys32(bits, m, key, n):
    """For each float32 of ``m`` (its ``bits``) an integer that sorts like it, with the column in
    the low 16 bits, packed to the left; the largest integer after them."""
    for t in prange(bits.shape[0]):
        k = 0
        for j in range(bits.shape[1]):
            if m[t, j]:
                b = np.uint64(bits[t, j])
                if b == np.uint64(1) << np.uint64(31):  # -0.0 is 0.0
                    b = np.uint64(0)
                if b >> np.uint64(31):  # negative: larger bits are smaller numbers
                    b = (np.uint64(1) << np.uint64(32)) - b
                else:
                    b += np.uint64(1) << np.uint64(31)
                key[t, k] = (b << np.uint64(16)) | np.uint64(j)
                k += 1
        n[t] = k
        key[t, k:] = np.uint64(0xFFFFFFFFFFFFFFFF)


@njit(**_OPTS)
def _ranks_of_keys(key, n, out):
    for t in prange(key.shape[0]):
        out[t] = np.nan
        i = 0
        while i < n[t] and n[t] > 1:
            v = key[t, i] >> np.uint64(16)
            e = i + 1
            while e < n[t] and key[t, e] >> np.uint64(16) == v:
                e += 1
            r = (i + e - 1) / 2.0 / (n[t] - 1) - 0.5
            for q in range(i, e):
                out[t, key[t, q] & np.uint64(0xFFFF)] = r
            i = e


@njit(**_OPTS)
def _rank_rows(x, m, out):
    for t in prange(x.shape[0]):
        out[t] = np.nan
        at = np.flatnonzero(m[t])
        n = len(at)
        if n < 2:
            continue
        v = x[t][at]
        order = np.argsort(v)
        i = 0
        while i < n:
            e = i + 1
            while e < n and v[order[e]] == v[order[i]]:
                e += 1
            r = (i + e - 1) / 2.0 / (n - 1) - 0.5
            for q in range(i, e):
                out[t, at[order[q]]] = r
            i = e


RANK_ROWS = 256  # rows sorted at a time


def cs_rank(x: np.ndarray, ok: np.ndarray, dtype) -> np.ndarray:
    """Mean ranks of each row over ``ok`` (finite values), in [-0.5, 0.5]."""
    T, N = x.shape
    x, ok = _in(x), _in(ok)
    out = np.empty((T, N), dtype=dtype)
    if x.dtype != np.float32 or N > 0xFFFF:
        _run(_rank_rows, x, ok, out)
        return out
    W = int(ok.sum(axis=1).max()) if T else 0
    key, n = np.empty((min(T, RANK_ROWS), W + 1), dtype=np.uint64), np.empty(T, dtype=np.int64)
    for lo in range(0, T, RANK_ROWS):
        b = slice(lo, min(lo + RANK_ROWS, T))
        k = key[: b.stop - lo]
        _run(_keys32, x[b].view(np.uint32), ok[b], k, n[b])
        k.sort(axis=1)
        _run(_ranks_of_keys, k, n[b], out[b])
    return out


@njit(**_OPTS)
def _demean_groups(x, ok, g, g0, size, first, out):
    for t in prange(x.shape[0]):
        out[t] = np.nan
        if t < first:
            continue
        s, c = np.zeros(size), np.zeros(size)
        for j in range(x.shape[1]):
            if ok[t, j]:
                s[g[t, j] - g0] += x[t, j]
                c[g[t, j] - g0] += 1.0
        for j in range(x.shape[1]):
            if ok[t, j]:
                k = g[t, j] - g0
                out[t, j] = np.float64(x[t, j]) - s[k] / c[k]


def demean_groups(x, ok, groups, g0: int, size: int, first: int, dtype) -> np.ndarray:
    """``x`` minus the mean of its group (codes ``g0`` to ``g0 + size - 1``) in the row."""
    out = np.empty(x.shape, dtype=dtype)
    _run(_demean_groups, _in(x), _in(ok), _in(groups), g0, size,
         first, out)  # fmt: skip
    return out


@njit(**_OPTS)
def _group_mean(x, member, sic, out):
    for t in prange(x.shape[0]):
        s, c = np.zeros(100), np.zeros(100)
        for j in range(x.shape[1]):
            if member[t, j] and sic[t, j] >= 0 and np.isfinite(x[t, j]):
                s[sic[t, j]] += x[t, j]
                c[sic[t, j]] += 1.0
        for j in range(x.shape[1]):
            k = sic[t, j]
            out[t, j] = s[k] / c[k] if k >= 0 and c[k] >= 3 else np.nan


def group_mean(x, member, sic, dtype) -> np.ndarray:
    """Mean of ``x`` over the members of each industry (codes 0-99) of the row, given to each of
    its names; NaN for groups under 3."""
    out = np.empty(x.shape, dtype=dtype)
    _run(_group_mean, _in(x), _in(member),
         _in(sic), out)  # fmt: skip
    return out


@njit(**_OPTS)
def _zscore(x, ok, clip, out):
    f = out.dtype.type
    for t in prange(x.shape[0]):
        n = 0
        mu = sd = 0.0
        for j in range(x.shape[1]):
            if ok[t, j]:
                n += 1
                mu += x[t, j]
        mu /= n
        for j in range(x.shape[1]):
            if ok[t, j]:
                sd += (x[t, j] - mu) ** 2
        sd = np.sqrt(sd / n)
        flat = not sd > 1e-12 * abs(mu)  # (``ops.FLAT``) equal values, up to rounding
        for j in range(x.shape[1]):
            z = f((x[t, j] - mu) / sd) if ok[t, j] and not flat else f(np.nan)
            out[t, j] = min(max(z, f(-clip)), f(clip)) if z == z else z


def cs_zscore(x: np.ndarray, ok: np.ndarray, clip: float, dtype) -> np.ndarray:
    """Mean and deviation are plain sums here, pairwise ones in numpy: equal to rounding (1e-12
    relative in float64; a float32 result differs in its last bit now and then)."""
    out = np.empty(x.shape, dtype=dtype)
    _run(_zscore, _in(x), _in(ok), float(clip), out)
    return out


@njit(cache=True, error_model="numpy")
def _quantile(s, q):
    """``np.nanquantile`` (linear) of the sorted ``s``: the place in float64, the step between the
    two neighbours in the values' type."""
    f = s.dtype.type
    at = (len(s) - 1) * q
    i = int(np.floor(at))
    a, b = s[i], s[min(i + 1, len(s) - 1)]
    g, d = at - i, f(b - a)
    return f(b - f(d * f(1 - g))) if g >= 0.5 else f(a + f(d * f(g)))


@njit(**_OPTS)
def _winsorize(x, ok, q, nonzero, out):
    for t in prange(x.shape[0]):
        v = np.empty(x.shape[1], dtype=x.dtype)
        n = 0
        for j in range(x.shape[1]):
            if ok[t, j] and not (nonzero and x[t, j] == 0):
                v[n] = x[t, j]
                n += 1
        s = np.sort(v[:n])
        lo = _quantile(s, q) if n else x.dtype.type(np.nan)
        hi = _quantile(s, 1 - q) if n else x.dtype.type(np.nan)
        for j in range(x.shape[1]):
            if not ok[t, j]:
                out[t, j] = np.nan
            elif nonzero and x[t, j] == 0:
                out[t, j] = x[t, j]
            else:
                out[t, j] = min(max(x[t, j], lo), hi)


def cs_winsorize(x: np.ndarray, ok: np.ndarray, q: float, nonzero: bool) -> np.ndarray:
    out = np.empty(x.shape, dtype=x.dtype)
    _run(_winsorize, _in(x), _in(ok), q, nonzero, out)
    return out


# --------------------------------------------------------------------------- weighted windows


@njit(**_OPTS)
def _topk_mean(x, w, k, need, sign, out):
    T, N = x.shape
    for b in prange((N + B - 1) // B):
        j0 = b * B
        m = min(B, N - j0)
        v = np.empty((m, T))
        for t in range(T):
            for j in range(m):
                a = np.float64(x[t, j0 + j])
                v[j, t] = sign * a if np.isfinite(a) else np.nan
        top = np.empty(k)  # the k largest of the window, falling
        for j in range(m):
            s = v[j]
            n = 0
            for t in range(T):
                n += s[t] == s[t]
                if t >= w:
                    n -= s[t - w] == s[t - w]
                out[t, j0 + j] = np.nan
                if t < w - 1 or n < need:
                    continue
                c = 0
                for i in range(t - w + 1, t + 1):
                    a = s[i]
                    if a != a or (c == k and a <= top[k - 1]):
                        continue
                    e = min(c, k - 1)
                    while e > 0 and top[e - 1] < a:
                        top[e] = top[e - 1]
                        e -= 1
                    top[e] = a
                    c = min(c + 1, k)
                total = 0.0
                for i in range(c):
                    total += top[i]
                out[t, j0 + j] = sign * total / c


def topk_mean(x: np.ndarray, w: int, k: int, need: int, sign: float, dtype) -> np.ndarray:
    """Mean of the ``k`` largest (``sign`` 1) or smallest (-1) values of the window. The sum runs
    in the order of size, numpy's in that of its partition: equal to rounding (1e-12 relative)."""
    out = np.empty(x.shape, dtype=dtype)
    _run(_topk_mean, _in(x), w, k, need, sign, out)
    return out


@njit(**_OPTS)
def _decay_linear(x, w, need, out):
    T, N = x.shape
    for b in prange((N + B - 1) // B):
        j0 = b * B
        m = min(B, N - j0)
        num, den = np.empty(m), np.empty(m)
        n = np.zeros(m, dtype=np.int64)
        for t in range(T):
            for j in range(m):
                n[j] += np.isfinite(x[t, j0 + j])
                if t >= w:
                    n[j] -= np.isfinite(x[t - w, j0 + j])
                out[t, j0 + j] = np.nan
            if t < w - 1:
                continue
            num[:] = 0.0
            den[:] = 0.0
            for i in range(w):
                row = x[t - w + 1 + i, j0 : j0 + m]
                for j in range(m):
                    ok = np.isfinite(row[j])
                    num[j] += np.float64(row[j]) * (i + 1) if ok else 0.0
                    den[j] += (i + 1) if ok else 0.0
            for j in range(m):
                if n[j] >= need and den[j] > 0:
                    out[t, j0 + j] = num[j] / den[j]


def decay_linear(x: np.ndarray, w: int, need: int, dtype) -> np.ndarray:
    """The weighted sum runs from the oldest row to the newest, the array code's as BLAS likes:
    equal to rounding (1e-12 relative)."""
    out = np.empty(x.shape, dtype=dtype)
    _run(_decay_linear, _in(x), w, need, out)
    return out
