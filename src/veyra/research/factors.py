"""Factor models for ideas: exposures, daily cross-sectional regressions, statistical factors, and what
is left of a stock's return without them.

A model says: the return of stock i on day t is the sum of its exposures times what each factor earned
that day, plus a part of its own. Here the exposures are known before the day starts, the factor returns
come from one regression across all stocks per day, and the own part is the residual::

    from veyra.research import factors

    m = factors.model(ctx, "barra")                          # a named set of exposures
    m = factors.model(ctx, ["beta", "size"], own={"tone": x}, industry="sic3")   # or your own
    m = factors.pca(ctx, k=15, window=252)                   # factors found in the returns
    m = factors.timeseries(ctx, *factors.etf_returns(ctx, ["SPY", "XLK"]))       # betas to series

    m.residual(5)        # the last 5 sessions without the factors, up to the decision
    m.s_score(60)        # how far the sum of residuals is from its mean, and how fast it returns
    m.specific_risk()    # volatility of the own part
    m.predict(g)         # exposures times expected factor returns g: factor momentum, for example
    m.fit(x).resid       # anything else without the factors: a score, a ratio, volume

**Time.** Row t of an exposure is what both decisions of day t know: prices and figures through the close
of t-1, standardised over the universe of t. The same row explains the return of day t, so nothing of the
day is in what explains it. So one set of exposures serves both auctions. What the methods return is
ready for the decision of row t. Names beginning with ``day_`` are the exception: they describe the
whole session t and need ``ops.delay(x, 1)``, like ``p.ret``. An exposure of your own must be known at
the decision of its row, too: ``ops.delay`` what describes whole days.

**Today.** The part of day t up to the decision comes from the same regression on ``ctx.r_now``. Before
09:25 only some of the stocks have traded: they alone say what the factors did, and a stock that has not
traded has a residual of 0 for this part: nothing is known of it.

**The regression** is over the universe, weighted by the square root of the market cap as in Barra's
models (the residual variance of a small stock is larger) or equally, with a market factor, a factor per
industry and one per exposure. Small and unknown industries (under ``SMALL`` stocks that day) are one.
Stocks outside the universe that day take no part in it, but get a residual from the same factor
returns: one that joins the universe has a past.

**On disk.** The named exposures, the sets of ``SETS`` and ``pca(ctx)`` as they stand are computed once
per panel and kept under ``research/.../factors``, in files all workers map. Any other model stays in
memory with the caller (hundreds of variants of half a GB each would fill the disk): keep the model with ``ctx.get("name", lambda: factors.model(...))`` when several
alphas of a file use it.
"""

from __future__ import annotations

import logging
from collections.abc import Callable, Mapping, Sequence
from functools import partial
from typing import NamedTuple

import numpy as np
import polars as pl

from veyra.research import derived, figures, ops
from veyra.research.fast_ops import _run  # (it also names numba's folder)

from numba import njit, prange  # noqa: E402  isort: skip

log = logging.getLogger(__name__)

CLIP = 3.0  # exposures end at this many standard deviations
FEW = 0.05  # share of the universe that must have a value of an exposure
SMALL = 5  # stocks an industry needs on a day for a factor of its own
START = 252  # first session of a model: nothing has a history before
KEPT = ("loadings", "day", "now_close", "now_open", "risk63")  # parts of a named model on the disk
BLOCK = 128  # sessions handled at a time, to bound memory
GROUPS = 1000  # codes of industries are below this
LIMIT = 0.5  # returns beyond it count as this much when factor returns are estimated
ANN = 252


# --------------------------------------------------------------------------- exposures


def _log(x) -> np.ndarray:
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where(x > 0, np.log(x), np.nan).astype(np.float32)


def _per(a, b) -> np.ndarray:
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where(b > 0, a / b, np.nan).astype(np.float32)


def _mean2(a, b) -> np.ndarray:
    """Mean of two arrays, one of them where the other is missing."""
    a, b = np.where(np.isfinite(a), a, b), np.where(np.isfinite(b), b, a)
    return (a + b) / 2


def _cap(ctx) -> np.ndarray:
    return np.asarray(ctx._fund_of("mcap", True))


def _log_cap(ctx) -> np.ndarray:
    """Log market cap; unknown ones (a tenth of the members) from the day's line on log dollar
    volume over the universe."""
    return _kept(ctx, "logcap", lambda: _make_log_cap(ctx))


def _make_log_cap(ctx) -> np.ndarray:
    lm, lv = _log(_cap(ctx)), _log(ctx.dv_mean(63))
    out = lm.copy()
    for t in range(lm.shape[0]):
        both = ctx.univ[t] & np.isfinite(lm[t]) & np.isfinite(lv[t])
        if both.sum() >= 30:
            b, a = np.polyfit(lv[t, both].astype(np.float64), lm[t, both].astype(np.float64), 1)
            out[t] = np.where(np.isfinite(lm[t]), lm[t], a + b * lv[t])
    return out


def _resvol(ctx) -> np.ndarray:
    own = ctx.p.ret - ops.delay(ctx.beta, 1) * ctx.mkt[:, None]
    return _log(ops.ts_std(own.astype(np.float32), 63))


def _shares(ctx) -> np.ndarray:
    """Log change of the number of shares in a year, splits taken out: cap growth less price gain."""
    cap, k = _log(_cap(ctx)), np.cumsum(np.nan_to_num(np.log(np.where(ctx.p.split > 0, ctx.p.split, 1))), axis=0)
    n = cap - _log(ctx.p.close) - k
    return (n - ops.delay(n, 252)).astype(np.float32)


def _dividends(ctx) -> np.ndarray:
    k = np.cumsum(np.log(np.where(ctx.p.split > 0, ctx.p.split, 1).astype(np.float64)), axis=0)
    paid = np.nan_to_num(np.asarray(ctx.p.div, np.float64)) * np.exp(k)
    return _per(ops.ts_sum(paid, 252, 1) * np.exp(-k), ctx.p.close)


def _growth(ctx, item: str) -> np.ndarray:
    return _log(_per(figures.figure(ctx, item), figures.figure(ctx, item, ago=4)))


def _fig(ctx, item: str) -> np.ndarray:
    return figures.figure(ctx, item)


def _leverage(ctx) -> np.ndarray:
    liab, assets = _fig(ctx, "liabilities"), _fig(ctx, "assets")
    return _per(np.where(np.isfinite(liab), liab, assets - _fig(ctx, "equity")), assets)


def _group_mean(ctx, x) -> np.ndarray:
    return ctx.group_mean(x.astype(np.float32))


# name -> (what it is, how the close of t gives it, others it is made independent of)
EXPOSURES: dict[str, tuple[str, Callable, tuple[str, ...]]] = {
    "beta": ("252-day beta on the equal-weighted market", lambda c: c.beta, ()),
    "size": ("log market cap", _log_cap, ()),
    "nlsize": ("cube of size: middle against both ends", None, ("size",)),
    "resvol": ("63-day volatility without the market", _resvol, ("beta", "size")),
    "liquidity": ("63-day dollar volume over market cap",
                  lambda c: _log(c.dv_mean(63)) - _log_cap(c), ("size",)),
    "voltrend": ("21-day over 252-day dollar volume", lambda c: _log(c.dv_mean(21) / c.dv_mean(252)), ()),
    "mom": ("return of months 2 to 12", lambda c: ops.delay(ops.ts_sum(c.lr, 231, 150), 21), ()),
    "rev5": ("return of 5 days", lambda c: ops.ts_sum(c.lr, 5, 4), ()),
    "rev21": ("return of 21 days", lambda c: ops.ts_sum(c.lr, 21, 15), ()),
    "ltrev": ("return of years 2 and 3", lambda c: ops.delay(ops.ts_sum(c.lr, 504, 300), 252), ()),
    "indmom": ("126-day return of the industry (for models without industries)",
               lambda c: _group_mean(c, ops.ts_sum(c.lr, 126, 90)), ()),
    "btop": ("book equity over market cap", lambda c: _per(_fig(c, "equity"), _cap(c)), ()),
    "eyield": ("earnings and operating cash flow over market cap", lambda c: _mean2(
        _per(_fig(c, "net_income_ttm"), _cap(c)), _per(_fig(c, "cfo_ttm"), _cap(c))), ()),
    "stop": ("revenue over market cap, log", lambda c: _log(_per(_fig(c, "revenue_ttm"), _cap(c))), ()),
    "divyld": ("dividends of a year over price", _dividends, ()),
    "leverage": ("liabilities over assets", _leverage, ()),
    "gprof": ("gross profit over assets", lambda c: _per(_fig(c, "gross_profit_ttm"), _fig(c, "assets")), ()),
    "roe": ("earnings over book equity", lambda c: _per(_fig(c, "net_income_ttm"), _fig(c, "equity")), ()),
    "accruals": ("earnings less operating cash flow, over assets", lambda c: _per(
        _fig(c, "net_income_ttm") - _fig(c, "cfo_ttm"), _fig(c, "assets")), ()),
    "growth": ("log growth of revenue in a year", lambda c: _growth(c, "revenue_ttm"), ()),
    "invest": ("log growth of assets in a year", lambda c: _growth(c, "assets"), ()),
    "issuance": ("log growth of the number of shares in a year", _shares, ()),
    "earnvar": ("spread of 8 quarters' earnings, over assets", lambda c: _log(_per(
        figures.spread(c, "net_income_q", 8), _fig(c, "assets"))), ()),
}  # fmt: skip

# named sets: (exposures, industries)
SETS: dict[str, tuple[tuple[str, ...], str]] = {
    "market": ((), "none"),
    "industry": ((), "sic2"),
    "core": (("beta", "resvol", "size"), "sic2"),
    "quality5": (("beta", "size", "btop", "gprof", "invest"), "none"),
    "barra": (("beta", "resvol", "size", "nlsize", "liquidity", "mom", "rev21", "ltrev", "btop", "eyield",
               "divyld", "leverage", "growth", "gprof", "earnvar"), "sic2"),
}  # fmt: skip


def _in_universe(ctx, x: np.ndarray) -> np.ndarray:
    """Mean 0 and deviation 1 over the universe of each session, ended at +-``CLIP``; the same scale for
    the other stocks. Missing is 0, the average, for a stock that traded the day before.

    First, values far outside the middle 95% are brought to its edge, as far out as it is wide. Without
    this one company with assets of 10 dollars (a shell before a merger) makes the deviation of a ratio
    so large that all others have the same exposure, and the factor is that one stock. For the same
    reason a session on which under ``FEW`` of the universe have a value has no exposure: 0 for all."""
    out = np.empty(x.shape, dtype=np.float32)
    there = np.isfinite(ops.delay(ctx.p.close, 1)) | ctx.univ
    for lo in range(0, len(x), BLOCK):
        s = slice(lo, lo + BLOCK)
        v = np.array(x[s], dtype=np.float64)
        v[~np.isfinite(v)] = np.nan
        n = np.ascontiguousarray(ctx.univ[s])
        _run(_scale, v, n, np.ascontiguousarray(there[s]), CLIP, out[s])
    return out


@njit(parallel=True, cache=True, error_model="numpy")
def _scale(x, univ, there, clip, out):
    for t in prange(x.shape[0]):
        n, m, s, members = 0, 0.0, 0.0, 0
        v = np.empty(x.shape[1])
        for j in range(x.shape[1]):
            members += univ[t, j]
            if univ[t, j] and x[t, j] == x[t, j]:
                v[n] = x[t, j]
                n += 1
        if n:
            v = np.sort(v[:n])
            lo, hi = v[int(0.025 * (n - 1))], v[n - 1 - int(0.025 * (n - 1))]
            if hi > lo:  # (else nearly all are the same: a mark of a few stocks)
                lo, hi = lo - (hi - lo), hi + (hi - lo)
                for j in range(x.shape[1]):
                    if x[t, j] == x[t, j]:
                        x[t, j] = min(max(x[t, j], lo), hi)
        for j in range(x.shape[1]):
            if univ[t, j] and x[t, j] == x[t, j]:
                m += x[t, j]
        m /= max(n, 1)
        for j in range(x.shape[1]):
            if univ[t, j] and x[t, j] == x[t, j]:
                s += (x[t, j] - m) ** 2
        s = np.sqrt(s / max(n, 1))
        flat = not s > 1e-6 * abs(m) or n < FEW * members
        for j in range(x.shape[1]):
            if not there[t, j]:
                out[t, j] = np.nan
            elif flat or x[t, j] != x[t, j]:
                out[t, j] = 0.0
            else:
                out[t, j] = min(max((x[t, j] - m) / s, -clip), clip)


def standardize(ctx, x: np.ndarray) -> np.ndarray:
    """``x`` as an exposure: outliers brought in, mean 0 and deviation 1 over the universe, ended at 3,
    0 where it is missing. ``model`` does this to the exposures in ``own``."""
    return _in_universe(ctx, x)


def exposure(ctx, name: str) -> np.ndarray:
    """(T, N) standardised exposure ``name`` of ``EXPOSURES``: row t is known at both decisions of t."""
    if name not in EXPOSURES:
        raise KeyError(f"unknown exposure {name!r}; known: {', '.join(EXPOSURES)}")
    _, make, others = EXPOSURES[name]

    def f():
        c = ctx.view("close")
        x = exposure(ctx, "size") ** 3 if make is None else ops.delay(np.asarray(make(c)), 1)
        x = _in_universe(ctx, x)
        if not others:
            return x
        z = [exposure(ctx, o) for o in others]
        x = _regress(x, z, ctx.univ & np.isfinite(x), None, None, first=0).resid
        with np.errstate(invalid="ignore", divide="ignore"):
            sd = np.nanstd(np.where(ctx.univ, x, np.nan), axis=1, keepdims=True)
            return (x / np.where(sd > 0, sd, np.nan)).astype(np.float32)

    return _kept(ctx, f"x_{name}", f)


# sectors of the first two digits of the SIC code: first, last, sector
_SECTORS = ((1, 9, 1), (10, 12, 2), (13, 13, 3), (14, 14, 2), (15, 17, 4), (20, 21, 1), (22, 27, 5), (28, 28, 6),
            (29, 29, 3), (30, 34, 4), (35, 36, 7), (37, 37, 8), (38, 38, 6), (39, 39, 5), (40, 47, 9),
            (48, 48, 10), (49, 49, 11), (50, 59, 12), (60, 64, 13), (65, 69, 14), (70, 72, 15), (73, 73, 7),
            (75, 79, 15), (80, 80, 6), (81, 99, 15))  # fmt: skip


def industry(ctx, level: str = "sic2") -> np.ndarray | None:
    """(T, N) industry codes known at each session, -1 unknown: ``"sic2"`` (the evaluator's, about 65),
    ``"sic3"`` (about 200), ``"sector"`` (15 groups of sic2), ``"none"``: None."""
    if level == "none":
        return None
    if level == "sic2":
        return ctx.sic
    if level == "sector":
        of = np.full(101, -1, np.int16)
        for lo, hi, k in _SECTORS:
            of[lo : hi + 1] = k
        return of[ctx.sic]
    if level != "sic3":
        raise ValueError(f"unknown industries {level!r}: none, sector, sic2 or sic3")

    def f():
        from veyra import universe

        p = ctx.p
        u = universe.load().filter(pl.col("sic_code").str.len_chars() >= 3).join(
            pl.DataFrame({"security_id": list(p.ids), "i": range(p.N)}), on="security_id")  # fmt: skip
        u = u.with_columns(pl.col("sic_code").str.slice(0, 3).cast(pl.Float32, strict=False).alias("k")).sort(
            "effective_start")  # fmt: skip
        row = np.searchsorted(p.dates, u["effective_start"].to_numpy().astype(p.dates.dtype))
        x = np.full(p.ret.shape, np.nan, np.float32)
        ok = row < p.T
        x[row[ok], u["i"].to_numpy()[ok]] = u["k"].to_numpy()[ok]
        return np.nan_to_num(ops.ffill(x), nan=-1).astype(np.int16)

    return _kept(ctx, "sic3", f)


# --------------------------------------------------------------------------- the regression


class Fit(NamedTuple):
    """A daily regression: ``returns`` (T, K) per factor, ``industry`` (T, codes) the part of each industry
    (over the market's), ``resid`` (T, N) what is left, ``r2`` (T,) the share explained, weighted."""

    returns: np.ndarray
    industry: np.ndarray
    resid: np.ndarray
    r2: np.ndarray


@njit(parallel=True, cache=True, error_model="numpy")
def _rows(y, X, est, group, w, clip, market, B, G, R, r2):
    """One weighted least-squares fit per row: ``y`` (T, N) on ``X`` (T, K, N) and the groups, over
    ``est``; residuals for all with a ``y`` and exposures. ``B`` (T, 1 + K), the market first."""
    T, N = y.shape
    K, C = X.shape[1], G.shape[1]
    for t in prange(T):
        B[t], G[t], R[t], r2[t] = 0.0, 0.0, np.nan, np.nan
        idx = np.empty(N, dtype=np.int64)
        n = 0
        for i in range(N):
            if est[t, i] and y[t, i] == y[t, i] and w[t, i] > 0:
                ok = True
                for k in range(K):
                    ok &= X[t, k, i] == X[t, k, i]
                if ok:
                    idx[n] = i
                    n += 1
        count = np.zeros(C + 1)
        for a in range(n):
            if group[t, idx[a]] >= 0:
                count[group[t, idx[a]]] += 1
        # the group of each; small and unknown ones are one group, number C
        g = np.empty(N, dtype=np.int64)
        for i in range(N):
            g[i] = group[t, i] if group[t, i] >= 0 and count[group[t, i]] >= SMALL else C
        used = 0
        for c in range(C):
            used += count[c] >= SMALL
            if count[c] < SMALL:
                count[c] = 0
        count[C] = n - count[:C].sum()
        few = n < 2 * (K + 1) + used
        if few:  # the market alone
            g[:] = C
            count[:] = 0
            count[C] = n
        elif count[C] < SMALL:  # too few for a factor of their own: they take no part
            left = 0
            for a in range(n):
                if g[idx[a]] < C:
                    idx[left] = idx[a]
                    left += 1
            n, count[C] = left, 0
        Z = np.empty((K + 1, n))
        W, sw = np.empty(n), 0.0
        for a in range(n):
            i = idx[a]
            W[a] = w[t, i]
            sw += W[a]
            Z[0, a] = min(max(y[t, i], -clip), clip)
            for k in range(K):
                Z[k + 1, a] = X[t, k, i]
        b = np.zeros(K)
        m = np.zeros((K + 1, C + 1))  # the groups' means
        const = market and n >= 10
        if const:
            s = np.zeros(C + 1)
            for a in range(n):
                s[g[idx[a]]] += W[a]
                for q in range(K + 1):
                    m[q, g[idx[a]]] += W[a] * Z[q, a]
            for c in range(C + 1):
                if s[c] > 0:
                    m[:, c] /= s[c]
        if K and not few:
            A, v = np.zeros((K, K)), np.zeros(K)
            for a in range(n):
                c = g[idx[a]]
                for q in range(K):
                    d = W[a] * (Z[q + 1, a] - m[q + 1, c])
                    v[q] += d * (Z[0, a] - m[0, c])
                    for r in range(q + 1):
                        A[q, r] += d * (Z[r + 1, a] - m[r + 1, c])
            _solve(A, v, b)
        # what the exposures leave of each group's mean; the market is the weighted mean of it
        part, mkt = np.zeros(C + 1), 0.0
        if const:
            for c in range(C + 1):
                part[c] = m[0, c]
                for q in range(K):
                    part[c] -= b[q] * m[q + 1, c]
            for a in range(n):
                mkt += W[a] * part[g[idx[a]]]
            mkt /= sw
            if count[C] == 0:
                part[C] = mkt
        B[t, 0] = mkt
        B[t, 1:] = b
        for c in range(C):
            G[t, c] = part[c] - mkt if count[c] > 0 else 0.0
        for i in range(N):
            e = y[t, i] - part[g[i]]
            for k in range(K):
                e -= b[k] * X[t, k, i]
            R[t, i] = e
        if n >= 10 and not few:
            ym, sse, sst = 0.0, 0.0, 0.0
            for a in range(n):
                ym += W[a] * Z[0, a]
            ym = ym / sw if market else 0.0
            for a in range(n):
                e = Z[0, a] - part[g[idx[a]]]
                for k in range(K):
                    e -= b[k] * Z[k + 1, a]
                sse += W[a] * e * e
                sst += W[a] * (Z[0, a] - ym) ** 2
            r2[t] = 1 - sse / sst if sst > 0 else np.nan


@njit(cache=True, error_model="numpy")
def _solve(A, v, b):
    """``A b = v`` by Cholesky; an exposure that the earlier ones give already gets 0."""
    K = len(v)
    dead = np.zeros(K, dtype=np.bool_)
    for q in range(K):
        top = A[q, q]
        for r in range(q + 1):
            if r < q and dead[r]:
                A[q, r] = 0.0
                continue
            d = A[q, r]
            for a in range(r):
                d -= A[q, a] * A[r, a]
            if r < q:
                A[q, r] = d / A[r, r]
            elif not d > 1e-8 * top:
                dead[q] = True
                A[q, q] = 1.0
            else:
                A[q, q] = np.sqrt(d)
        if dead[q]:
            A[q, :q] = 0.0
            b[q] = 0.0
            continue
        d = v[q]
        for a in range(q):
            d -= A[q, a] * b[a]
        b[q] = d / A[q, q]
    for q in range(K - 1, -1, -1):
        if dead[q]:
            b[q] = 0.0
            continue
        d = b[q]
        for a in range(q + 1, K):
            if not dead[a]:
                d -= A[a, q] * b[a]
        b[q] = d / A[q, q]


def _regress(y, X, est, group, weight, first: int = START, clip: float = np.inf, market: bool = True) -> Fit:
    """``_rows`` in blocks of sessions. ``X``: a list of (T, N) arrays, or a function of (first, last row)
    that gives the block (rows, K, N)."""
    T, N = y.shape
    C = 0 if group is None else int(max(group.max(), 0)) + 1
    get = X if callable(X) else partial(_stack, list(X))
    K = get(0, 1).shape[1]
    B, G = np.full((T, K + 1), np.nan), np.zeros((T, C), dtype=np.float32)
    R, r2 = np.full((T, N), np.nan, dtype=np.float32), np.full(T, np.nan)
    for lo in range(first, T, BLOCK):
        s = slice(lo, min(lo + BLOCK, T))
        n = s.stop - lo
        v = np.array(y[s], dtype=np.float64)
        v[~np.isfinite(v)] = np.nan
        g = np.full((n, N), -1, np.int64) if group is None else np.array(group[s], dtype=np.int64)
        w = np.ones((n, N)) if weight is None else np.array(weight(s) if callable(weight) else weight[s], np.float64)
        _run(_rows, v, get(lo, s.stop), np.ascontiguousarray(est[s]), g, w, clip, market, B[s], G[s], R[s], r2[s])
    return Fit(B, G, R, r2)


def _stack(X: list, lo: int, hi: int) -> np.ndarray:
    shape = (hi - lo, 0, 0)
    return np.stack([np.asarray(x[lo:hi], np.float32) for x in X], axis=1) if X else np.empty(shape, np.float32)


# --------------------------------------------------------------------------- models


class Model:
    """Exposures with their factor returns. Made by ``model``, ``pca`` and ``timeseries``."""

    def __init__(self, ctx, key: str | None, names: Sequence[str], X, group=None, weight=None,
                 market: bool = True, day=None, now=None):  # fmt: skip
        self.ctx, self.key, self.names = ctx, key, ("market", *names)
        self._X, self.group, self._weight, self._market = X, group, weight, market
        self._given = day, now  # what it explains, when that is not the return

    def _keep(self, name: str, make: Callable, parts: int = 0, at: bool = False):
        """Arrays of this model: on disk for a named one, else held by this object."""
        name = f"{name}_{self.ctx.at}" if at else name
        if self.key and name in KEPT:
            return _kept(self.ctx, f"{self.key}_{name}", make, parts)
        held = self.__dict__.setdefault("_held", {})
        if name not in held:
            held[name] = _read_only(make())
        return held[name]

    def _fitted(self, y: np.ndarray, est: np.ndarray, clip: float) -> Fit:
        return _regress(y, self._X, est, self.group, self._weight, clip=clip, market=self._market)

    # ---- the whole session
    def _day(self) -> Fit:
        def make():
            p, (day, _) = self.ctx.p, self._given
            if day is not None:
                return self._fitted(day, p.primary, np.inf)
            y = np.where(p.suspect, np.nan, p.ret)
            return self._fitted(y, p.primary, LIMIT)

        return Fit(*self._keep("day", make, 4))

    @property
    def day_returns(self) -> np.ndarray:
        """(T, K) what each factor of ``names`` earned on session t, per deviation of the exposure. The
        first is the market: the weighted mean of what the other factors leave."""
        return self._day().returns

    @property
    def day_industry(self) -> np.ndarray:
        """(T, codes) what each industry earned on session t over the market, 0 without one; column c is
        the industry with code c of ``group``."""
        return self._day().industry

    @property
    def day_resid(self) -> np.ndarray:
        """(T, N) return of session t without the factors."""
        return self._day().resid

    @property
    def day_r2(self) -> np.ndarray:
        """(T,) share of the (weighted) variance across stocks that the factors explain on session t."""
        return self._day().r2

    # ---- at the decision
    def _now(self) -> Fit:
        def make():
            c, now = self.ctx, self._given[1]
            if self._given[0] is not None:
                if now is None:
                    raise ValueError("this model explains a series of yours: give `now`, its part of today")
                return self._fitted(now, c.p.primary, np.inf)
            early = c.at == "open"
            y = np.asarray(c.snap("r_0925") if early else c.r_now)
            fit = self._fitted(y, c.p.primary, LIMIT)
            if early:  # no trade before 09:25: nothing is known of it
                quiet = ~np.isfinite(y) & np.isfinite(np.asarray(c.r_now))
                quiet[:START] = False
                fit.resid[quiet] = 0.0
            return fit

        return Fit(*self._keep("now", make, 4, at=True))

    @property
    def resid_now(self) -> np.ndarray:
        """(T, N) the residual of today's return up to the decision."""
        return self._now().resid

    @property
    def returns_now(self) -> np.ndarray:
        """(T, K) what the factors earned today up to the decision."""
        return self._now().returns

    def residual(self, k: int, skip: int = 0) -> np.ndarray:
        """(T, N) sum of the residuals of the last ``k`` sessions, today's part up to the decision being
        the last of them; ``skip``: without the last ``skip`` of these. At least two thirds of the
        whole sessions must be there. ``residual(252, skip=21)`` is a year but its last month."""
        whole = k - max(skip, 1)
        out = np.zeros(self.ctx.p.ret.shape, np.float32)
        if whole > 0:
            out = ops.delay(ops.ts_sum(self.day_resid, whole, -(-2 * whole // 3)), max(skip, 1))
        return out if skip else out + self.resid_now

    def s_score(self, window: int = 60) -> tuple[np.ndarray, np.ndarray]:
        """(s, half-life) of the sum of residuals as a mean-reverting process, fitted on the last
        ``window`` whole sessions: ``s_score(day, now, window)`` of this module."""
        return s_score(self.day_resid, self.resid_now, window)

    def specific_risk(self, halflife: float = 63) -> np.ndarray:
        """(T, N) daily volatility of the residual known at the decision, recent days counting more;
        NaN with less than 20 sessions of the last 63."""

        def make():
            x = np.square(self.day_resid, dtype=np.float64)
            there = np.isfinite(x)
            num, n = _recent(np.where(there, x, 0), halflife), _recent(there.astype(np.float64), halflife)
            last = ops.ts_sum(there.astype(np.float32), 63, 1) >= 20
            with np.errstate(invalid="ignore", divide="ignore"):
                v = np.where(last & (num > 0), np.sqrt(num / n), np.nan)
            return ops.delay(v, 1).astype(np.float32)

        return self._keep(f"risk{halflife:g}", make)

    def covariance(self, halflife: float = 126) -> np.ndarray:
        """(T, K, K) daily covariance of the factor returns known at the decision (industries apart)."""
        f = self.day_returns
        there = np.isfinite(f).all(axis=1)
        f = np.where(there[:, None], f, 0)
        K = f.shape[1]
        x = _recent((f[:, :, None] * f[:, None, :]).reshape(len(f), -1), halflife)
        n = _recent(there[:, None].astype(np.float64), halflife)
        x = np.where(np.cumsum(there)[:, None] >= 2 * K, x / np.maximum(n, 1e-9), np.nan)
        return _read_only(ops.delay(x, 1).reshape(len(f), K, K).astype(np.float32))

    def predict(self, g: np.ndarray, industry: np.ndarray | None = None) -> np.ndarray:
        """(T, N) exposures of row t times ``g[t]`` (T, K), expected returns of the factors in ``names``
        (``industry`` the same for ``day_industry``), known at the decision. Factor momentum::

            m.predict(ops.delay(ops.ts_mean(m.day_returns, 126), 1))"""
        p = self.ctx.p
        out = np.full(p.ret.shape, np.nan, np.float32)
        g = np.nan_to_num(np.asarray(g, np.float64))
        for lo in range(START, p.T, BLOCK):
            s = slice(lo, min(lo + BLOCK, p.T))
            X = self._X(s.start, s.stop) if callable(self._X) else _stack(self._X, s.start, s.stop)
            out[s] = g[s, :1]
            if X.shape[1]:
                out[s] += np.einsum("tkn,tk->tn", X, g[s, 1:], optimize=True)
        if industry is not None and self.group is not None:
            c = np.asarray(self.group)
            add = np.take_along_axis(np.nan_to_num(np.asarray(industry)), np.maximum(c, 0).astype(np.int64), axis=1)
            out += np.where(c >= 0, add, 0).astype(np.float32)
        return out

    def fit(self, x: np.ndarray) -> Fit:
        """The same regression of any other array on the exposures of its row: ``fit(score).resid`` is a
        score without the factors. Row t of the result is known when row t of ``x`` is."""
        return self._fitted(x, self.ctx.p.primary, np.inf)


def _recent(x: np.ndarray, halflife: float) -> np.ndarray:
    """Running sum down the rows, each day back counting less, over 8 half-lives or 3 years: what is
    older has no weight at all (an idea looks back 4 years at most)."""
    a, w = 0.5 ** (1 / halflife), min(int(8 * halflife), 756)
    out, s = np.empty(x.shape), np.zeros(x.shape[1])
    for t in range(len(x)):
        s = a * s + x[t]
        if t >= w:
            s = s - a**w * x[t - w]
        out[t] = s
    return out


def _weights(ctx, weights: str):
    if weights == "equal":
        return None
    if weights != "sqrtcap":
        raise ValueError(f"unknown weights {weights!r}: sqrtcap or equal")
    return _kept(ctx, "sqrtcap", lambda: np.exp(ops.delay(_log_cap(ctx.view("close")), 1) / 2))


def model(ctx, exposures: str | Sequence[str] = "barra", own: Mapping[str, np.ndarray] | None = None,
          industry: str | np.ndarray | None = None, weights: str = "sqrtcap",
          day: np.ndarray | None = None, now: np.ndarray | None = None) -> Model:  # fmt: skip
    """A cross-sectional model.

    - ``exposures``: a name of ``SETS`` or a list of names of ``EXPOSURES`` (``[]``: none);
    - ``own``: {name: (T, N) array} exposures of yours, row t known at the decision of t, raw (they are
      standardised here);
    - ``industry``: ``"none"``, ``"sector"``, ``"sic2"`` or ``"sic3"`` (default: the set's, else
      ``"sic2"``), or a (T, N) array of integer codes of yours from 0 to 999, -1 unknown;
    - ``weights``: ``"sqrtcap"`` or ``"equal"``;
    - ``day``, ``now``: explain this (T, N) daily series instead of returns (overnight returns, the log of
      volume): ``day`` is the whole session t, ``now`` its part known at the decision of t."""
    if isinstance(exposures, str):
        if exposures not in SETS:
            raise KeyError(f"unknown set {exposures!r}; known: {', '.join(SETS)}, or a list of exposures")
        names, default = SETS[exposures]
    else:
        names, default = tuple(exposures), "sic2"
    industry = default if industry is None else industry
    own = dict(own or {})
    if twice := set(own) & set(names):
        raise ValueError(f"{', '.join(twice)}: a name of its own for each exposure")
    X = [exposure(ctx, n) for n in names] + [_read_only(_in_universe(ctx, x)) for x in own.values()]
    if isinstance(industry, str):
        group = _industry(ctx, industry)
    else:
        group = np.asarray(industry).astype(np.int16)
        if group.max() >= GROUPS:
            raise ValueError(f"codes of industries must be below {GROUPS}")
    named = next((k for k, s in SETS.items() if isinstance(industry, str) and s == (tuple(names), industry)), None)
    key = f"m_{named}" if named and not own and day is None and weights == "sqrtcap" else None
    return Model(ctx, key, (*names, *own), X, group, _weights(ctx, weights), day=day, now=now)


_industry = industry  # (``model`` has an argument of this name)


def pca(ctx, k: int = 15, window: int = 252, every: int = 21, day: np.ndarray | None = None,
        now: np.ndarray | None = None) -> Model:  # fmt: skip
    """Statistical factors: the ``k`` largest principal components of the standardised returns of the
    last ``window`` sessions, found again every ``every`` sessions. What comes after is explained with
    the loadings known before, by a regression across stocks each day, weighted by one over the
    variance. Without a market factor of its own: the first component is close to it.

    ``day``, ``now``: another daily series instead of the return (see ``model``), for example the
    residuals of another model: ``pca(ctx, 5, day=m.day_resid, now=m.resid_now)``."""
    p = ctx.p
    key = "pca" if day is None and (k, window, every) == (15, 252, 21) else None
    y = p.ret if day is None else day

    def find():
        """Loadings (refits, K, N), and the variance of each stock over each window."""
        from scipy.linalg import eigh

        rows = range(START, p.T, every)
        L = np.full((len(rows), k, p.N), np.nan, np.float32)
        V = np.full((len(rows), p.N), np.nan, np.float32)
        for a, t in enumerate(rows):
            x = np.array(y[max(t - window, 0) : t], dtype=np.float64)
            bad = ~np.isfinite(x)
            if day is None:
                bad |= np.asarray(p.suspect[max(t - window, 0) : t])
                x = np.clip(x, -LIMIT, LIMIT)
            x[bad] = np.nan
            n = (~bad).sum(axis=0)
            full = n >= 0.8 * window
            if (full & p.primary[t]).sum() < 2 * k:
                continue
            x = x[:, full]
            x -= np.nanmean(x, axis=0)
            sd = np.nanstd(x, axis=0)
            ok = sd > 1e-6
            x = np.nan_to_num(x[:, ok] / sd[ok])
            col = np.flatnonzero(full)[ok]
            inside = x[:, p.primary[t, col]]
            W = len(x)
            _, U = eigh(inside @ inside.T, subset_by_index=(W - k, W - 1))
            U = U[:, ::-1]
            b = (U.T @ x) / np.sqrt(W)  # correlation of each stock with each component
            b *= np.where(b[:, p.primary[t, col]].sum(axis=1) < 0, -1, 1)[:, None]
            L[a][:, col] = b * sd[ok]
            V[a, col] = np.square(sd[ok])
        return L, V

    m = Model(ctx, key, [f"pc{j + 1}" for j in range(k)], None, market=False, day=day, now=now)
    L, V = m._keep("loadings", find, 2)
    at = lambda lo, hi: np.maximum((np.arange(lo, hi) - START) // every, 0)  # noqa: E731
    m._X = lambda lo, hi: L[at(lo, hi)]
    m._weight = lambda s: 1 / V[at(s.start, s.stop)]
    return m


@njit(parallel=True, cache=True, error_model="numpy")
def _betas(y, S, window, least, out):
    """Rolling least squares of each column of ``y`` (N, T) on ``S`` (T, J) and a constant, over the
    ``window`` rows before t; ``out`` (N, J, T)."""
    N, T = y.shape
    J = S.shape[1]
    for i in prange(N):
        out[i] = np.nan
        A = np.zeros((J + 1, J + 2))  # sums of products of (1, S) with (1, S, y)
        n = 0
        for t in range(T):
            if n >= least:
                M, v, b = np.empty((J, J)), np.empty(J), np.empty(J)
                for q in range(J):
                    v[q] = A[q + 1, J + 1] - A[0, q + 1] * A[0, J + 1] / n
                    for r in range(J):
                        M[q, r] = A[q + 1, r + 1] - A[0, q + 1] * A[0, r + 1] / n
                _solve(M, v, b)
                out[i, :, t] = b
            for u, sign in ((t, 1), (t - window, -1)):
                if u < 0 or not np.isfinite(y[i, u]):
                    continue
                ok = True
                for q in range(J):
                    ok &= np.isfinite(S[u, q])
                if ok:
                    n += sign
                    for q in range(J + 1):
                        a = 1.0 if q == 0 else S[u, q - 1]
                        for r in range(q, J + 1):
                            A[q, r] += sign * a * (1.0 if r == 0 else S[u, r - 1])
                        A[q, J + 1] += sign * a * y[i, u]
                    for q in range(J + 1):
                        for r in range(q):
                            A[q, r] = A[r, q]


def betas(ctx, series: np.ndarray, window: int = 252) -> np.ndarray:
    """(J, T, N) sensitivity of each stock's daily return to ``series`` (T, J) (or (T,)), all at once by
    least squares over the ``window`` sessions before t (at least half of them): known at the decision
    of t. Row t of ``series`` is the whole session t: a market, an ETF, the change of a yield or of a
    price. As exposures: ``model(ctx, "core", own={"oil": factors.betas(ctx, oil)[0]})``."""
    p, S = ctx.p, np.asarray(series, np.float64).reshape(len(series), -1)
    y = np.where(p.suspect, np.nan, np.clip(p.ret, -LIMIT, LIMIT)).astype(np.float64)
    out = np.empty((p.N, S.shape[1], p.T), np.float32)
    _run(_betas, np.ascontiguousarray(y.T), S, window, window // 2, out)
    return out.transpose(1, 2, 0)


class _Observed(Model):
    """A model whose factor returns are given: the residual is the return less betas times them."""

    def _fitted(self, y, est, clip, now=False):
        f = np.asarray(self._series[now], np.float64)
        f = np.column_stack([np.zeros(len(f)), f])
        bad = ~np.isfinite(f).all(axis=1)
        resid = (y - self.predict(f)).astype(np.float32)
        resid[bad] = np.nan
        with np.errstate(invalid="ignore"):
            v = [np.nanvar(np.where(est, np.clip(a, -clip, clip), np.nan), axis=1) for a in (resid, y)]
            r2 = 1 - v[0] / v[1]
        return Fit(f, np.zeros((len(f), 0), np.float32), resid, r2)

    def _now(self):
        held = self.__dict__.setdefault("_held", {})
        name = f"now_{self.ctx.at}"
        if name not in held:
            c = self.ctx
            y = np.asarray(c.snap("r_0925") if c.at == "open" else c.r_now)
            fit = self._fitted(y, c.p.primary, LIMIT, now=True)
            if c.at == "open":
                fit.resid[~np.isfinite(y) & np.isfinite(np.asarray(c.r_now))] = 0.0
            held[name] = Fit(*map(_read_only, fit))
        return held[name]

    def fit(self, x):
        raise TypeError("a model of time series explains returns only")


def timeseries(ctx, day: np.ndarray, now: np.ndarray, window: int = 252) -> Model:
    """Factors whose returns are known series, such as ETFs: each stock's ``betas`` to them over
    ``window`` sessions, and the residual is its return less the betas times what the series did.
    ``day`` (T, J): their returns of session t, ``now``: the part of today up to the decision."""
    day, now = (np.asarray(x, np.float64).reshape(ctx.p.T, -1) for x in (day, now))
    X = [_read_only(b) for b in betas(ctx, day, window)]
    m = _Observed(ctx, None, [f"s{j + 1}" for j in range(len(X))], X, market=False)
    m._series = day, now
    return m


def etf_returns(ctx, tickers: Sequence[str]) -> tuple[np.ndarray, np.ndarray]:
    """(day, now) returns of ETFs, (T, J) each: ``day`` of session t as a whole, ``now`` from the close of
    t-1 to the decision of t. SPY, QQQ, IWM, the sector funds (XLK ...) and about 20 more have both;
    before 09:25 the less traded ones are often missing (NaN)."""
    from veyra.research import closing, opening, snapshot

    at, known = ctx.at, snapshot.etf_ids()
    if unknown := [t for t in tickers if t not in known]:
        raise KeyError(f"no minute data of {', '.join(unknown)}; known: {', '.join(known)}")
    source, name = (opening, "r_0925") if at == "open" else (closing, "r_1545")
    got = source.etf_series(ctx.p, {t: known[t] for t in tickers})
    return tuple(np.column_stack([got[t][k] for t in tickers]) for k in ("ret", name))


# --------------------------------------------------------------------------- mean reversion


@njit(parallel=True, cache=True, error_model="numpy")
def _ou(x, now, window, least, s, life):
    """Columns as rows: ``x``, ``now``, ``s``, ``life`` are (N, T)."""
    N, T = x.shape
    for i in prange(N):
        s[i], life[i] = np.nan, np.nan
        for t in range(window, T):
            if now[i, t] != now[i, t]:
                continue
            n, c = 0, 0.0
            sa = sb = saa = sab = sbb = 0.0  # a: the sum before a day, b: after it
            for u in range(t - window, t):
                a = c
                if x[i, u] == x[i, u]:
                    c += x[i, u]
                    n += 1
                sa += a
                sb += c
                saa += a * a
                sab += a * c
                sbb += c * c
            if n < least:
                continue
            va, cab, vb = saa - sa * sa / window, sab - sa * sb / window, sbb - sb * sb / window
            if not va > 0:
                continue
            b = cab / va
            if not 0 < b < 0.9999:  # (a half-life of 30 years is none)
                continue
            mean = (sb - b * sa) / window / (1 - b)
            noise = (vb - b * cab) / (window - 2)
            if not noise > 0:
                continue
            life[i, t] = np.log(0.5) / np.log(b)
            s[i, t] = (c + now[i, t] - mean) / np.sqrt(noise / (1 - b * b))


def s_score(day: np.ndarray, now: np.ndarray, window: int = 60) -> tuple[np.ndarray, np.ndarray]:
    """(s, half-life), both (T, N): the running sum of ``day`` over the ``window`` whole sessions before t is
    taken as a process that returns to a mean, X(u+1) = a + b X(u) + noise (Avellaneda and Lee 2010).
    ``s`` is the distance of the sum, with today's part ``now`` added, from that mean in units of its
    long-run deviation: positive is above it. ``half-life`` in sessions is the time a distance
    takes to halve. NaN where the sum does not return (b outside 0 to 1) or a fifth of the days is
    missing. ``day`` row t is the whole session t, ``now`` known at the decision; a model's residuals
    or any spread of yours."""
    N, T = day.shape[1], day.shape[0]
    s, life = np.empty((N, T), np.float32), np.empty((N, T), np.float32)
    x = [np.ascontiguousarray(np.asarray(a, np.float64).T) for a in (day, now)]
    _run(_ou, *x, window, int(np.ceil(0.8 * window)), s, life)
    return s.T, life.T


# --------------------------------------------------------------------------- kept on disk


def _read_only(x):
    if isinstance(x, np.ndarray):
        x.setflags(write=False)
    elif isinstance(x, tuple):
        for a in x:
            _read_only(a)
    return x


_CODE = tuple(f"veyra.research.{m}" for m in ("factors", "figures", "fund_ontime", "ops", "fast_ops"))


def _kept(ctx, name: str, make: Callable, parts: int = 0):
    """``make()``, an array or a tuple of ``parts`` arrays, read-only: from the disk when it was made before
    from the same panel, tables and code. What is made from a made-up panel stays in the context."""
    p = ctx.p
    if not figures.on_disk(p):
        return ctx.get(f"factors__{name}", lambda: _read_only(make()))
    folder = figures.folder(p, "factors", _CODE)
    files = [folder / f"{name}{f'.{k}' if parts else ''}.npy" for k in range(max(parts, 1))]
    if not all(f.exists() for f in files):
        got = make()
        for f, x in zip(files, got if parts else (got,), strict=True):
            figures.save(f, x)
        figures.prune(folder)
    got = [derived._map(f) for f in files]
    return tuple(got) if parts else got[0]


def build(ctx) -> None:
    """Make what ideas ask for first, so that none has to wait or write: the figures of the filings, all
    exposures, and the named sets with today's part for both auctions (about three minutes)."""
    figures.build(ctx.p)
    for name in EXPOSURES:
        exposure(ctx, name)
    for name in SETS:
        for at in ("close", "open"):
            m = model(ctx.view(at), name)
            m._day(), m._now(), m.specific_risk()
    for at in ("close", "open"):
        m = pca(ctx.view(at))
        m._day(), m._now(), m.specific_risk()
