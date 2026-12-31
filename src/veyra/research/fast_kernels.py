"""Compiled inner loops of ``fast_eval``: ranks, neutralisation, smoothing, backtest, rank IC.

Arrays are in the packed layout of ``ops.Packed``: row t holds the session's universe names in
its first ``n[t]`` columns, ``cols`` gives each one's column on the panel. Every loop does what
the array code of ``evaluate`` does, in the same precision (float32 values, float64 sums), and
is tested against it. The one numerical difference: the style regression solves the normal
equations (Cholesky) where ``risk._xs_regress`` calls ``lstsq``; a session whose exposures are
nearly dependent is reported in ``bad`` and left to ``lstsq``.
"""

from __future__ import annotations

import os

from veyra import config

os.environ.setdefault("NUMBA_CACHE_DIR", str(config.DATA_DIR / "research" / "numba_cache"))

import numpy as np  # noqa: E402
from numba import njit, prange  # noqa: E402

FAST = {"reassoc", "contract", "nsz", "arcp"}  # sums may be reordered (SIMD); NaN stays NaN
PIVOT = 1e-8  # a pivot this small against its diagonal: the exposures are nearly dependent
NOISE = 1e-6  # residuals below this share of the row's largest score are 0 (``risk.NOISE``)
MIN_EXTRA = 10  # names beyond the number of styles a regression needs (``risk._xs_regress``)


@njit(parallel=True, cache=True)
def sort_keys(bits, m, key):
    """For each float32 (its ``bits``) of a row an integer that sorts like it, with the column in
    the low 16 bits; values off ``m`` come last. 0.0 and -0.0 are equal."""
    for t in prange(bits.shape[0]):
        for j in range(bits.shape[1]):
            b = np.uint64(bits[t, j])
            if not m[t, j]:
                b = np.uint64(1) << np.uint64(32)
            elif b >> np.uint64(31):  # negative: larger bits are smaller numbers
                b = (np.uint64(1) << np.uint64(32)) - b if b != np.uint64(1) << np.uint64(31) else b
            else:
                b += np.uint64(1) << np.uint64(31)
            key[t, j] = (b << np.uint64(16)) | np.uint64(j)


@njit(parallel=True, cache=True)
def columns_of(key, out):
    for t in prange(key.shape[0]):
        for j in range(key.shape[1]):
            out[t, j] = key[t, j] & np.uint64(0xFFFF)


@njit(cache=True)
def _quantile(s, q):
    """numpy's linear quantile of the sorted ``s``."""
    f = s.dtype.type
    at = (len(s) - 1) * q
    i = int(np.floor(at))
    j = min(i + 1, len(s) - 1)
    g, d = at - i, np.float64(f(s[j] - s[i]))
    return f(s[j] - d * (1 - g)) if g >= 0.5 else f(s[i] + d * g)


@njit(parallel=True, cache=True)
def z_rows(x, m, q, clip, out):
    """The "z" transform of ``evaluate.transformed``: non-zero values clipped at their ``q`` and
    1 - ``q`` quantiles, then z-scored over ``m`` and clipped at +-``clip``."""
    f = x.dtype.type
    for t in prange(x.shape[0]):
        v = np.empty(x.shape[1], dtype=x.dtype)
        n = nz = 0
        for j in range(x.shape[1]):
            out[t, j] = np.nan
            if m[t, j]:
                n += 1
                if x[t, j] != 0:
                    v[nz] = x[t, j]
                    nz += 1
        if nz == 0:  # no value, or no dispersion
            continue
        s = np.sort(v[:nz])
        lo, hi = _quantile(s, q), _quantile(s, 1 - q)
        mu = 0.0
        w = np.empty(x.shape[1], dtype=x.dtype)
        for j in range(x.shape[1]):
            if m[t, j]:
                w[j] = min(max(x[t, j], lo), hi) if x[t, j] != 0 else x[t, j]
                mu += w[j]
        mu /= n
        sd = 0.0
        for j in range(x.shape[1]):
            if m[t, j]:
                sd += (w[j] - mu) ** 2
        sd = np.sqrt(sd / n)
        if sd > 1e-12 * abs(mu):  # (``ops.FLAT``) else equal values, up to rounding
            for j in range(x.shape[1]):
                if m[t, j]:
                    out[t, j] = min(max(f((w[j] - mu) / sd), f(-clip)), f(clip))


@njit(parallel=True, cache=True)
def rank_rows(order, x, m, out):
    """``ops.cs_rank``: mean ranks of ``x`` where ``m``, in [-0.5, 0.5]. ``order[t]`` lists the
    names of ``m[t]`` first, by value."""
    T, W = x.shape
    for t in prange(T):
        n = 0
        for j in range(W):
            out[t, j] = np.nan
            n += m[t, j]
        if n < 2:
            continue
        i = 0
        while i < n:
            v = x[t, order[t, i]]
            e = i + 1
            while e < n and x[t, order[t, e]] == v:
                e += 1
            r = (i + e - 1) / 2.0 / (n - 1) - 0.5
            for q in range(i, e):
                out[t, order[t, q]] = r
            i = e


@njit(parallel=True, cache=True, fastmath=FAST)
def neutralise(y, n_names, grp, X, first, use_groups, skip_zero, out, bad):
    """Residual of each row of ``y`` (its first ``n_names[t]`` columns) from ``first`` on, NaN
    where ``y`` is missing. ``X`` (T, k, W) styles, k may be 0; ``grp`` industry codes from 0.
    ``skip_zero``: names at exactly 0 stay 0 and are left out (``evaluate.neutralise_gated``)."""
    T, W = y.shape
    k = X.shape[1]
    G = 1
    for t in range(T):
        for j in range(n_names[t]):
            G = max(G, int(grp[t, j]) + 1)
    for t in prange(T):
        out[t] = np.nan
        bad[t] = False
        if t < first:
            continue
        idx = np.empty(W, dtype=np.int64)
        n = 0
        for j in range(n_names[t]):
            v = y[t, j]
            if v == v and not (skip_zero and v == 0):
                idx[n] = j
                n += 1
        if n == 0 or (k and n < k + MIN_EXTRA):
            continue
        Y = np.empty((k + 1, n))
        tiny = 0.0
        for i in range(n):
            Y[0, i] = y[t, idx[i]]
            tiny = max(tiny, abs(Y[0, i]))
        tiny *= NOISE
        for q in range(k):
            for i in range(n):
                Y[q + 1, i] = X[t, q, idx[i]]
        if use_groups:
            g = np.empty(n, dtype=np.int64)
            c = np.zeros(G)
            for i in range(n):
                g[i] = grp[t, idx[i]]
                c[g[i]] += 1.0
            if k and n - np.count_nonzero(c) <= k:  # an exact fit: only rounding noise is left
                continue
            for q in range(k + 1):
                s = np.zeros(G)
                for i in range(n):
                    s[g[i]] += Y[q, i]
                for a in range(G):
                    if c[a] > 0:
                        s[a] /= c[a]
                for i in range(n):
                    Y[q, i] -= s[g[i]]
        else:
            for q in range(k + 1):
                Y[q] -= Y[q].sum() / n
        if k:
            A = np.empty((k, k))
            b = np.empty(k)
            for q in range(k):
                for r in range(q + 1):
                    d = 0.0
                    for i in range(n):
                        d += Y[q + 1, i] * Y[r + 1, i]
                    A[q, r] = d
                d = 0.0
                for i in range(n):
                    d += Y[q + 1, i] * Y[0, i]
                b[q] = d
            ok = True
            for q in range(k):  # Cholesky in place, forward substitution alongside
                top = A[q, q]
                for r in range(q + 1):
                    d = A[q, r]
                    for a in range(r):
                        d -= A[q, a] * A[r, a]
                    if r < q:
                        A[q, r] = d / A[r, r]
                    elif not d > PIVOT * top:
                        ok = False
                        break
                    else:
                        A[q, q] = np.sqrt(d)
                if not ok:
                    break
                d = b[q]
                for a in range(q):
                    d -= A[q, a] * b[a]
                b[q] = d / A[q, q]
            if not ok:
                bad[t] = True
                continue
            for q in range(k - 1, -1, -1):
                d = b[q]
                for a in range(q + 1, k):
                    d -= A[a, q] * b[a]
                b[q] = d / A[q, q]
            for q in range(k):
                bq = b[q]
                for i in range(n):
                    Y[0, i] -= bq * Y[q + 1, i]
        for i in range(n):
            out[t, idx[i]] = Y[0, i] if abs(Y[0, i]) > tiny else 0.0
        if skip_zero:
            for j in range(n_names[t]):
                if y[t, j] == 0:
                    out[t, j] = 0.0


@njit(cache=True)
def ewm(x, cols, n_names, N, halflife, max_gap, first, out):
    """``ops.ewm(x, halflife, max_gap=max_gap)`` read at each session's universe names, for the
    rows from ``first`` on (``out`` has only these)."""
    a = 1.0 - 0.5 ** (1.0 / halflife)
    b = 1 - a
    a4 = np.float32(a)  # numpy multiplies a float32 score by a Python number in float32
    num, den = np.zeros(N), np.zeros(N)
    cur = np.full(N, np.nan, dtype=np.float32)
    last = np.full(N, -(10**9))
    for t in range(x.shape[0]):
        for j in range(n_names[t]):
            v = x[t, j]
            if v != v:
                continue
            c = cols[t, j]
            if t - last[c] - 1 > max_gap:
                num[c] = den[c] = 0.0
            last[c] = t
            num[c] = b * num[c] + np.float32(a4 * v)
            den[c] = b * den[c] + a
            cur[c] = num[c] / den[c]
        if t >= first:
            o = out[t - first]
            o[:] = np.nan
            for j in range(n_names[t]):
                c = cols[t, j]
                if last[c] >= t - max_gap:
                    o[j] = cur[c]


@njit(parallel=True, cache=True, fastmath=FAST)
def scale(w, n_names):
    """``ops.cs_scale`` to gross 1, in place; missing values become 0."""
    for t in prange(w.shape[0]):
        s = 0.0
        for j in range(w.shape[1]):
            if j >= n_names[t] or w[t, j] != w[t, j]:
                w[t, j] = 0.0
            s += abs(np.float64(w[t, j]))
        for j in range(n_names[t]):
            w[t, j] = np.float64(w[t, j]) / s if s > 0 else 0.0


@njit(parallel=True, cache=True)
def unpack(w, cols, n_names, out):
    """The packed book on all panel columns."""
    for t in prange(w.shape[0]):
        out[t] = 0.0
        for j in range(n_names[t]):
            out[t, cols[t, j]] = w[t, j]


@njit(parallel=True, cache=True, fastmath=FAST)
def backtest(w, r, gr, spread, impact, aum, lag, pnl, traded, cost, short):
    """Per session: P&L of the book of ``lag`` + 1 closes before, then at its close the amount
    traded against the drifted book, the model's cost (``spread`` with a row: else 0) and the
    short book. The accounting of ``backtest.run``, before costs are moved to the next day."""
    T, N = w.shape
    none = np.zeros(N, dtype=np.float32)
    model = spread.shape[0] == T
    aum4 = np.float32(aum)
    for t in prange(T):
        held = w[t - lag] if t >= lag else none
        prev = w[t - lag - 1] if t >= lag + 1 else none
        rt, gt = r[t], gr[t]
        p = q_ = s = 0.0
        for i in range(N):
            p += np.float32(prev[i] * rt[i])
            q_ += abs(np.float32(held[i] - np.float32(prev[i] * gt[i])))
            s += max(-held[i], np.float32(0))
        pnl[t], traded[t], short[t] = p, q_, s
        c = 0.0
        if model:
            sp, im = spread[t], impact[t]
            for i in range(N):
                q = abs(np.float32(held[i] - np.float32(prev[i] * gt[i])))
                if q > 0:
                    u = np.float32(sp[i] + np.float32(im[i] * np.sqrt(np.float32(q * aum4))))
                    if u == u:
                        c += np.float32(q * u)
        cost[t] = c


@njit(parallel=True, cache=True)
def rank_ic(xo, x, xn, fok, fidx, mask, min_names, out):
    """``evaluate.rank_ic``: Spearman correlation per row over names finite in both (and in
    ``mask``, when it has rows). ``xo`` (T, W): names by score, the ``xn[t]`` finite ones first;
    ``fok`` / ``fidx``: the forward return's ``RankIndex`` (finite; order, run starts, ends)."""
    T, W = x.shape
    masked = mask.shape[0] == T
    for t in prange(T):
        use = np.empty(W, dtype=np.bool_)
        n = 0
        for j in range(W):
            use[j] = x[t, j] == x[t, j] and fok[t, j] and (not masked or mask[t, j])
            n += use[j]
        out[t] = np.nan
        if n < min_names:
            continue
        cx = np.empty(W, dtype=np.int64)
        sxx = sxy = sff = 0.0
        i, before = 0, 0
        while i < xn[t]:
            v = x[t, xo[t, i]]
            e, c = i, 0
            while e < xn[t] and x[t, xo[t, e]] == v:
                c += use[xo[t, e]]
                e += 1
            r = 2 * before + c - n
            for q in range(i, e):
                cx[xo[t, q]] = r
            sxx += np.float64(r) * r * c
            before += c
            i = e
        i, before = 0, 0
        order, end = fidx[0, t], fidx[2, t]
        while i < W and before < n:
            e, c = int(end[i]), 0
            s = 0
            for q in range(i, e):
                j = order[q]
                if use[j]:
                    c += 1
                    s += cx[j]
            r = 2 * before + c - n
            sxy += np.float64(r) * s
            sff += np.float64(r) * r * c
            before += c
            i = e
        d = np.sqrt(sxx * sff)
        if d > 0:
            out[t] = sxy / d


@njit(parallel=True, cache=True, fastmath=FAST)
def legs(prev, ex, long, short):
    """P&L of the long and of the short names of ``prev`` on ``ex`` (excess returns)."""
    for t in prange(prev.shape[0]):
        a = b = 0.0
        for i in range(prev.shape[1]):
            v = np.float32(prev[t, i] * ex[t, i])
            if prev[t, i] > 0:
                a += v
            else:
                b += v
        long[t], short[t] = a, b


@njit(parallel=True, cache=True, fastmath=FAST)
def attribute_days(prev, r, bucket, clip, out):
    """Per session of the book held (``prev``): columns of ``out`` are gross P&L, P&L with
    returns clipped at +-``clip``, of the longs, of the shorts, then P&L and gross exposure of
    each of the three liquidity buckets (``bucket`` 0-2, -1 none)."""
    c4 = np.float32(clip)
    for t in prange(prev.shape[0]):
        g = gc = lo = sh = 0.0
        d, e = np.zeros(3), np.zeros(3)
        for i in range(prev.shape[1]):
            w = prev[t, i]
            if w == 0:
                continue
            c = np.float32(w * r[t, i])
            g += c
            gc += np.float32(w * min(max(r[t, i], -c4), c4))
            if w > 0:
                lo += c
            else:
                sh += c
            b = bucket[t, i]
            if b >= 0:
                d[b] += c
                e[b] += abs(w)
        o = out[t]
        o[0], o[1], o[2], o[3] = g, gc, lo, sh
        for b in range(3):
            o[4 + b], o[7 + b] = d[b], e[b]


@njit(cache=True)
def attribute_names(prev, r, tot, held, at, val):
    """Total P&L and sessions held per name; and every non-zero name-day: ``at`` (row * N +
    column) and its P&L. Returns how many."""
    T, N = prev.shape
    k = 0
    for t in range(T):
        for i in range(N):
            w = prev[t, i]
            if w == 0:
                continue
            held[i] += 1
            c = np.float32(w * r[t, i])
            if c != 0:
                tot[i] += c
                at[k] = t * N + i
                val[k] = c
                k += 1
    return k
