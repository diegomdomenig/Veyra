"""Round-2 alphas from the px_risk catalogue (docs/alpha_research/ideas/px_risk.md).

PR3 ``ivol_term_structure``: a jump in a stock's idiosyncratic volatility above its own norm
marks a burst of disagreement and attention; with short-sale limits the optimists set the
price, and it drifts down as the burst fades. Report:
docs/alpha_research/reports/px_risk/PR3.md.

Timing (decision 1): every PR3 score uses full daily bars up to session t-1 only (the
catalogue's windows end at t-1), so nothing of session t, not even the 15:30 snapshot, is
read. Each raw panel below is built on rows <= s and the score is delayed one session.
"""

from __future__ import annotations

import numpy as np

from veyra.research import ops
from veyra.research.alphas.base import Ctx, alpha

FAMILY = "PX-R"
_BLOCK = 1000  # columns per block in the rolling regression (bounds memory)


# --------------------------------------------------------------------------- building blocks


def _r(p, c: Ctx) -> np.ndarray:
    """Total return with ``ret_suspect`` bars set to NaN."""
    return c.get("r2pr_r", lambda: np.where(p.suspect, np.nan, p.ret))


def _ind_loo(p, c: Ctx) -> np.ndarray:
    """Equal-weighted 2-digit-SIC return of the members, leaving the stock itself out; the
    market return where the group has fewer than 5 other members."""

    def f():
        r, sic, mem, m = _r(p, c), c.sic, p.member, c.mkt
        out = np.empty(r.shape)
        for t in range(r.shape[0]):
            ok = mem[t] & np.isfinite(r[t]) & (sic[t] >= 0)
            g = sic[t, ok].astype(np.int64)
            s = np.bincount(g, weights=r[t, ok], minlength=100)
            n = np.bincount(g, minlength=100).astype(np.float64)
            gi = np.clip(sic[t].astype(np.int64), 0, None)
            si, ni = s[gi], n[gi]
            own = ok  # own return is inside the group sum only for these
            si = np.where(own, si - np.nan_to_num(r[t]), si)
            ni = np.where(own, ni - 1, ni)
            with np.errstate(invalid="ignore", divide="ignore"):
                v = si / ni
            out[t] = np.where((sic[t] >= 0) & (ni >= 5), v, m[t])
        return out

    return c.get("r2pr_ind_loo", f)


def resid(p, c: Ctx) -> np.ndarray:
    """Out-of-sample residual return e_s = r_s - b m_s - c (I_s - m_s), with (b, c) from a
    no-intercept OLS over the 252 sessions ending at s-1 (at least 120 observations). Row s
    uses rows <= s only."""

    def f():
        r, ind, m = _r(p, c), _ind_loo(p, c), c.mkt
        out = np.full(r.shape, np.nan)
        x1 = np.broadcast_to(m[:, None], r.shape)
        for j0 in range(0, r.shape[1], _BLOCK):
            sl = slice(j0, j0 + _BLOCK)
            y, a = r[:, sl], x1[:, sl]
            b_ = ind[:, sl] - a
            ok = np.isfinite(y) & np.isfinite(b_)
            yv, av, bv = (np.where(ok, v, 0.0) for v in (y, a, b_))
            n = ops._rolling_sum(ok.astype(np.float64), 252)
            saa = ops._rolling_sum(av * av, 252)
            sbb = ops._rolling_sum(bv * bv, 252)
            sab = ops._rolling_sum(av * bv, 252)
            say = ops._rolling_sum(av * yv, 252)
            sby = ops._rolling_sum(bv * yv, 252)
            det = saa * sbb - sab * sab
            with np.errstate(invalid="ignore", divide="ignore"):
                cb = (sbb * say - sab * sby) / det
                cc = (saa * sby - sab * say) / det
            bad = (n < 120) | ~np.isfinite(cb) | ~np.isfinite(cc)
            cb[bad], cc[bad] = np.nan, np.nan
            cb, cc = ops.delay(cb, 1), ops.delay(cc, 1)  # fitted through s-1
            out[:, sl] = y - cb * a - cc * b_
        return out

    return c.get("r2pr_e", f)


def _mp(w: int) -> int:
    return int(np.ceil(0.7 * w))  # a window statistic needs 70% valid observations


def iv(p, c: Ctx, w: int, base: str = "e") -> np.ndarray:
    """Rolling idiosyncratic volatility over w sessions ending at row s (rows <= s)."""
    x = resid(p, c) if base == "e" else c.rel_lr
    if w not in (21, 252):  # cache only the windows several alphas share (memory)
        return ops.ts_std(x, w, _mp(w))
    return c.get(f"r2pr_iv_{base}_{w}", lambda: ops.ts_std(x, w, _mp(w)))


def _log_ratio(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    with np.errstate(divide="ignore", invalid="ignore"):
        r = np.log(a / b)
    return np.where(np.isfinite(r), r, np.nan)


def ratio(p, c: Ctx, s: int, l_: int, base: str = "e") -> np.ndarray:
    """R(S, L) = ln(iv_S / iv_L), iv_L over the L sessions before the S-window, ending at
    row s (rows <= s; delay it one session for a score)."""

    def f():
        return _log_ratio(iv(p, c, s, base), ops.delay(iv(p, c, l_, base), s))

    return c.get(f"r2pr_R_{base}_{s}_{l_}", f) if (s, l_, base) == (21, 252, "e") else f()


def _mad_ratio(p, c: Ctx, s: int, l_: int) -> np.ndarray:
    """Like ``ratio`` with the mean absolute residual in place of the standard deviation:
    less weight on a single huge day (jumps, and the bad split-day returns of the audit)."""
    a = np.abs(resid(p, c))
    return _log_ratio(ops.ts_mean(a, s, _mp(s)), ops.delay(ops.ts_mean(a, l_, _mp(l_)), s))


def _har_surprise(p, c: Ctx) -> np.ndarray:
    """ln iv_21[s] minus its pooled HAR forecast from ln iv_5, ln iv_21, ln iv_126 at s-21.
    The coefficients come from a pooled OLS (primary members, with intercept) over every
    target known when the forecast is made (targets at rows <= s-21), an expanding window
    from the start of the panel. Row s uses rows <= s."""
    with np.errstate(divide="ignore"):
        y = np.log(iv(p, c, 21))
        xs = [ops.delay(np.log(iv(p, c, w)), 21) for w in (5, 21, 126)]
    T, N = y.shape

    def row(t):
        return np.column_stack([np.ones(N), *(x[t] for x in xs)])

    xtx = np.zeros((T, 4, 4))
    xty = np.zeros((T, 4))
    for t in range(T):
        A = row(t)
        ok = p.primary[t] & np.isfinite(y[t]) & np.isfinite(A).all(axis=1)
        if ok.sum() < 30:
            continue
        xtx[t] = A[ok].T @ A[ok]
        xty[t] = A[ok].T @ y[t, ok]
    cxx, cxy = np.cumsum(xtx, 0), np.cumsum(xty, 0)
    out = np.full(y.shape, np.nan)
    for t in range(21, T):
        k = t - 21  # targets known at the forecast date
        if cxx[k, 0, 0] < 5000:
            continue
        coef = np.linalg.solve(cxx[k] + 1e-9 * np.eye(4), cxy[k])
        out[t] = y[t] - row(t) @ coef
    return np.where(np.isfinite(out), out, np.nan)


def _cs_resid(y: np.ndarray, xs: list[np.ndarray], mask: np.ndarray) -> np.ndarray:
    """Per session, y minus its OLS fit (with intercept) on ``xs`` over ``mask``."""
    out = np.full(y.shape, np.nan)
    X = np.stack(xs, axis=-1)
    for t in range(y.shape[0]):
        ok = mask[t] & np.isfinite(y[t]) & np.isfinite(X[t]).all(axis=-1)
        if ok.sum() < 30:
            continue
        A = np.column_stack([np.ones(ok.sum()), X[t, ok]])
        b, *_ = np.linalg.lstsq(A, y[t, ok], rcond=None)
        out[t, ok] = y[t, ok] - A @ b
    return out


# --------------------------------------------------------------------------- PR3


def _pr3(name: str, desc: str, horizon: str = "1-4w", **kw):
    return alpha(f"r2_pr3_ivol_term_structure{name}", FAMILY, "PR3", desc, horizon=horizon, **kw)


def _ratio_alpha(s: int, l_: int, base: str = "e"):
    def fn(p, c):
        return ops.delay(-ratio(p, c, s, l_, base), 1)

    return fn


_pr3("", "Minus ln(iv_21 / iv_252 before it): residual volatility against its own norm")(
    _ratio_alpha(21, 252)
)
_pr3("__s5_l63", "Minus ln(iv_5 / iv_63 before it): a short volatility burst", horizon="1w")(
    _ratio_alpha(5, 63)
)
_pr3("__s10_l126", "Minus ln(iv_10 / iv_126 before it)")(_ratio_alpha(10, 126))
_pr3("__s63_l252", "Minus ln(iv_63 / iv_252 before it): a slow rise", horizon="1-3m")(
    _ratio_alpha(63, 252)
)
_pr3("__rel", "As the main one on industry-relative log returns (the old ivol's basis)")(
    _ratio_alpha(21, 252, "rel")
)


@_pr3("__up", "Minus max(R(21, 252), 0): only a volatility rise is penalised")
def pr3_up(p, c):
    return ops.delay(-np.maximum(ratio(p, c, 21, 252), 0.0), 1)


@_pr3("__mad", "Minus ln of the ratio of mean absolute residuals (21 vs 252 before it)")
def pr3_mad(p, c):
    return ops.delay(-_mad_ratio(p, c, 21, 252), 1)


@_pr3("__har", "Minus ln iv_21 above its pooled HAR forecast made 21 sessions earlier")
def pr3_har(p, c):
    return ops.delay(-_har_surprise(p, c), 1)


def _cum_e(p, c, s: int) -> np.ndarray:
    return ops.ts_sum(resid(p, c), s, _mp(s))


@_pr3("__rise", "Main score, only where the 21-session residual return is positive")
def pr3_rise(p, c):
    raw = np.where(_cum_e(p, c, 21) > 0, -ratio(p, c, 21, 252), np.nan)
    return ops.delay(raw, 1)


@_pr3("__fall", "Main score, only where the 21-session residual return is zero or negative")
def pr3_fall(p, c):
    raw = np.where(_cum_e(p, c, 21) <= 0, -ratio(p, c, 21, 252), np.nan)
    return ops.delay(raw, 1)


@_pr3("__xrev", "Main score after removing the 5- and 21-session returns, cross-sectionally")
def pr3_xrev(p, c):
    lr = np.log1p(_r(p, c))
    xs = [ops.ts_sum(lr, 5, 4), ops.ts_sum(lr, 21, 15)]
    return ops.delay(_cs_resid(-ratio(p, c, 21, 252), xs, p.primary), 1)


@_pr3(
    "__rise_xrev",
    "The rise score after removing the 5- and 21-session returns among the rising names",
)
def pr3_rise_xrev(p, c):
    lr = np.log1p(_r(p, c))
    xs = [ops.ts_sum(lr, 5, 4), ops.ts_sum(lr, 21, 15)]
    rise = _cum_e(p, c, 21) > 0
    raw = _cs_resid(-ratio(p, c, 21, 252), xs, p.primary & rise)
    return ops.delay(np.where(rise, raw, np.nan), 1)
