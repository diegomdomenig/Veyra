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
# HAR fit: the targets of the last 504 sessions known at the forecast. With the inputs of a
# target (iv_126 at 21 sessions before it, on residuals of a 252-session fit) the score at row
# t reads 504 + 419 = 923 sessions back, within the 1,008 of decision 12.
HAR_WINDOW = 504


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

    # double precision: where the group is too small the value is the market return itself,
    # so ``resid`` sees I - m == 0 exactly (a float32 copy left rounding noise there, and the
    # two-factor fit then ran on that noise: huge residuals; precision check 2026-12-17)
    return c.get("r2pr_ind_loo", f, double=True)


def resid(p, c: Ctx, fit: int = 252) -> np.ndarray:
    """Out-of-sample residual return e_s = r_s - b m_s - c (I_s - m_s), with (b, c) from a
    no-intercept OLS over the ``fit`` sessions ending at s-1 (default 252, at least 120
    observations; a shorter fit needs the same share, 120 / 252 of it). Row s uses rows <= s
    only."""
    min_n = 120 if fit == 252 else int(np.ceil(fit * 120 / 252))

    def f():
        r, ind, m = _r(p, c), _ind_loo(p, c), c.mkt
        out = np.full(r.shape, np.nan)
        x1 = np.broadcast_to(m[:, None], r.shape)
        for j0 in range(0, r.shape[1], _BLOCK):
            sl = slice(j0, j0 + _BLOCK)
            # double precision before the products: the normal equations below difference
            # sums of squares (decision 12 keeps those in float64)
            y = np.asarray(r[:, sl], dtype=np.float64)
            a = np.asarray(x1[:, sl], dtype=np.float64)
            b_ = np.asarray(ind[:, sl], dtype=np.float64) - a
            ok = np.isfinite(y) & np.isfinite(b_)
            yv, av, bv = (np.where(ok, v, 0.0) for v in (y, a, b_))
            n = ops._rolling_sum(ok.astype(np.float64), fit)
            saa = ops._rolling_sum(av * av, fit)
            sbb = ops._rolling_sum(bv * bv, fit)
            sab = ops._rolling_sum(av * bv, fit)
            say = ops._rolling_sum(av * yv, fit)
            sby = ops._rolling_sum(bv * yv, fit)
            det = saa * sbb - sab * sab
            with np.errstate(invalid="ignore", divide="ignore"):
                cb = (sbb * say - sab * sby) / det
                cc = (saa * sby - sab * say) / det
            bad = (n < min_n) | ~np.isfinite(cb) | ~np.isfinite(cc)
            cb[bad], cc[bad] = np.nan, np.nan
            cb, cc = ops.delay(cb, 1), ops.delay(cc, 1)  # fitted through s-1
            out[:, sl] = y - cb * a - cc * b_
        return out

    return c.get("r2pr_e" if fit == 252 else f"r2pr_e_f{fit}", f)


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
    The coefficients come from a pooled OLS (primary members, with intercept) over the
    targets known when the forecast is made: rows s-21-``HAR_WINDOW``+1 .. s-21 (a rolling
    window; it was expanding from the panel's start, past the 4-year cap of decision 12). Row
    s uses rows <= s."""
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
        k = t - 21  # targets known at the forecast date: rows k - HAR_WINDOW + 1 .. k
        sxx, sxy = cxx[k].copy(), cxy[k].copy()
        if k >= HAR_WINDOW:
            sxx -= cxx[k - HAR_WINDOW]
            sxy -= cxy[k - HAR_WINDOW]
        if sxx[0, 0] < 5000:
            continue
        coef = np.linalg.solve(sxx + 1e-9 * np.eye(4), sxy)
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


# --------------------------------------------------------------------------- PR2
#
# PR2 ``lowrisk_short_leg_kink``: the low-risk anomaly comes from the most speculative names
# (top tail of idiosyncratic volatility, MAX and turnover), which are overpriced and hard to
# short; below the tail risk is priced flat. A linear volatility neutraliser removes the
# slope but should leave the kink. Report: docs/alpha_research/reports/px_risk/PR2.md.
#
# Timing: as PR3, every window ends at t-1 (bars up to t-1 only; nothing of session t is
# read). The raw panels (iv63, SMAX, turnover) are built on rows <= s and delayed one
# session; the percentiles are then taken among the universe of session t (known at its
# formation date). Market cap is taken one session before the dollar volume it divides.


def _pr2_iv63(p, c: Ctx) -> np.ndarray:
    return c.get("r2pr2_iv63", lambda: iv(p, c, 63))


def _pr2_smax(p, c: Ctx) -> np.ndarray:
    """SMAX: mean of the 5 largest returns in 21 sessions over the 63-session volatility of
    log returns (the old ``max5``), on returns with suspect bars removed."""

    def f():
        r = _r(p, c)
        with np.errstate(divide="ignore", invalid="ignore"):
            v = ops.ts_topk_mean(r, 21, 5) / ops.ts_std(np.log1p(r), 63, _mp(63))
        return np.where(np.isfinite(v), v, np.nan)

    return c.get("r2pr2_smax", f)


def _pr2_to63(p, c: Ctx) -> np.ndarray:
    """63-session mean turnover: dollar volume over the previous session's market cap
    (carried at most 70 sessions), capped at 0.5; NaN without a market cap."""

    def f():
        mc = ops.delay(ops.ffill(np.asarray(c.fund("mcap"), dtype=np.float64), 70), 1)
        with np.errstate(invalid="ignore", divide="ignore"):
            v = np.where(mc > 0, p.dv / mc, np.nan)
        v = np.where(np.isfinite(p.ret), np.clip(v, 0.0, 0.5), np.nan)
        return ops.ts_mean(v, 63, _mp(63))

    return c.get("r2pr2_to63", f)


def _pctl(x: np.ndarray, c: Ctx) -> np.ndarray:
    """Cross-sectional percentile in [0, 1] among the universe of the row."""
    return ops.cs_rank(x, c.univ) + 0.5


def _pr2_parts(p, c: Ctx) -> dict[str, np.ndarray]:
    """Percentiles at row t of iv63, SMAX and to63 measured through t-1, among the
    universe of t."""
    return {
        "iv": c.get("r2pr2_p_iv", lambda: _pctl(ops.delay(_pr2_iv63(p, c), 1), c)),
        "smax": c.get("r2pr2_p_smax", lambda: _pctl(ops.delay(_pr2_smax(p, c), 1), c)),
        "to": c.get("r2pr2_p_to", lambda: _pctl(ops.delay(_pr2_to63(p, c), 1), c)),
    }


def _hinge(pct: np.ndarray, k: float, low: bool = False) -> np.ndarray:
    """max(0, p - k) / (1 - k) (the top tail), or max(0, k - p) / k with ``low``; 0 where
    the percentile is unknown."""
    h = np.maximum(k - pct, 0.0) / k if low else np.maximum(pct - k, 0.0) / (1.0 - k)
    return np.nan_to_num(h)


def _pr2_kink(p, c: Ctx, k: float = 0.8, parts=("iv", "smax", "to"), how: str = "sum",
              low: bool = False) -> np.ndarray:  # fmt: skip
    """Minus the sum (or max) of the top-tail hinges of the chosen parts, minus its
    cross-sectional mean; with ``low``, plus the bottom-tail hinges (kink at 1 - k).
    NaN where iv63 is unknown. Row t uses bars through t-1 only (a score as it is)."""
    P = _pr2_parts(p, c)
    hs = [_hinge(P[x], 1.0 - k if low else k, low) for x in parts]
    s = np.maximum.reduce(hs) if how == "max" else np.sum(hs, axis=0)
    raw = s if low else -s
    raw = np.where(c.univ & np.isfinite(P["iv"]), raw, np.nan)
    with np.errstate(invalid="ignore"):
        import warnings

        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            mu = np.nanmean(raw, axis=1, keepdims=True)
    return raw - mu


def _pr2(name: str, desc: str, horizon: str = "1-3m", **kw):
    return alpha(f"r2_pr2_lowrisk_short_leg_kink{name}", FAMILY, "PR2", desc, horizon=horizon,
                 **kw)  # fmt: skip


@_pr2("", "Minus the top-quintile hinges of iv63, SMAX and turnover (kink at 0.8), summed")
def pr2_main(p, c):
    return _pr2_kink(p, c)


@_pr2("__z", "As the main one, z-scored instead of ranked: keeps the kink's shape",
      transform="z")  # fmt: skip
def pr2_z(p, c):
    return _pr2_kink(p, c)


@_pr2("__iv", "Only the iv63 hinge (kink at 0.8)")
def pr2_iv(p, c):
    return _pr2_kink(p, c, parts=("iv",))


@_pr2("__smax", "Only the SMAX hinge (kink at 0.8)")
def pr2_smax(p, c):
    return _pr2_kink(p, c, parts=("smax",))


@_pr2("__to", "Only the turnover hinge (kink at 0.8)")
def pr2_to(p, c):
    return _pr2_kink(p, c, parts=("to",))


@_pr2("__k70", "As the main one, kink at 0.7")
def pr2_k70(p, c):
    return _pr2_kink(p, c, k=0.7)


@_pr2("__k90", "As the main one, kink at 0.9")
def pr2_k90(p, c):
    return _pr2_kink(p, c, k=0.9)


@_pr2("__max", "Minus the largest of the three hinges (any one tail), kink at 0.8")
def pr2_max(p, c):
    return _pr2_kink(p, c, how="max")


@_pr2("__lin", "Control: minus the iv63 percentile, linear (no kink)")
def pr2_lin(p, c):
    return -_pr2_parts(p, c)["iv"]


@_pr2("__p4", "Smooth convex form: minus the iv63 percentile to the 4th, z-scored",
      transform="z")  # fmt: skip
def pr2_p4(p, c):
    return -(_pr2_parts(p, c)["iv"] ** 4)


@_pr2("__low", "Mirror: the bottom-quintile hinges (kink at 0.2), summed: long the safest")
def pr2_low(p, c):
    return _pr2_kink(p, c, low=True)


@_pr2("__xlin", "Main score after removing the linear percentiles of iv63, SMAX, turnover")
def pr2_xlin(p, c):
    P = _pr2_parts(p, c)
    return _cs_resid(_pr2_kink(p, c), [P["iv"], P["smax"], P["to"]], c.univ)


@_pr2("__xsty", "Main score, neutral also to residual volatility and turnover (liquidity)",
      neutral="industry+style:beta,vol,size,resvol,liquidity")  # fmt: skip
def pr2_xsty(p, c):
    return _pr2_kink(p, c)


@_pr2("__half_s", "Main score in the less liquid half only (ranks 1,001-2,000)", gated=True)
def pr2_half_s(p, c):
    small = ops.delay(c.liq_rank(63), 1) < 0
    return ops.gate(_pr2_kink(p, c), small, hold=5)


# PR2, second round: the first batch showed the SMAX tail carries the result and the
# turnover tail hurts (report, section 3).


def _pr2_smax_w(p, c: Ctx, w: int) -> np.ndarray:
    """Percentile at row t of SMAX over a w-session window (mean of the 5 largest returns
    over the 63-session volatility), measured through t-1, among the universe of t."""

    def f():
        r = _r(p, c)
        with np.errstate(divide="ignore", invalid="ignore"):
            v = ops.ts_topk_mean(r, w, 5) / ops.ts_std(np.log1p(r), 63, _mp(63))
        return _pctl(ops.delay(np.where(np.isfinite(v), v, np.nan), 1), c)

    return c.get(f"r2pr2_p_smax_{w}", f)


def _pr2_tail(pct: np.ndarray, c: Ctx, k: float = 0.8) -> np.ndarray:
    """Minus the top-tail hinge of one percentile panel, minus its cross-sectional mean."""
    raw = np.where(c.univ & np.isfinite(pct), -_hinge(pct, k), np.nan)
    with np.errstate(invalid="ignore"):
        import warnings

        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            return raw - np.nanmean(raw, axis=1, keepdims=True)


@_pr2("__ivsmax", "The iv63 and SMAX hinges summed (no turnover), kink at 0.8")
def pr2_ivsmax(p, c):
    return _pr2_kink(p, c, parts=("iv", "smax"))


@_pr2("__smax_k70", "Only the SMAX hinge, kink at 0.7")
def pr2_smax_k70(p, c):
    return _pr2_kink(p, c, k=0.7, parts=("smax",))


@_pr2("__smax_k90", "Only the SMAX hinge, kink at 0.9")
def pr2_smax_k90(p, c):
    return _pr2_kink(p, c, k=0.9, parts=("smax",))


@_pr2("__smax_lin", "Control: minus the SMAX percentile, linear (the old max5 as a rank)")
def pr2_smax_lin(p, c):
    return -_pr2_parts(p, c)["smax"]


@_pr2("__smax_xlin", "SMAX hinge after removing the linear SMAX percentile: convexity only")
def pr2_smax_xlin(p, c):
    P = _pr2_parts(p, c)
    return _cs_resid(_pr2_kink(p, c, parts=("smax",)), [P["smax"]], c.univ)


@_pr2("__smax_xrev", "SMAX hinge after removing the 5- and 21-session returns (through t-1)")
def pr2_smax_xrev(p, c):
    lr = np.log1p(_r(p, c))
    xs = [ops.delay(ops.ts_sum(lr, 5, 4), 1), ops.delay(ops.ts_sum(lr, 21, 15), 1)]
    return _cs_resid(_pr2_kink(p, c, parts=("smax",)), xs, c.univ)


@_pr2("__smax_w63", "SMAX hinge with the 5 largest returns over 63 sessions (slower lottery)")
def pr2_smax_w63(p, c):
    return _pr2_tail(_pr2_smax_w(p, c, 63), c)


@_pr2("__smax_half_s", "SMAX hinge in the less liquid half only", gated=True)
def pr2_smax_half_s(p, c):
    small = ops.delay(c.liq_rank(63), 1) < 0
    return ops.gate(_pr2_kink(p, c, parts=("smax",)), small, hold=5)


@_pr2("__smax_lowpx", "SMAX hinge among names priced below the universe median", gated=True)
def pr2_smax_lowpx(p, c):
    px = ops.delay(np.asarray(p.close, dtype=np.float64), 1)
    return ops.gate(_pr2_kink(p, c, parts=("smax",)), _pctl(px, c) < 0.5, hold=5)


@_pr2("__iv_xlin", "iv63 hinge after removing the linear iv63 percentile: convexity only")
def pr2_iv_xlin(p, c):
    P = _pr2_parts(p, c)
    return _cs_resid(_pr2_kink(p, c, parts=("iv",)), [P["iv"]], c.univ)


@_pr2(
    "__iv_xsty",
    "iv63 hinge, neutral also to residual volatility and turnover (liquidity)",
    neutral="industry+style:beta,vol,size,resvol,liquidity",
)
def pr2_iv_xsty(p, c):
    return _pr2_kink(p, c, parts=("iv",))


@_pr2(
    "__xrv",
    "Main score, neutral also to residual volatility (not turnover)",
    neutral="industry+style:beta,vol,size,resvol",
)
def pr2_xrv(p, c):
    return _pr2_kink(p, c)


@_pr2(
    "__xliq",
    "Main score, neutral also to turnover (liquidity), not residual volatility",
    neutral="industry+style:beta,vol,size,liquidity",
)
def pr2_xliq(p, c):
    return _pr2_kink(p, c)


@_pr2("__smax_low", "Mirror: the bottom SMAX hinge (kink at 0.2): long the least lottery-like")
def pr2_smax_low(p, c):
    return _pr2_kink(p, c, parts=("smax",), low=True)


@_pr2(
    "__smax_xsty",
    "SMAX hinge, neutral also to residual volatility and turnover (liquidity)",
    neutral="industry+style:beta,vol,size,resvol,liquidity",
)
def pr2_smax_xsty(p, c):
    return _pr2_kink(p, c, parts=("smax",))


def _pr2_rets(p, c: Ctx) -> list[np.ndarray]:
    """5- and 21-session log returns through t-1."""
    lr = np.log1p(_r(p, c))
    return [ops.delay(ops.ts_sum(lr, 5, 4), 1), ops.delay(ops.ts_sum(lr, 21, 15), 1)]


@_pr2("__rev21_ctrl", "Control: minus the 21-session return through t-1 (1-month reversal)")
def pr2_rev21_ctrl(p, c):
    return -_pr2_rets(p, c)[1]


@_pr2(
    "__xsty_xrev",
    "As __xsty, after removing the 5- and 21-session returns cross-sectionally",
    neutral="industry+style:beta,vol,size,resvol,liquidity",
)
def pr2_xsty_xrev(p, c):
    return _cs_resid(_pr2_kink(p, c), _pr2_rets(p, c), c.univ)


@_pr2(
    "__xsty_k70",
    "As __xsty with the kink at 0.7 (plateau check)",
    neutral="industry+style:beta,vol,size,resvol,liquidity",
)
def pr2_xsty_k70(p, c):
    return _pr2_kink(p, c, k=0.7)


@_pr2(
    "__xsty_k90",
    "As __xsty with the kink at 0.9 (plateau check)",
    neutral="industry+style:beta,vol,size,resvol,liquidity",
)
def pr2_xsty_k90(p, c):
    return _pr2_kink(p, c, k=0.9)


# --------------------------------------------------------------------------- PR17
#
# PR17 ``predicted_jump_premium``: a stock earns much of its return on a few jump days, mostly
# scheduled announcements, which recur about every 91 calendar days and can be found from the
# stock's own past prices and volume. Go long ahead of and through the predicted days. Report:
# docs/alpha_research/reports/px_risk/PR17.md.
#
# Timing: event days are found on full daily bars (row s uses rows <= s) and matched to the
# score with a lag of at least 82 calendar days, so nothing of session t is read. The
# catalogue states its window on the date d of the return earned; the harness earns row t's
# score on session t+1, so the window is applied to the date of the next session (the public
# trading calendar), not to the date of t.

_PR17_MIN_E = 182  # valid residuals over the past 260 sessions needed to score a name
# Look-back cap (decision 12). An event at session s reads back to s - 315 (the 63-session
# residual volatility through s-1, each residual from a 252-session fit). Events of quarter
# lags up to 8 (731 calendar days, about 505 sessions) fit in 1,008 sessions; the year-3 lag
# (q = 12: up to 1,095 calendar days, about 756 sessions) does not, so events matched at
# lags of _PR17_FAR_Q quarters or more are found on residuals of a _PR17_FAR_FIT-session fit
# (reaching s - 189): 756 + 189 = 945 sessions.
_PR17_FAR_Q = 12
_PR17_FAR_FIT = 126


def _pr17_med_at(dv: np.ndarray, rows: np.ndarray, cols: np.ndarray, w: int = 63) -> np.ndarray:
    """Median dollar volume over rows s-w ... s-1 of each (s, col), at least 70% valid; NaN
    otherwise. Computed only at the given cells (a rolling median of the whole panel is too
    slow)."""
    out = np.full(rows.shape, np.nan)
    k = np.arange(-w, 0)
    for i in range(0, rows.size, 500_000):
        r, cl = rows[i : i + 500_000], cols[i : i + 500_000]
        win = np.sort(dv[r[:, None] + k[None, :], cl[:, None]], axis=1)  # NaN last
        n = np.isfinite(win).sum(axis=1)
        lo, hi = np.clip((n - 1) // 2, 0, w - 1), np.clip(n // 2, 0, w - 1)
        j = np.arange(r.size)
        med = 0.5 * (win[j, lo] + win[j, hi])
        out[i : i + 500_000] = np.where(n >= _mp(w), med, np.nan)
    return out


def _pr17_iv63(p, c: Ctx, fit: int = 252) -> np.ndarray:
    """iv_63 of the residuals of a ``fit``-session fit (``_pr2_iv63`` for 252)."""
    if fit == 252:
        return _pr2_iv63(p, c)
    return c.get(f"r2pr17_iv63_f{fit}", lambda: ops.ts_std(resid(p, c, fit), 63, _mp(63)))


def _pr17_events(p, c: Ctx, kind: str = "pv", fit: int = 252) -> np.ndarray:
    """Event days (bool, row s from rows <= s). ``pv``: |e_s| > 3 iv_63 (ending at s-1) and
    dv_s > 2 x the median dv over s-63 ... s-1. ``vol``: dv_s > 3 x that median, no price
    condition. ``any``: either. ``fit``: the residuals' estimation window (``pv`` only)."""

    def f():
        if kind == "any":
            return _pr17_events(p, c, "pv", fit) | _pr17_events(p, c, "vol")
        dv = np.asarray(p.dv, dtype=np.float64)
        dv = np.where(dv > 0, dv, np.nan)
        if kind == "pv":
            e = resid(p, c, fit)
            sd = ops.delay(_pr17_iv63(p, c, fit), 1)
            with np.errstate(invalid="ignore"):
                cand, mult = np.abs(e) > 3.0 * sd, 2.0
        else:  # pre-filter dv > mean: exact unless the median is below a third of the mean
            with np.errstate(invalid="ignore"):
                cand, mult = dv > ops.delay(ops.ts_mean(dv, 63, _mp(63)), 1), 3.0
        cand[:63] = False
        rows, cols = np.nonzero(cand)
        med = _pr17_med_at(dv, rows, cols)
        ev = np.zeros(dv.shape, dtype=bool)
        with np.errstate(invalid="ignore"):
            ok = dv[rows, cols] > mult * med
        ev[rows[ok], cols[ok]] = True
        return ev

    return c.get(f"r2pr17_ev_{kind}" if fit == 252 or kind == "vol" else
                 f"r2pr17_ev_{kind}_f{fit}", f)  # fmt: skip


def _pr17_days(p) -> tuple[np.ndarray, np.ndarray, int]:
    """Calendar-day index of each session, of the session after it (the day whose return the
    score of the row earns), and the number of calendar days."""
    d = np.asarray(p.dates).astype("datetime64[D]").astype(np.int64)
    d = d - d[0]
    nxt = np.empty_like(d)
    nxt[:-1], nxt[-1] = d[1:], d[-1] + 1
    return d, nxt, int(nxt[-1]) + 1


def _pr17_cum(p, val: np.ndarray, dtype=np.int32) -> np.ndarray:
    """Cumulative sum over calendar days: row k = sum of ``val`` over sessions on calendar
    days < k (shape (D + 1, N))."""
    d, _, D = _pr17_days(p)
    cal = np.zeros((D + 1, val.shape[1]), dtype=dtype)
    cal[d + 1] = val
    np.cumsum(cal, axis=0, out=cal)
    return cal


def _pr17_match(p, c: Ctx, kind: str = "pv", a: int = -9, b: int = 3,
                qs=(1, 2, 3, 4), val: str | None = None):  # fmt: skip
    """For each row t and quarter q: did an event of ``kind`` fall on a calendar day x with
    a <= d' - (x + 91 q) <= b, d' the date of session t+1? Returns (h, s, n): h the share
    of quarters matched; with ``val`` ("e" signed residual, "z" |e| / iv_63) also the sum of
    that value and the count over the matched events of all quarters. Lags of
    ``_PR17_FAR_Q`` quarters or more match events found on a ``_PR17_FAR_FIT``-session
    residual fit (the look-back cap)."""

    def sums(fit: int):
        ev = _pr17_events(p, c, kind, fit)
        tag = "" if fit == 252 else f"_f{fit}"
        C = c.get(f"r2pr17_cum_{kind}{tag}", lambda: _pr17_cum(p, ev))
        if val is None:
            return ev, C, None

        def fv():
            e = resid(p, c, fit)
            if val == "e":
                x = e
            else:
                with np.errstate(invalid="ignore", divide="ignore"):
                    x = np.abs(e) / ops.delay(_pr17_iv63(p, c, fit), 1)
            # double precision: a whole-history running sum, differenced over windows of
            # two weeks (in float32 it lost about 1e-5 of the window's value)
            return _pr17_cum(p, np.where(ev, np.nan_to_num(x), 0.0).astype(np.float64),
                             np.float64)  # fmt: skip

        return ev, C, c.get(f"r2pr17_cumv_{kind}_{val}{tag}", fv)

    _, nxt, D = _pr17_days(p)
    shape = (p.T, p.N)
    h = np.zeros(shape, dtype=np.float64)
    s = np.zeros(shape, dtype=np.float64) if val is not None else None
    n = np.zeros(shape, dtype=np.float64) if val is not None else None
    for q in qs:
        _, C, V = sums(_PR17_FAR_FIT if q >= _PR17_FAR_Q else 252)
        lo = np.clip(nxt - 91 * q - b, 0, D)
        hi = np.clip(nxt - 91 * q - a + 1, 0, D)
        cnt = C[hi] - C[lo]
        h += cnt > 0
        if V is not None:
            s += V[hi] - V[lo]
            n += cnt
    return h / len(qs), s, n


def _pr17_hist(p, c: Ctx) -> np.ndarray:
    """Enough residual history to have found events: valid e on at least 182 of the past
    260 sessions (through t-1)."""
    return c.get(
        "r2pr17_hist",
        lambda: (
            ops.delay(ops.ts_sum(np.isfinite(resid(p, c)).astype(np.float64), 260, 1), 1)
            >= _PR17_MIN_E
        ),
    )


def _pr17_score(p, c: Ctx, raw: np.ndarray) -> np.ndarray:
    """``raw`` among names with enough history, NaN elsewhere, minus its cross-sectional
    mean over the universe."""
    raw = np.where(c.univ & _pr17_hist(p, c), raw, np.nan)
    import warnings

    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        return raw - np.nanmean(raw, axis=1, keepdims=True)


def _pr17_p(p, c: Ctx, thr: float = 0.5, **kw) -> np.ndarray:
    """The catalogue score: P (share of quarters matched) where P >= thr, else 0."""
    h, _, _ = _pr17_match(p, c, **kw)
    return _pr17_score(p, c, np.where(h >= thr, h, 0.0))


def _pr17(name: str, desc: str, horizon: str = "days", **kw):
    return alpha(f"r2_pr17_predicted_jump_premium{name}", FAMILY, "PR17", desc,
                 horizon=horizon, **kw)  # fmt: skip


@_pr17("", "P (quarters 1-4 with a past event 91q days back, window -9..+3) if >= 0.5, else 0")
def pr17_main(p, c):
    return _pr17_p(p, c)


@_pr17("__runup", "As the main one, window -9..-1: the run-up only, out before the day")
def pr17_runup(p, c):
    return _pr17_p(p, c, a=-9, b=-1)


@_pr17("__day", "As the main one, window -2..+2: around the predicted day only")
def pr17_day(p, c):
    return _pr17_p(p, c, a=-2, b=2)


@_pr17("__vol", "As the main one on volume-only events (dv > 3 x its 63-session median)")
def pr17_vol(p, c):
    return _pr17_p(p, c, kind="vol")


@_pr17("__q8", "As the main one over quarters 1-8 (P >= 0.5)")
def pr17_q8(p, c):
    return _pr17_p(p, c, qs=tuple(range(1, 9)))


@_pr17("__annual", "Any event 364 or 728 days back (same weekday, tighter timing), -9..+3")
def pr17_annual(p, c):
    return _pr17_p(p, c, qs=(4, 8), thr=0.5)


@_pr17("__signed", "Main score times the sign of the mean residual on the matched past events")
def pr17_signed(p, c):
    h, s, n = _pr17_match(p, c, val="e")
    return _pr17_score(p, c, np.where(h >= 0.5, h * np.sign(s), 0.0))


@_pr17("__mag", "Main score times the mean |e| / iv_63 of the matched past events")
def pr17_mag(p, c):
    h, s, n = _pr17_match(p, c, val="z")
    with np.errstate(invalid="ignore", divide="ignore"):
        m = np.where(n > 0, s / n, 0.0)
    return _pr17_score(p, c, np.where(h >= 0.5, h * m, 0.0))


@_pr17("__mag_in", "Among predicted-event names only: the mean |e| / iv_63 of matched events",
       gated=True)  # fmt: skip
def pr17_mag_in(p, c):
    h, s, n = _pr17_match(p, c, val="z")
    with np.errstate(invalid="ignore", divide="ignore"):
        m = np.where(n > 0, s / n, np.nan)
    return ops.gate(_pr17_score(p, c, m), h >= 0.5)


@_pr17("__half_s", "Main score in the less liquid half only (ranks 1,001-2,000)", gated=True)
def pr17_half_s(p, c):
    small = ops.delay(c.liq_rank(63), 1) < 0
    return ops.gate(_pr17_p(p, c), small, hold=5)


# PR17, second round: the event study (report, section 3) found the return on the matched
# release days themselves, a loss on the days after, and only 6% of the main window's days
# being releases. These aim at a tighter clock and an exit once the event has happened.


def _pr17_done(p, c: Ctx, kind: str = "pv", k: int = 10) -> np.ndarray:
    """The event looks done: an event of ``kind`` in the last k sessions (full bars through
    t-1), or an overnight gap into t (r_on of t, known at the open) above 3 standard
    deviations of the stock's r_on over the 63 sessions through t-1."""
    ev = ops.delay(_pr17_events(p, c, kind).astype(np.float64), 1)
    recent = ops.ts_sum(np.nan_to_num(ev), k, 1) > 0
    ron = np.asarray(p.r_on, dtype=np.float64)
    sd = ops.delay(ops.ts_std(ron, 63, _mp(63)), 1)
    with np.errstate(invalid="ignore"):
        gap = np.abs(ron) > 3.0 * sd
    return recent | gap


def _pr17_annual(p, c: Ctx, **kw) -> np.ndarray:
    kw.setdefault("qs", (4, 8))
    return _pr17_p(p, c, **kw)


@_pr17("__annual_vol", "As __annual on volume-only events (dv > 3 x its median)")
def pr17_annual_vol(p, c):
    return _pr17_annual(p, c, kind="vol")


@_pr17("__annual_any", "As __annual on price-volume or volume-only events")
def pr17_annual_any(p, c):
    return _pr17_annual(p, c, kind="any")


@_pr17("__annual_q4", "Any event 364 days back only (window -9..+3)")
def pr17_annual_q4(p, c):
    return _pr17_annual(p, c, qs=(4,), thr=1.0)


@_pr17(
    "__annual_q12",
    "Any event 364, 728 or 1,092 days back (window -9..+3); the 1,092-day "
    "events found on a 126-session residual fit (the 4-year cap)",
)
def pr17_annual_q12(p, c):
    return _pr17_annual(p, c, qs=(4, 8, 12), thr=1 / 3 - 1e-9)


@_pr17("__annual_w5", "As __annual with a tighter window, -5..+2")
def pr17_annual_w5(p, c):
    return _pr17_annual(p, c, a=-5, b=2)


@_pr17("__annual_w14", "As __annual with a wider window, -14..+3")
def pr17_annual_w14(p, c):
    return _pr17_annual(p, c, a=-14, b=3)


@_pr17("__annual_exit", "As __annual, 0 once the event looks done (recent event or a gap at t)")
def pr17_annual_exit(p, c):
    h, _, _ = _pr17_match(p, c, qs=(4, 8))
    return _pr17_score(p, c, np.where((h >= 0.5) & ~_pr17_done(p, c), h, 0.0))


@_pr17("__exit", "Main score, 0 once the event looks done (recent event or a gap at t)")
def pr17_exit(p, c):
    h, _, _ = _pr17_match(p, c)
    return _pr17_score(p, c, np.where((h >= 0.5) & ~_pr17_done(p, c), h, 0.0))


@_pr17("__annual_half_s", "__annual in the less liquid half only", gated=True)
def pr17_annual_half_s(p, c):
    small = ops.delay(c.liq_rank(63), 1) < 0
    return ops.gate(_pr17_annual(p, c), small, hold=5)


@_pr17("__neg_in", "Among predicted-event names only: minus the mean residual of the matched "
       "past events (the __signed result, mirrored)", gated=True)  # fmt: skip
def pr17_neg_in(p, c):
    h, s, n = _pr17_match(p, c, val="e")
    with np.errstate(invalid="ignore", divide="ignore"):
        m = np.where(n > 0, -s / n, np.nan)
    return ops.gate(_pr17_score(p, c, m), h >= 0.5)


# PR17, third round: the annual clock (52-week anniversaries) is the best reading; wider
# windows and more years helped. These combine them, test the run-up on this clock, and tilt
# towards names whose past matched events had negative residuals (the event study's split).


def _pr17_ann(p, c: Ctx, qs=(4, 8, 12), a: int = -14, b: int = 3, kind: str = "pv"):
    h, _, _ = _pr17_match(p, c, kind=kind, a=a, b=b, qs=qs)
    return _pr17_score(p, c, np.where(h > 0, 1.0, 0.0))


@_pr17(
    "__annual_q12_w14",
    "Any event 364, 728 or 1,092 days back, window -14..+3; the "
    "1,092-day events found on a 126-session residual fit (the 4-year cap)",
)
def pr17_annual_q12_w14(p, c):
    return _pr17_ann(p, c)


@_pr17("__annual_q12_w21", "As __annual_q12_w14 with window -21..+3 (plateau check)")
def pr17_annual_q12_w21(p, c):
    return _pr17_ann(p, c, a=-21)


@_pr17("__annual_q12_runup", "As __annual_q12_w14 with window -14..-1: the run-up only")
def pr17_annual_q12_runup(p, c):
    return _pr17_ann(p, c, b=-1)


@_pr17("__annual_q12_any", "As __annual_q12_w14 on price-volume or volume-only events")
def pr17_annual_q12_any(p, c):
    return _pr17_ann(p, c, kind="any")


@_pr17("__annual_q12_vs", "As __annual_q12_w14, sized by inverse volatility", scale="vol")
def pr17_annual_q12_vs(p, c):
    return _pr17_ann(p, c)


@_pr17("__annual_q12_neg", "As __annual_q12_w14, double weight where the matched past events "
       "had a negative mean residual")  # fmt: skip
def pr17_annual_q12_neg(p, c):
    h, s, n = _pr17_match(p, c, a=-14, b=3, qs=(4, 8, 12), val="e")
    raw = np.where(h > 0, np.where(s < 0, 2.0, 1.0), 0.0)
    return _pr17_score(p, c, raw)


# --------------------------------------------------------------------------- PR20
#
# PR20 ``semibeta_spread``: beta mixes four signed co-movements with the market. Falling with
# a falling market (βN) is the risk investors are paid for; rising when the market falls
# (βM⁻) is a hedge they pay for (Bollerslev, Patton & Quaedvlieg 2022). Long βN, short βM⁻,
# net of total beta. Report: docs/alpha_research/reports/px_risk/PR20.md.
#
# With x⁺ = max(x, 0), x⁻ = min(x, 0) over a W-window: βN = Σ r⁻m⁻ / Σ m², βP = Σ r⁺m⁺ / Σ m²,
# βM⁺ = −Σ r⁻m⁺ / Σ m², βM⁻ = −Σ r⁺m⁻ / Σ m², β = βN + βP − βM⁺ − βM⁻ = Σ r m / Σ m². Note that
# βN − βM⁻ = Σ r m⁻ / Σ m²: the catalogue's score is the (uncentred) down-market beta net of β.
#
# Timing: as PR3, every window ends at t-1 (bars up to t-1 only; nothing of session t is
# read). The semibetas are built on rows <= s and delayed one session; the cross-sectional
# steps then run among the universe of session t.

_PR20_KEYS = ("n", "p", "mp", "mm", "q")


def _pr20_mkt_piece(p, c: Ctx, field: str) -> np.ndarray:
    """Equal-weighted ``r_on`` or ``r_id`` of the members held at the previous close (as the
    library's market return is built), suspect bars left out; (T,) float64."""

    def f():
        x = np.asarray(getattr(p, field), dtype=np.float64)
        held = np.zeros_like(p.member)
        held[1:] = p.member[:-1]
        ok = held & np.isfinite(x) & ~p.suspect
        n = ok.sum(axis=1)
        s = np.where(ok, x, 0.0).sum(axis=1)
        return np.divide(s, n, out=np.full(p.T, np.nan), where=n > 0)

    return c.get(f"r2pr20_m_{field}", f)


def _pr20_inputs(p, c: Ctx, kind: str) -> list[tuple[np.ndarray, np.ndarray]]:
    """(stock return panel, market return series) pairs, one observation per session each;
    the semibetas pool every pair's observations.

    ``d``: daily total return and the market. ``h``: two observations a day, the overnight
    and the open-to-close log pieces of stock and market. ``w``: overlapping 5-session log
    returns (all 5 sessions valid), against non-synchronous trading. ``c``: daily, with the
    market set to 0 except on crash days (market return below minus its 63-session
    volatility through the day before), so βN − βM⁻ becomes the beta on crash days. ``dc``:
    daily, centred: stock and market returns minus their own 252-session means through the
    day before, so the signs split moves around the mean (an uncentred semibeta also carries
    the stock's mean return: a winner has more r⁺, a loser more r⁻)."""
    if kind == "d":
        return [(_r(p, c), c.mkt)]
    if kind == "dc":
        r, m = _r(p, c), c.mkt
        mu = ops.delay(ops.ts_mean(r, 252, _mp(252)), 1)
        mm = ops.delay(ops.ts_mean(m[:, None], 252, _mp(252)), 1)[:, 0]
        return [(r - mu, m - mm)]
    if kind == "c":
        m = c.mkt
        sd = np.full(m.shape, np.nan)
        ms = m[:, None]
        sd[1:] = ops.ts_std(ms, 63, _mp(63))[:-1, 0]  # through s-1
        with np.errstate(invalid="ignore"):
            crash = m < -sd
        return [(_r(p, c), np.where(crash, m, 0.0))]
    if kind == "h":
        out = []
        for f in ("r_on", "r_id"):
            y = np.where(p.suspect, np.nan, getattr(p, f))
            out.append((np.log1p(y), np.log1p(_pr20_mkt_piece(p, c, f))))
        return out
    if kind == "w":
        y = ops.ts_sum(np.log1p(_r(p, c)), 5, 5)
        lm = np.cumsum(np.log1p(c.mkt))
        x = np.full(lm.shape, np.nan)
        x[4] = lm[4]
        x[5:] = lm[5:] - lm[:-5]
        return [(y, x)]
    raise ValueError(kind)


def _pr20_semis_mc(p, c: Ctx, w: int = 252, stride: int = 21) -> dict[str, np.ndarray]:
    """As ``_pr20_semis`` on daily returns centred exactly on the window's own means (the
    stock's and the market's over the stock's valid sessions), computed every ``stride``
    rows (a monthly formation, as in the paper) and carried forward: row s holds the
    semibetas of the last formation row f <= s, over rows f-w+1 .. f."""
    r = _r(p, c)
    m = np.asarray(c.mkt, dtype=np.float64)
    T, N = r.shape
    out = {k: np.full((T, N), np.nan, dtype=c.float_dtype) for k in _PR20_KEYS}
    for f in range(w - 1, T, stride):
        Y = np.asarray(r[f - w + 1 : f + 1], dtype=np.float64)
        X = np.broadcast_to(m[f - w + 1 : f + 1, None], Y.shape)
        ok = np.isfinite(Y) & np.isfinite(X)
        n = ok.sum(axis=0)
        with np.errstate(invalid="ignore", divide="ignore"):
            y = np.where(ok, Y - np.where(ok, Y, 0.0).sum(axis=0) / n, 0.0)
            x = np.where(ok, X - np.where(ok, X, 0.0).sum(axis=0) / n, 0.0)
            yp, yn, xp, xn = (np.maximum(y, 0), np.minimum(y, 0), np.maximum(x, 0),
                              np.minimum(x, 0))  # fmt: skip
            xx, yy = (x * x).sum(axis=0), (y * y).sum(axis=0)
            vals = {
                "n": (yn * xn).sum(axis=0) / xx,
                "p": (yp * xp).sum(axis=0) / xx,
                "mp": -(yn * xp).sum(axis=0) / xx,
                "mm": -(yp * xn).sum(axis=0) / xx,
                "q": np.sqrt(xx / yy),
            }
        bad = (n < _mp(w)) | ~(xx > 0) | ~(yy > 0)
        for k, v in vals.items():
            out[k][f] = np.where(bad, np.nan, v)
    rows = np.arange(T)
    last = np.maximum.accumulate(
        np.where((rows >= w - 1) & ((rows - w + 1) % stride == 0), rows, -1)
    )
    for k in _PR20_KEYS:
        out[k] = np.where((last >= 0)[:, None], out[k][np.clip(last, 0, None)], np.nan).astype(
            c.float_dtype
        )
    return out


def _pr20_semis(p, c: Ctx, kind: str = "d", w: int = 252) -> dict[str, np.ndarray]:
    """The four semibetas over the w sessions ending at row s (rows <= s), float32 panels:
    ``n`` βN, ``p`` βP, ``mp`` βM⁺, ``mm`` βM⁻ (both mixed ones positive numbers), and ``q`` =
    sqrt(Σ m² / Σ r²), which turns a semibeta into a semicorrelation. NaN unless 70% of the
    window's sessions are valid. ``mc``: see ``_pr20_semis_mc``."""
    if kind in ("mc", "mc5"):  # monthly or weekly (every 5 sessions) formation
        stride = 21 if kind == "mc" else 5
        return c.get(f"r2pr20_semis_{kind}_{w}", lambda: _pr20_semis_mc(p, c, w, stride))

    def f():
        pairs = _pr20_inputs(p, c, kind)
        T, N = p.T, p.N
        out = {k: np.full((T, N), np.nan, dtype=c.float_dtype) for k in _PR20_KEYS}
        for j0 in range(0, N, _BLOCK):
            sl = slice(j0, j0 + _BLOCK)
            acc = dict.fromkeys(("nn", "pp", "np", "pn", "xx", "yy", "cnt"), 0.0)
            for y, x in pairs:
                yb = np.asarray(y[:, sl], dtype=np.float64)
                xb = np.broadcast_to(np.asarray(x, dtype=np.float64)[:, None], yb.shape)
                ok = np.isfinite(yb) & np.isfinite(xb)
                yv, xv = np.where(ok, yb, 0.0), np.where(ok, xb, 0.0)
                yp, yn = np.maximum(yv, 0.0), np.minimum(yv, 0.0)
                xp, xn = np.maximum(xv, 0.0), np.minimum(xv, 0.0)
                acc["nn"] = acc["nn"] + ops._rolling_sum(yn * xn, w)
                acc["pp"] = acc["pp"] + ops._rolling_sum(yp * xp, w)
                acc["np"] = acc["np"] + ops._rolling_sum(yn * xp, w)
                acc["pn"] = acc["pn"] + ops._rolling_sum(yp * xn, w)
                acc["xx"] = acc["xx"] + ops._rolling_sum(xv * xv, w)
                acc["yy"] = acc["yy"] + ops._rolling_sum(yv * yv, w)
                acc["cnt"] = acc["cnt"] + ops._rolling_sum(ok.astype(np.float64), w)
            xx = acc["xx"]
            bad = (acc["cnt"] / len(pairs) < _mp(w)) | ~(xx > 0) | ~(acc["yy"] > 0)
            with np.errstate(invalid="ignore", divide="ignore"):
                vals = {
                    "n": acc["nn"] / xx,
                    "p": acc["pp"] / xx,
                    "mp": -acc["np"] / xx,
                    "mm": -acc["pn"] / xx,
                    "q": np.sqrt(xx / acc["yy"]),
                }
            for k, v in vals.items():
                v[bad] = np.nan
                out[k][:, sl] = v
        return out

    return c.get(f"r2pr20_semis_{kind}_{w}", f)


def _pr20_lag(p, c: Ctx, kind: str = "d", w: int = 252, skip: int = 0) -> dict[str, np.ndarray]:
    """The semibetas at row t measured through t-1 (through t-1-``skip``: the latest
    ``skip`` sessions left out), with ``b`` the total beta."""
    S = _pr20_semis(p, c, kind, w)
    L = {k: ops.delay(S[k], 1 + skip) for k in _PR20_KEYS}
    L["b"] = L["n"] + L["p"] - L["mp"] - L["mm"]
    return L


def _pr20_perp(y: np.ndarray, xs: list[np.ndarray], c: Ctx) -> np.ndarray:
    """y minus its cross-sectional OLS fit (with intercept) on ``xs`` among the universe of
    the row, all inputs winsorised at the 1st and 99th percentiles first."""
    m = c.univ
    xs = [ops.cs_winsorize(x, 0.01, m) for x in xs]
    return ops.cs_neutralize(ops.cs_winsorize(y, 0.01, m), xs, m)


def _pr20_spread(p, c: Ctx, kind: str = "d", w: int = 252, beta_kind: str | None = None,
                 skip: int = 0):  # fmt: skip
    """(βN − βM⁻) ⟂ β; β from ``beta_kind`` (default the same inputs)."""
    L = _pr20_lag(p, c, kind, w, skip)
    b = L["b"] if beta_kind is None else _pr20_lag(p, c, beta_kind, w, skip)["b"]
    return _pr20_perp(L["n"] - L["mm"], [b], c)


def _pr20_rets(p, c: Ctx, w: int = 252) -> list[np.ndarray]:
    """Log returns over the w and the 21 sessions through t-1."""
    lr = np.log1p(_r(p, c))
    return [ops.delay(ops.ts_sum(lr, w, _mp(w)), 1), ops.delay(ops.ts_sum(lr, 21, 15), 1)]


def _pr20(name: str, desc: str, horizon: str = "3-12m", **kw):
    return alpha(f"r2_pr20_semibeta_spread{name}", FAMILY, "PR20", desc, horizon=horizon, **kw)


@_pr20("", "(βN − βM⁻) ⟂ β over 252 sessions of daily returns: crash beta minus hedge beta")
def pr20_main(p, c):
    return _pr20_spread(p, c)


@_pr20("__w126", "As the main one over 126 sessions")
def pr20_w126(p, c):
    return _pr20_spread(p, c, w=126)


@_pr20("__w504", "As the main one over 504 sessions")
def pr20_w504(p, c):
    return _pr20_spread(p, c, w=504)


@_pr20("__n", "βN ⟂ β alone (252 sessions): the concordant down-market beta")
def pr20_n(p, c):
    L = _pr20_lag(p, c)
    return _pr20_perp(L["n"], [L["b"]], c)


@_pr20("__mm", "Minus βM⁻ ⟂ β alone (252 sessions): short the names that rise in sell-offs")
def pr20_mm(p, c):
    L = _pr20_lag(p, c)
    return _pr20_perp(-L["mm"], [L["b"]], c)


@_pr20("__blend", "Rank of βN ⟂ β plus rank of −βM⁻ ⟂ β: the two legs weighted equally")
def pr20_blend(p, c):
    L = _pr20_lag(p, c)
    return c.rank(_pr20_perp(L["n"], [L["b"]], c)) + c.rank(_pr20_perp(-L["mm"], [L["b"]], c))


@_pr20("__n_xall", "βN net of βP, βM⁺ and βM⁻ (cross-sectional OLS): βN's own part")
def pr20_n_xall(p, c):
    L = _pr20_lag(p, c)
    return _pr20_perp(L["n"], [L["p"], L["mp"], L["mm"]], c)


@_pr20("__mm_xall", "Minus βM⁻ net of βN, βP and βM⁺ (cross-sectional OLS): the hedge's own part")
def pr20_mm_xall(p, c):
    L = _pr20_lag(p, c)
    return _pr20_perp(-L["mm"], [L["n"], L["p"], L["mp"]], c)


@_pr20("__halfday", "As the main one on two observations a day (overnight and open-to-close)")
def pr20_halfday(p, c):
    return _pr20_spread(p, c, kind="h")


@_pr20("__wk", "As the main one on overlapping 5-session returns over 504 sessions")
def pr20_wk(p, c):
    return _pr20_spread(p, c, kind="w", w=504)


@_pr20("__corr", "Semicorrelations: (ρN − ρM⁻) ⟂ ρ over 252 sessions (no volatility scale)")
def pr20_corr(p, c):
    L = _pr20_lag(p, c)
    q = ops.delay(_pr20_semis(p, c)["q"], 1)
    return _pr20_perp((L["n"] - L["mm"]) * q, [L["b"] * q], c)


@_pr20("__crash", "Beta on crash days (market below minus its 63-session vol) ⟂ β, 252 sessions")
def pr20_crash(p, c):
    return _pr20_spread(p, c, kind="c", beta_kind="d")


@_pr20("__half_l", "Main score in the more liquid half only (ranks 1-1,000)", gated=True)
def pr20_half_l(p, c):
    big = ops.delay(c.liq_rank(63), 1) >= 0
    return ops.gate(_pr20_spread(p, c), big, hold=5)


# PR20, second round: the first batch had a negative IC and a P&L that was half 5-day
# reversal (beta 0.50) and short momentum (beta -0.41), with nothing left after both. Two
# mechanical channels: an uncentred semibeta carries the stock's mean return (winners have
# more r⁺, losers more r⁻), and the latest sessions of the window put each day's own move
# into the score (a reversal signal). These remove each channel in turn.


@_pr20("__c", "As the main one on centred returns (stock and market minus 252-session means)")
def pr20_c(p, c):
    return _pr20_spread(p, c, kind="dc")


@_pr20("__c_w126", "As __c over 126 sessions")
def pr20_c_w126(p, c):
    return _pr20_spread(p, c, kind="dc", w=126)


@_pr20("__c_w504", "As __c over 504 sessions")
def pr20_c_w504(p, c):
    return _pr20_spread(p, c, kind="dc", w=504)


@_pr20("__c_n", "βN ⟂ β alone on centred returns (252 sessions)")
def pr20_c_n(p, c):
    L = _pr20_lag(p, c, "dc")
    return _pr20_perp(L["n"], [L["b"]], c)


@_pr20("__c_mm", "Minus βM⁻ ⟂ β alone on centred returns (252 sessions)")
def pr20_c_mm(p, c):
    L = _pr20_lag(p, c, "dc")
    return _pr20_perp(-L["mm"], [L["b"]], c)


@_pr20("__c_blend", "Rank of βN ⟂ β plus rank of −βM⁻ ⟂ β, centred returns")
def pr20_c_blend(p, c):
    L = _pr20_lag(p, c, "dc")
    return c.rank(_pr20_perp(L["n"], [L["b"]], c)) + c.rank(_pr20_perp(-L["mm"], [L["b"]], c))


@_pr20("__skip21", "As the main one with the semibetas through t-22 (latest 21 sessions out)")
def pr20_skip21(p, c):
    return _pr20_spread(p, c, skip=21)


@_pr20("__c_skip21", "As __c with the semibetas through t-22 (latest 21 sessions out)")
def pr20_c_skip21(p, c):
    return _pr20_spread(p, c, kind="dc", skip=21)


@_pr20("__xret", "Main score ⟂ [β, 252- and 21-session returns] (cross-sectional OLS)")
def pr20_xret(p, c):
    L = _pr20_lag(p, c)
    return _pr20_perp(L["n"] - L["mm"], [L["b"], *_pr20_rets(p, c)], c)


@_pr20("__c_xret", "As __c, ⟂ [β, 252- and 21-session returns] (cross-sectional OLS)")
def pr20_c_xret(p, c):
    L = _pr20_lag(p, c, "dc")
    return _pr20_perp(L["n"] - L["mm"], [L["b"], *_pr20_rets(p, c)], c)


@_pr20("__mm_xret", "Minus βM⁻ ⟂ [β, 252- and 21-session returns]: the hedge leg, no momentum")
def pr20_mm_xret(p, c):
    L = _pr20_lag(p, c)
    return _pr20_perp(-L["mm"], [L["b"], *_pr20_rets(p, c)], c)


# PR20, third round: centring on a trailing 252-session mean (``dc``) removed the momentum
# loading but brought in long-term reversal (the centre reaches into the year before the
# window), and the mixed semibeta βM⁻ is mostly idiosyncratic volatility (styled P&L
# correlation with the resvol factor -0.54). These centre each window exactly on its own
# means, at a monthly formation (the paper's design), and scale out volatility with
# semicorrelations.


def _pr20_rho(L: dict[str, np.ndarray], k: str) -> np.ndarray:
    """Semicorrelation: the semibeta ``k`` (or ``b``) times sqrt(Σ m² / Σ r²)."""
    return L[k] * L["q"]


@_pr20("__mc", "(βN − βM⁻) ⟂ β, exact window centring, monthly formation (252 sessions)")
def pr20_mc(p, c):
    return _pr20_spread(p, c, kind="mc")


@_pr20("__mc_xret", "As __mc, ⟂ [β, 252- and 21-session returns] (cross-sectional OLS)")
def pr20_mc_xret(p, c):
    L = _pr20_lag(p, c, "mc")
    return _pr20_perp(L["n"] - L["mm"], [L["b"], *_pr20_rets(p, c)], c)


@_pr20("__mc_n", "βN ⟂ β, exact window centring, monthly formation")
def pr20_mc_n(p, c):
    L = _pr20_lag(p, c, "mc")
    return _pr20_perp(L["n"], [L["b"]], c)


@_pr20("__mc_mm", "Minus βM⁻ ⟂ β, exact window centring, monthly formation")
def pr20_mc_mm(p, c):
    L = _pr20_lag(p, c, "mc")
    return _pr20_perp(-L["mm"], [L["b"]], c)


@_pr20("__mc_corr", "Semicorrelations (ρN − ρM⁻) ⟂ ρ, exact centring, monthly formation")
def pr20_mc_corr(p, c):
    L = _pr20_lag(p, c, "mc")
    return _pr20_perp(_pr20_rho(L, "n") - _pr20_rho(L, "mm"), [_pr20_rho(L, "b")], c)


@_pr20("__mc_corr_n", "ρN ⟂ ρ (semicorrelation), exact centring, monthly formation")
def pr20_mc_corr_n(p, c):
    L = _pr20_lag(p, c, "mc")
    return _pr20_perp(_pr20_rho(L, "n"), [_pr20_rho(L, "b")], c)


@_pr20("__mc_corr_mm", "Minus ρM⁻ ⟂ ρ (semicorrelation), exact centring, monthly formation")
def pr20_mc_corr_mm(p, c):
    L = _pr20_lag(p, c, "mc")
    return _pr20_perp(-_pr20_rho(L, "mm"), [_pr20_rho(L, "b")], c)


@_pr20("__mc_asym", "(βN − βP) ⟂ β: falling with the market more than rising with it (mc)")
def pr20_mc_asym(p, c):
    L = _pr20_lag(p, c, "mc")
    return _pr20_perp(L["n"] - L["p"], [L["b"]], c)


@_pr20(
    "__mc_mm_xrv",
    "As __mc_mm, neutral also to residual volatility (resvol)",
    neutral="industry+style:beta,vol,size,resvol",
)
def pr20_mc_mm_xrv(p, c):
    L = _pr20_lag(p, c, "mc")
    return _pr20_perp(-L["mm"], [L["b"]], c)


@_pr20("__c_xret_w126", "As __c_xret over 126 sessions (plateau check)")
def pr20_c_xret_w126(p, c):
    L = _pr20_lag(p, c, "dc", 126)
    return _pr20_perp(L["n"] - L["mm"], [L["b"], *_pr20_rets(p, c, 126)], c)


@_pr20("__c_xret_w504", "As __c_xret over 504 sessions (plateau check)")
def pr20_c_xret_w504(p, c):
    L = _pr20_lag(p, c, "dc", 504)
    return _pr20_perp(L["n"] - L["mm"], [L["b"], *_pr20_rets(p, c, 504)], c)


@_pr20("__mc_xret_half_l", "__mc_xret in the more liquid half only (ranks 1-1,000)", gated=True)
def pr20_mc_xret_half_l(p, c):
    big = ops.delay(c.liq_rank(63), 1) >= 0
    L = _pr20_lag(p, c, "mc")
    return ops.gate(_pr20_perp(L["n"] - L["mm"], [L["b"], *_pr20_rets(p, c)], c), big, hold=5)


@_pr20("__rev21_ctrl", "Control: minus the 21-session return through t-1 (1-month reversal)")
def pr20_rev21_ctrl(p, c):
    return -_pr20_rets(p, c)[1]


# PR20, fourth round: with exact centring and the volatility scale removed (semicorrelations),
# βN turned thesis-consistent (IC t 2.4 styled) and the hedge leg −ρM⁻ came out clean of the
# styles and of momentum/reversal (residual Sharpe 0.64). The spread carries momentum and
# long-term-reversal loadings; these remove the returns, check the windows and the formation.


def _pr20_corr_parts(p, c: Ctx, kind: str = "mc", w: int = 252) -> dict[str, np.ndarray]:
    L = _pr20_lag(p, c, kind, w)
    return {k: _pr20_rho(L, k) for k in ("n", "p", "mp", "mm", "b")}


@_pr20("__mc_corr_xret", "As __mc_corr, ⟂ [ρ, 252- and 21-session returns] (cross-sectional)")
def pr20_mc_corr_xret(p, c):
    R = _pr20_corr_parts(p, c)
    return _pr20_perp(R["n"] - R["mm"], [R["b"], *_pr20_rets(p, c)], c)


@_pr20("__mc_corr_n_xret", "ρN ⟂ [ρ, 252- and 21-session returns], exact centring, monthly")
def pr20_mc_corr_n_xret(p, c):
    R = _pr20_corr_parts(p, c)
    return _pr20_perp(R["n"], [R["b"], *_pr20_rets(p, c)], c)


@_pr20("__mc_corr_blend", "Rank of ρN ⟂ ρ plus rank of −ρM⁻ ⟂ ρ (exact centring, monthly)")
def pr20_mc_corr_blend(p, c):
    R = _pr20_corr_parts(p, c)
    return c.rank(_pr20_perp(R["n"], [R["b"]], c)) + c.rank(_pr20_perp(-R["mm"], [R["b"]], c))


@_pr20("__mc_corr_w126", "As __mc_corr over 126 sessions")
def pr20_mc_corr_w126(p, c):
    R = _pr20_corr_parts(p, c, w=126)
    return _pr20_perp(R["n"] - R["mm"], [R["b"]], c)


@_pr20("__mc_corr_w504", "As __mc_corr over 504 sessions")
def pr20_mc_corr_w504(p, c):
    R = _pr20_corr_parts(p, c, w=504)
    return _pr20_perp(R["n"] - R["mm"], [R["b"]], c)


@_pr20("__mc_corr_mm_w126", "As __mc_corr_mm over 126 sessions")
def pr20_mc_corr_mm_w126(p, c):
    R = _pr20_corr_parts(p, c, w=126)
    return _pr20_perp(-R["mm"], [R["b"]], c)


@_pr20("__mc_corr_mm_w504", "As __mc_corr_mm over 504 sessions")
def pr20_mc_corr_mm_w504(p, c):
    R = _pr20_corr_parts(p, c, w=504)
    return _pr20_perp(-R["mm"], [R["b"]], c)


@_pr20("__corr_mm", "Minus ρM⁻ ⟂ ρ on uncentred daily returns, rolling (no monthly formation)")
def pr20_corr_mm(p, c):
    R = _pr20_corr_parts(p, c, kind="d")
    return _pr20_perp(-R["mm"], [R["b"]], c)


@_pr20("__mc5_corr_mm", "As __mc_corr_mm, formed every 5 sessions (weekly) instead of 21")
def pr20_mc5_corr_mm(p, c):
    R = _pr20_corr_parts(p, c, kind="mc5")
    return _pr20_perp(-R["mm"], [R["b"]], c)


@_pr20("__mc5_corr", "As __mc_corr, formed every 5 sessions (weekly) instead of 21")
def pr20_mc5_corr(p, c):
    R = _pr20_corr_parts(p, c, kind="mc5")
    return _pr20_perp(R["n"] - R["mm"], [R["b"]], c)


# --------------------------------------------------------------------------- PR37
#
# PR37 ``max_on_vs_id``: a spike during the session is seen live and chased by attention-driven
# buyers, so it fades; a gap at the open is mostly news priced before most people can trade,
# so it should not fade and may drift. Intraday MAX (the 5 largest open-to-close returns in 21
# sessions over the 63-session std of open-to-close returns), cleaned of overnight MAX, should
# underperform. Report: docs/alpha_research/reports/px_risk/PR37.md.
#
# Timing: every window ends at t-1, as in the catalogue's notation: the pieces of session t
# (its open and overnight return are known at 15:30) are not read. Each raw panel is built on
# rows <= s and delayed one session; the cross-sectional regressions run among the universe of
# session t (known at its formation date).


def _pr37_piece(p, c: Ctx, kind: str, mkt: bool = False) -> np.ndarray:
    """``r_on`` ("on") or ``r_id`` ("id") with ``ret_suspect`` bars set to NaN; with ``mkt``,
    minus that session's equal-weighted mean of the piece over the primary members."""

    def f():
        x = np.where(p.suspect, np.nan, p.r_on if kind == "on" else p.r_id)
        if not mkt:
            return x
        ok = p.member & p.primary & np.isfinite(x)
        s = np.where(ok, x, 0.0).sum(axis=1, dtype=np.float64)
        n = ok.sum(axis=1)
        m = np.divide(s, n, out=np.zeros(x.shape[0]), where=n > 0)
        return (x - m[:, None]).astype(x.dtype)

    return c.get(f"r2pr37_{kind}{'_m' if mkt else ''}", f)


def _pr37_max(p, c: Ctx, kind: str, w: int = 21, k: int = 5, norm: str = "own",
              mkt: bool = False) -> np.ndarray:  # fmt: skip
    """MAX of one piece at row t, measured through t-1: the mean of its k largest values in a
    w-window over the 63-session std of the same piece (``norm="own"``), or of the total log
    return (``norm="tot"``, the SMAX scale, so both pieces share one denominator)."""

    def f():
        x = _pr37_piece(p, c, kind, mkt)
        sd = ops.ts_std(x if norm == "own" else np.log1p(_r(p, c)), 63, _mp(63))
        with np.errstate(divide="ignore", invalid="ignore"):
            v = ops.ts_topk_mean(x, w, k) / sd
        return ops.delay(np.where(np.isfinite(v), v, np.nan).astype(np.float32), 1)

    key = f"r2pr37_max_{kind}_{w}_{k}_{norm}{'_m' if mkt else ''}"
    return c.get(key, f) if (w, k, norm, mkt) == (21, 5, "own", False) else f()


def _pr37_spike(p, c: Ctx, w: int = 21, k: int = 5) -> np.ndarray:
    """Intraday spike at its peak: the mean of the k largest ln(high / open) in a w-window
    over the 63-session std of open-to-close returns, through t-1 (as-traded prices compared
    within one session)."""
    with np.errstate(divide="ignore", invalid="ignore"):
        h = np.log(np.asarray(p.high, dtype=np.float32) / np.asarray(p.open, dtype=np.float32))
    h = np.where(p.suspect | ~np.isfinite(h), np.nan, h)
    sd = ops.ts_std(_pr37_piece(p, c, "id"), 63, _mp(63))
    with np.errstate(divide="ignore", invalid="ignore"):
        v = ops.ts_topk_mean(h, w, k) / sd
    return ops.delay(np.where(np.isfinite(v), v, np.nan).astype(np.float32), 1)


def _pr37_perp(y: np.ndarray, xs: list[np.ndarray], c: Ctx) -> np.ndarray:
    """y minus its cross-sectional OLS fit (with intercept) on ``xs`` among the universe."""
    return _cs_resid(y, xs, c.univ).astype(np.float32)


def _pr37(name: str, desc: str, horizon: str = "1-4w", **kw):
    return alpha(f"r2_pr37_max_on_vs_id{name}", FAMILY, "PR37", desc, horizon=horizon, **kw)


@_pr37("", "Minus (intraday MAX ⟂ overnight MAX): 5 largest in 21 sessions over own std 63")
def pr37_main(p, c):
    return _pr37_perp(-_pr37_max(p, c, "id"), [_pr37_max(p, c, "on")], c)


@_pr37("__on", "Companion: plus (overnight MAX ⟂ intraday MAX): gaps should not fade")
def pr37_on(p, c):
    return _pr37_perp(_pr37_max(p, c, "on"), [_pr37_max(p, c, "id")], c)


@_pr37("__id", "Minus intraday MAX, not orthogonalised (control: the split without ⟂)")
def pr37_id(p, c):
    return -_pr37_max(p, c, "id")


@_pr37("__onraw", "Minus overnight MAX, not orthogonalised (the catalogue's doubt test)")
def pr37_onraw(p, c):
    return -_pr37_max(p, c, "on")


@_pr37("__spread", "Rank of minus intraday MAX plus rank of overnight MAX: long gaps, short spikes")
def pr37_spread(p, c):
    return c.rank(-_pr37_max(p, c, "id")) + c.rank(_pr37_max(p, c, "on"))


@_pr37("__w63_k10", "As the main one, 10 largest in a 63-session window (slower reputation)",
       horizon="1-3m")  # fmt: skip
def pr37_w63_k10(p, c):
    return _pr37_perp(-_pr37_max(p, c, "id", 63, 10), [_pr37_max(p, c, "on", 63, 10)], c)


@_pr37("__k1", "As the main one with the single largest return of each piece in 21 sessions")
def pr37_k1(p, c):
    return _pr37_perp(-_pr37_max(p, c, "id", k=1), [_pr37_max(p, c, "on", k=1)], c)


@_pr37("__mkt", "As the main one on market-adjusted pieces (minus the member mean each day)")
def pr37_mkt(p, c):
    return _pr37_perp(-_pr37_max(p, c, "id", mkt=True), [_pr37_max(p, c, "on", mkt=True)], c)


@_pr37("__tot", "As the main one, both pieces over the total 63-session std (one scale)")
def pr37_tot(p, c):
    return _pr37_perp(-_pr37_max(p, c, "id", norm="tot"), [_pr37_max(p, c, "on", norm="tot")], c)


@_pr37("__hi", "Minus (intraday spike at its peak, ln high/open ⟂ overnight MAX)")
def pr37_hi(p, c):
    return _pr37_perp(-_pr37_spike(p, c), [_pr37_max(p, c, "on")], c)


@_pr37("__half_s", "Main score in the less liquid half only (ranks 1,001-2,000)", gated=True)
def pr37_half_s(p, c):
    small = ops.delay(c.liq_rank(63), 1) < 0
    return ops.gate(pr37_main(p, c), small, hold=5)


def _pr37_rets(p, c: Ctx) -> list[np.ndarray]:
    """5- and 21-session log returns through t-1."""
    lr = np.log1p(_r(p, c))
    return [ops.delay(ops.ts_sum(lr, 5, 4), 1), ops.delay(ops.ts_sum(lr, 21, 15), 1)]


@_pr37("__xrev", "Main score after removing the 5- and 21-session returns (through t-1)")
def pr37_xrev(p, c):
    return _pr37_perp(-_pr37_max(p, c, "id"), [_pr37_max(p, c, "on"), *_pr37_rets(p, c)], c)


@_pr37("__cum_ctrl", "Control: minus (21-session intraday return ⟂ overnight return), no MAX")
def pr37_cum_ctrl(p, c):
    s = [ops.delay(ops.ts_sum(np.log1p(_pr37_piece(p, c, k)), 21, 15), 1) for k in ("id", "on")]
    return _pr37_perp(-s[0], [s[1]], c)


# PR37, second round: intraday MAX turned out mostly 5-day reversal (residual Sharpe about 0),
# and overnight MAX underperformed on its own, outside momentum and reversal: the opposite of
# the catalogue's companion prediction. These test what the overnight tail is.


def _pr37_min(p, c: Ctx, kind: str, w: int = 21, k: int = 5) -> np.ndarray:
    """Mean of the k smallest values of one piece in a w-window over its own 63-session std,
    through t-1 (negative for a stock with big down moves)."""
    x = _pr37_piece(p, c, kind)
    sd = ops.ts_std(x, 63, _mp(63))
    with np.errstate(divide="ignore", invalid="ignore"):
        v = ops.ts_topk_mean(x, w, k, largest=False) / sd
    return ops.delay(np.where(np.isfinite(v), v, np.nan).astype(np.float32), 1)


def _pr37_trim(p, c: Ctx, kind: str, w: int = 21) -> np.ndarray:
    """Mean of the 2nd to 6th largest values of one piece in a w-window over its own
    63-session std, through t-1: drops the single largest move (often the earnings gap)."""
    x = _pr37_piece(p, c, kind)
    sd = ops.ts_std(x, 63, _mp(63))
    with np.errstate(divide="ignore", invalid="ignore"):
        v = (6 * ops.ts_topk_mean(x, w, 6) - ops.ts_max(x, w, max(6, w // 2))) / (5 * sd)
    return ops.delay(np.where(np.isfinite(v), v, np.nan).astype(np.float32), 1)


def _pr37_cum(p, c: Ctx, kind: str, w: int = 21) -> np.ndarray:
    """w-session sum of the piece's log returns, through t-1."""
    return ops.delay(ops.ts_sum(np.log1p(_pr37_piece(p, c, kind)), w, _mp(w)), 1)


@_pr37("__onx", "Minus (overnight MAX ⟂ intraday MAX): the companion with the sign the data gave")
def pr37_onx(p, c):
    return _pr37_perp(-_pr37_max(p, c, "on"), [_pr37_max(p, c, "id")], c)


@_pr37("__cum_on_ctrl", "Control: minus the 21-session overnight log return (no MAX)")
def pr37_cum_on_ctrl(p, c):
    return -_pr37_cum(p, c, "on")


@_pr37("__cum_id_ctrl", "Control: minus the 21-session intraday log return (no MAX)")
def pr37_cum_id_ctrl(p, c):
    return -_pr37_cum(p, c, "id")


@_pr37("__onraw_xcum", "Minus overnight MAX ⟂ the 21-session overnight and intraday returns")
def pr37_onraw_xcum(p, c):
    return _pr37_perp(-_pr37_max(p, c, "on"), [_pr37_cum(p, c, "on"), _pr37_cum(p, c, "id")], c)


@_pr37("__onraw_xrev", "Minus overnight MAX ⟂ the 5- and 21-session total returns")
def pr37_onraw_xrev(p, c):
    return _pr37_perp(-_pr37_max(p, c, "on"), _pr37_rets(p, c), c)


@_pr37("__minon", "Minus overnight MIN (5 smallest gaps over own std): long the big down gaps")
def pr37_minon(p, c):
    return -_pr37_min(p, c, "on")


@_pr37("__on_asym", "Minus (overnight MAX + overnight MIN): right-skewed gaps underperform")
def pr37_on_asym(p, c):
    return -(_pr37_max(p, c, "on") + _pr37_min(p, c, "on"))


@_pr37("__on_trim", "Minus overnight MAX from the 2nd to 6th largest gaps (no single event)")
def pr37_on_trim(p, c):
    return -_pr37_trim(p, c, "on")


@_pr37("__onraw_w63_k10", "Minus overnight MAX, 10 largest in 63 sessions", horizon="1-3m")
def pr37_onraw_w63_k10(p, c):
    return -_pr37_max(p, c, "on", 63, 10)


@_pr37("__onraw_k1", "Minus the single largest overnight return in 21 sessions over own std")
def pr37_onraw_k1(p, c):
    return -_pr37_max(p, c, "on", k=1)


@_pr37("__onraw_mkt", "Minus overnight MAX on market-adjusted overnight returns")
def pr37_onraw_mkt(p, c):
    return -_pr37_max(p, c, "on", mkt=True)


@_pr37("__onraw_tot", "Minus overnight MAX over the total 63-session std (the SMAX scale)")
def pr37_onraw_tot(p, c):
    return -_pr37_max(p, c, "on", norm="tot")


@_pr37("__onraw_half_s", "Minus overnight MAX in the less liquid half only", gated=True)
def pr37_onraw_half_s(p, c):
    small = ops.delay(c.liq_rank(63), 1) < 0
    return ops.gate(-_pr37_max(p, c, "on"), small, hold=5)


def _pr37_max_on_t(p, c: Ctx, w: int = 21, k: int = 5) -> np.ndarray:
    """Overnight MAX including the gap into session t (its open is known at 15:30, decision
    1): the mean of the k largest of the w-1 overnight returns through t-1 and r_on[t], over
    the 63-session std of overnight returns through t-1. Row t's own gap is not masked by
    ``ret_suspect`` (that flag reads the full bar of t)."""
    x = _pr37_piece(p, c, "on")
    sd = ops.ts_std(x, 63, _mp(63))
    with np.errstate(invalid="ignore"):
        mk, mk1 = ops.ts_topk_mean(x, w - 1, k), ops.ts_topk_mean(x, w - 1, k - 1)
    vk = k * mk - (k - 1) * mk1  # the k-th largest of the past window
    s = k * mk
    today = np.asarray(p.r_on, dtype=np.float32)
    past_s, past_vk, past_sd = ops.delay(s, 1), ops.delay(vk, 1), ops.delay(sd, 1)
    with np.errstate(invalid="ignore", divide="ignore"):
        add = np.where(np.isfinite(today), np.maximum(today - past_vk, 0.0), 0.0)
        v = (past_s + add) / (k * past_sd)
    return np.where(np.isfinite(v), v, np.nan).astype(np.float32)


# PR37, third round: the overnight tail is the edge, and only on its own scale (over the
# total-volatility scale it is weak); its low tail does not pay, and the 21-session overnight
# return does not explain it. These check the scale, today's gap and the plateau.


def _pr37_on_sd(p, c: Ctx, w: int = 21, k: int = 5, sdw: int = 63) -> np.ndarray:
    """Overnight MAX with the std of overnight returns over ``sdw`` sessions, through t-1."""
    x = _pr37_piece(p, c, "on")
    with np.errstate(divide="ignore", invalid="ignore"):
        v = ops.ts_topk_mean(x, w, k) / ops.ts_std(x, sdw, _mp(sdw))
    return ops.delay(np.where(np.isfinite(v), v, np.nan).astype(np.float32), 1)


@_pr37("__on_t", "Minus overnight MAX including the gap into session t (known at the open)")
def pr37_on_t(p, c):
    return -_pr37_max_on_t(p, c)


@_pr37("__onx_mkt", "Minus (overnight MAX ⟂ intraday MAX), both on market-adjusted pieces")
def pr37_onx_mkt(p, c):
    return _pr37_perp(-_pr37_max(p, c, "on", mkt=True), [_pr37_max(p, c, "id", mkt=True)], c)


@_pr37("__onmkt_xcum", "Minus market-adjusted overnight MAX ⟂ 21-session on and id returns")
def pr37_onmkt_xcum(p, c):
    xs = [_pr37_cum(p, c, "on"), _pr37_cum(p, c, "id")]
    return _pr37_perp(-_pr37_max(p, c, "on", mkt=True), xs, c)


@_pr37("__sdon_ctrl", "Control: ln of the 63-session std of overnight returns (the denominator)")
def pr37_sdon_ctrl(p, c):
    sd = ops.ts_std(_pr37_piece(p, c, "on"), 63, _mp(63))
    with np.errstate(divide="ignore"):
        return ops.delay(np.log(sd), 1)


@_pr37("__ontop_ctrl", "Control: minus the mean of the 5 largest overnight returns, unscaled")
def pr37_ontop_ctrl(p, c):
    return -ops.delay(ops.ts_topk_mean(_pr37_piece(p, c, "on"), 21, 5), 1)


@_pr37("__onraw_half_l", "Minus overnight MAX in the more liquid half only", gated=True)
def pr37_onraw_half_l(p, c):
    big = ops.delay(c.liq_rank(63), 1) >= 0
    return ops.gate(-_pr37_max(p, c, "on"), big, hold=5)


@_pr37("__onraw_k3", "Minus overnight MAX from the 3 largest in 21 sessions (plateau)")
def pr37_onraw_k3(p, c):
    return -_pr37_max(p, c, "on", k=3)


@_pr37("__onraw_k8", "Minus overnight MAX from the 8 largest in 21 sessions (plateau)")
def pr37_onraw_k8(p, c):
    return -_pr37_max(p, c, "on", k=8)


@_pr37("__onraw_w42", "Minus overnight MAX from the 5 largest in 42 sessions (plateau)")
def pr37_onraw_w42(p, c):
    return -_pr37_max(p, c, "on", w=42)


@_pr37("__onraw_sd126", "Minus overnight MAX over the 126-session overnight std")
def pr37_onraw_sd126(p, c):
    return -_pr37_on_sd(p, c, sdw=126)


@_pr37("__onraw_vol", "Minus overnight MAX, risk-equalised sizing", scale="vol")
def pr37_onraw_vol(p, c):
    return -_pr37_max(p, c, "on")


@_pr37("__onraw_sd21", "Minus overnight MAX over the 21-session overnight std (same window)")
def pr37_onraw_sd21(p, c):
    return -_pr37_on_sd(p, c, sdw=21)


@_pr37("__onraw_sd42", "Minus overnight MAX over the 42-session overnight std")
def pr37_onraw_sd42(p, c):
    return -_pr37_on_sd(p, c, sdw=42)


# --------------------------------------------------------------------------- PR46
#
# PR46 ``lottery_x_cgo``: investors sitting on a loss gamble to get back to even, so they
# overpay for lottery-like stocks; investors with gains do not. The lottery discount should be
# strong among stocks with a capital-loss overhang and weak (or reversed) among those with
# gains (An, Wang, Wang & Yu 2020). Report: docs/alpha_research/reports/px_risk/PR46.md.
#
# Timing: every window ends at t-1 (bars up to t-1 only; nothing of session t is read). Raw
# panels are built on rows <= s and delayed one session; ranks are taken among the universe
# of session t.
#
# CGO = (P - RP) / P = 1 - RP / P, RP the turnover-weighted reference price: weights
# V_s prod_{s<u<=t} (1 - V_u) over the last _PR46_W sessions (truncated there, decision 12),
# on the total-return index (``logp``). V = dollar volume over the previous session's market
# cap (carried at most 70 sessions), capped at 0.5; a missing value takes the session's
# member median; 0 on a session without a bar. At least _PR46_MIN valid prices in the window.
# Look-back: 756 + 70 (market-cap carry) + 1 (market cap lag) + 1 (score delay) = 828.

_PR46_W = 756
_PR46_MIN = 252
_PR46_QS_EVERY = 5  # QS_252 is a slow measure: computed every 5 sessions, carried 4


def _pr46_turnover(p, c: Ctx) -> np.ndarray:
    def f():
        mc = ops.delay(ops.ffill(np.asarray(c.fund("mcap"), dtype=np.float64), 70), 1)
        with np.errstate(invalid="ignore", divide="ignore"):
            v = np.where(mc > 0, np.asarray(p.dv, dtype=np.float64) / mc, np.nan)
        v = np.clip(v, 0.0, 0.5)
        import warnings

        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            med = np.nanmedian(np.where(p.member, v, np.nan), axis=1)
        v = np.where(np.isfinite(v), v, med[:, None])
        v = np.where(np.isfinite(v), v, 0.0)
        return np.where(np.isfinite(p.ret), v, 0.0)  # no bar: no trading that session

    return c.get("r2pr46_to", f, double=True)


def _pr46_ref_ratio(logp: np.ndarray, V: np.ndarray | None, w: int, min_n: int,
                    block: int = 252) -> np.ndarray:  # fmt: skip
    """RP_t / P_t at row t (rows <= t only), RP the weighted mean price over the last w rows.
    ``V`` a turnover panel: weights V_s prod_{s<u<=t} (1 - V_u) (the turnover-decayed
    holder cost basis); a pair (weights, False): those weights as they are (e.g. dollar
    volume). Computed in row blocks with a local cumulative log survival, so that no row
    before t - w + 1 is read and nothing overflows."""
    if isinstance(V, tuple):
        W_, decay = V
    else:
        W_, decay = V, True
    T, N = logp.shape
    out = np.full((T, N), np.nan)
    lp = np.asarray(logp, dtype=np.float64)
    W_ = np.asarray(W_, dtype=np.float64)
    for b0 in range(0, T, block):
        b1 = min(b0 + block, T)
        a = max(b0 - w + 1, 0)
        x = lp[a:b1]
        okp = np.isfinite(x)
        wt = np.where(okp & np.isfinite(W_[a:b1]), W_[a:b1], 0.0)
        if decay:
            ll = np.cumsum(np.log1p(-np.clip(W_[a:b1], 0.0, 0.5)), axis=0)
            ref = ll[b0 - a]
            with np.errstate(over="ignore", under="ignore"):
                A = wt * np.exp(ref - ll)
        else:
            A = wt
        with np.errstate(over="ignore", invalid="ignore"):
            B = A * np.exp(np.where(okp, x, 0.0))
        z = np.zeros((1, N))
        cA = np.concatenate([z, np.cumsum(A, axis=0)])
        cB = np.concatenate([z, np.cumsum(B, axis=0)])
        cN = np.concatenate([z, np.cumsum(okp, axis=0, dtype=np.float64)])
        rows = np.arange(b0, b1)
        hi = rows - a + 1
        lo = np.maximum(rows - w + 1, a) - a
        sA, sB, n = cA[hi] - cA[lo], cB[hi] - cB[lo], cN[hi] - cN[lo]
        with np.errstate(invalid="ignore", divide="ignore", over="ignore"):
            rp = sB / sA / np.exp(lp[b0:b1])
        ok = (n >= min_n) & (sA > 0) & np.isfinite(rp)
        out[b0:b1] = np.where(ok, rp, np.nan)
    return out


def _pr46_cgo(p, c: Ctx, ref: str = "to") -> np.ndarray:
    """CGO = 1 - RP / P at row s (rows <= s); delay it one session for a score. ``ref``:
    "to" the turnover-weighted 756-session reference (the catalogue's), "vw" the
    dollar-volume-weighted mean price over 252 sessions, "hi" the 252-session high ("hi126",
    "hi504": over 126 or 504 sessions)."""

    def f():
        lp = np.asarray(p.logp, dtype=np.float64)
        if ref == "to":
            rr = _pr46_ref_ratio(lp, _pr46_turnover(p, c), _PR46_W, _PR46_MIN)
        elif ref == "vw":
            dv = np.where(np.isfinite(p.ret), np.asarray(p.dv, dtype=np.float64), 0.0)
            rr = _pr46_ref_ratio(lp, (np.nan_to_num(dv), False), 252, 177)
        else:  # "hi" / "hi<w>": the w-session high of the total-return index (w = 252)
            w = int(ref[2:] or 252)
            with np.errstate(invalid="ignore"):
                rr = np.exp(ops.ts_max(lp, w, _mp(w)) - lp)
        return 1.0 - rr

    return c.get(f"r2pr46_cgo_{ref}", f)


def _pr46_qs(p, c: Ctx, w: int = 252) -> np.ndarray:
    """Quantile skewness of the residual return e over w sessions (PR41):
    (Q90 + Q10 - 2 Q50) / (Q90 - Q10), at least 70% valid; computed every 5 rows from the
    evaluation start and carried 4 rows (rows <= s only)."""

    def f():
        e = resid(p, c)
        T, N = e.shape
        out = np.full((T, N), np.nan, dtype=np.float32)
        r0 = max(c.start_row - 2 * _PR46_QS_EVERY, w - 1)
        need = _mp(w)
        for t in range(r0, T, _PR46_QS_EVERY):
            s = np.sort(np.asarray(e[t - w + 1 : t + 1], dtype=np.float64), axis=0)
            n = np.isfinite(s).sum(axis=0)
            qv = []
            for q in (0.1, 0.5, 0.9):
                pos = q * np.maximum(n - 1, 0)
                lo = np.floor(pos).astype(np.int64)
                hi = np.minimum(lo + 1, np.maximum(n - 1, 0))
                fr = pos - lo
                vlo = np.take_along_axis(s, lo[None, :], axis=0)[0]
                vhi = np.take_along_axis(s, hi[None, :], axis=0)[0]
                qv.append(vlo + fr * (vhi - vlo))
            q10, q50, q90 = qv
            with np.errstate(invalid="ignore", divide="ignore"):
                v = (q90 + q10 - 2 * q50) / (q90 - q10)
            out[t] = np.where((n >= need) & np.isfinite(v), v, np.nan)
        return ops.ffill(out, _PR46_QS_EVERY - 1)

    return c.get(f"r2pr46_qs{w}", f)


def _pr46_xr(p, c: Ctx, key: str) -> np.ndarray:
    """xr (rank in [-0.5, 0.5] among the universe of t) of a measure through t-1."""

    def f():
        if key == "smax":
            x = _pr2_smax(p, c)
        elif key == "qs":
            x = _pr46_qs(p, c)
        elif key == "iv":
            x = _pr2_iv63(p, c)
        elif key == "cgo_g21":  # the turnover-weighted CGO as of 21 sessions earlier
            x = ops.delay(_pr46_cgo(p, c), 21)
        elif key.startswith("cgo_"):
            x = _pr46_cgo(p, c, key[4:])
        elif key == "beta":
            x = c.beta
        elif key == "sig":
            x = ops.ts_std(np.log1p(_r(p, c)), 252, _mp(252))
        elif key == "ltail":  # minus the mean of the worst 5% (13 of 252) log returns
            x = -ops.ts_topk_mean(np.log1p(_r(p, c)), 252, 13, largest=False)
        else:
            raise KeyError(key)
        return c.rank(ops.delay(x, 1))

    return c.get(f"r2pr46_xr_{key}", f)


def _pr46_lot(p, c: Ctx, parts=("smax", "qs", "iv")) -> np.ndarray:
    """Lot = mean of the xr of the chosen lottery measures (all must be known)."""
    xs = [_pr46_xr(p, c, k) for k in parts]
    return np.mean(xs, axis=0) if len(xs) > 1 else xs[0]


def _pr46_demean(x: np.ndarray, c: Ctx) -> np.ndarray:
    return ops.cs_demean(x, c.univ)


def _pr46_score(p, c: Ctx, parts=("smax", "qs", "iv"), ref: str = "to",
                side: str = "both") -> np.ndarray:  # fmt: skip
    """Lot x G minus its cross-sectional mean; ``side`` "loss" uses min(G, 0), "gain"
    max(G, 0)."""
    lot = _pr46_lot(p, c, parts)
    g = _pr46_xr(p, c, f"cgo_{ref}")
    if side == "loss":
        g = np.minimum(g, 0)
    elif side == "gain":
        g = np.maximum(g, 0)
    return _pr46_demean(lot * g, c)


def _pr46(name: str, desc: str, horizon: str = "1-3m", **kw):
    return alpha(f"r2_pr46_lottery_x_cgo{name}", FAMILY, "PR46", desc, horizon=horizon, **kw)


@_pr46("", "Lot x xr(CGO): lottery composite (SMAX, QS, iv63) times capital-gains overhang")
def pr46_main(p, c):
    return _pr46_score(p, c)


@_pr46("__loss", "Lot x min(xr(CGO), 0): the lottery discount among losers only")
def pr46_loss(p, c):
    return _pr46_score(p, c, side="loss")


@_pr46("__gain", "Lot x max(xr(CGO), 0): the gain side only (mirror of __loss)")
def pr46_gain(p, c):
    return _pr46_score(p, c, side="gain")


@_pr46("__lotloss", "Minus Lot among names with CGO below the median (double sort)",
       gated=True)  # fmt: skip
def pr46_lotloss(p, c):
    return ops.gate(-_pr46_lot(p, c), _pr46_xr(p, c, "cgo_to") < 0, hold=5)


@_pr46("__lotgain", "Minus Lot among names with CGO above the median (double sort)",
       gated=True)  # fmt: skip
def pr46_lotgain(p, c):
    return ops.gate(-_pr46_lot(p, c), _pr46_xr(p, c, "cgo_to") >= 0, hold=5)


@_pr46("__beta", "xr(beta_252) x xr(CGO): the risk-return version (Wang, Yan & Yu)")
def pr46_beta(p, c):
    return _pr46_score(p, c, parts=("beta",))


@_pr46("__sig", "xr(sigma_252) x xr(CGO): total volatility in place of Lot")
def pr46_sig(p, c):
    return _pr46_score(p, c, parts=("sig",))


@_pr46("__ltail", "xr(minus the mean worst 5% of 252 log returns) x xr(CGO): left tail")
def pr46_ltail(p, c):
    return _pr46_score(p, c, parts=("ltail",))


@_pr46("__hi252", "Lot x xr(gain against the 252-session high) as the reference")
def pr46_hi252(p, c):
    return _pr46_score(p, c, ref="hi")


@_pr46("__vw252", "Lot x xr(gain against the dollar-volume-weighted 252-session price)")
def pr46_vw252(p, c):
    return _pr46_score(p, c, ref="vw")


@_pr46("__smax", "xr(SMAX) x xr(CGO): the MAX component alone")
def pr46_smax(p, c):
    return _pr46_score(p, c, parts=("smax",))


@_pr46("__qs", "xr(QS_252) x xr(CGO): the quantile-skewness component alone")
def pr46_qs(p, c):
    return _pr46_score(p, c, parts=("qs",))


@_pr46("__iv", "xr(iv63) x xr(CGO): the residual-volatility component alone")
def pr46_iv(p, c):
    return _pr46_score(p, c, parts=("iv",))


@_pr46("__half_s", "Lot x xr(CGO) in the less liquid half only", gated=True)
def pr46_half_s(p, c):
    small = ops.delay(c.liq_rank(63), 1) < 0
    return ops.gate(_pr46_score(p, c), small, hold=5)


@_pr46("__lot_ctrl", "Control: minus Lot (the lottery composite alone)")
def pr46_lot_ctrl(p, c):
    return -_pr46_lot(p, c)


@_pr46("__cgo_ctrl", "Control: xr(CGO) alone (the capital-gains overhang)")
def pr46_cgo_ctrl(p, c):
    return _pr46_xr(p, c, "cgo_to")


# PR46, second round: the first batch found the lottery discount about as large among
# gainers as among losers (__lotloss / __lotgain), the main product weak at h0 and close to
# CGO alone, and both Lot and the turnover-weighted CGO full of 1-month reversal; the
# 252-session-high reference worked best. These test what that reference adds and strip
# the reversal.


def _pr46_lot_xrev(p, c: Ctx) -> np.ndarray:
    """Lot after removing the 5- and 21-session returns (cross-sectional OLS)."""
    return c.get("r2pr46_lot_xrev", lambda: _cs_resid(_pr46_lot(p, c), _pr2_rets(p, c), c.univ))


@_pr46("__hi_ctrl", "Control: xr(gain against the 252-session high) alone")
def pr46_hi_ctrl(p, c):
    return _pr46_xr(p, c, "cgo_hi")


@_pr46("__vw_ctrl", "Control: xr(gain against the dollar-volume-weighted 252-session price)")
def pr46_vw_ctrl(p, c):
    return _pr46_xr(p, c, "cgo_vw")


@_pr46("__hi_loss", "Lot x min(xr(gain against the 252-session high), 0): far from the high")
def pr46_hi_loss(p, c):
    return _pr46_score(p, c, ref="hi", side="loss")


@_pr46("__hi_gain", "Lot x max(xr(gain against the 252-session high), 0): near the high")
def pr46_hi_gain(p, c):
    return _pr46_score(p, c, ref="hi", side="gain")


@_pr46("__hi_xrev", "As __hi252, after removing the 5- and 21-session returns")
def pr46_hi_xrev(p, c):
    return _cs_resid(_pr46_score(p, c, ref="hi"), _pr2_rets(p, c), c.univ)


@_pr46("__hi126", "Lot x xr(gain against the 126-session high) (plateau)")
def pr46_hi126(p, c):
    return _pr46_score(p, c, ref="hi126")


@_pr46("__hi504", "Lot x xr(gain against the 504-session high) (plateau)")
def pr46_hi504(p, c):
    return _pr46_score(p, c, ref="hi504")


@_pr46("__xrev", "Lot x xr(CGO), after removing the 5- and 21-session returns")
def pr46_xrev(p, c):
    return _cs_resid(_pr46_score(p, c), _pr2_rets(p, c), c.univ)


@_pr46("__lotx_loss", "Minus (Lot ⟂ 5- and 21-session returns) among CGO below the median",
       gated=True)  # fmt: skip
def pr46_lotx_loss(p, c):
    return ops.gate(-_pr46_lot_xrev(p, c), _pr46_xr(p, c, "cgo_to") < 0, hold=5)


@_pr46("__lotx_gain", "Minus (Lot ⟂ 5- and 21-session returns) among CGO above the median",
       gated=True)  # fmt: skip
def pr46_lotx_gain(p, c):
    return ops.gate(-_pr46_lot_xrev(p, c), _pr46_xr(p, c, "cgo_to") >= 0, hold=5)


@_pr46("__lotloss_hi", "Minus Lot among names in the far-from-high half (252-session high)",
       gated=True)  # fmt: skip
def pr46_lotloss_hi(p, c):
    return ops.gate(-_pr46_lot(p, c), _pr46_xr(p, c, "cgo_hi") < 0, hold=5)


@_pr46("__lotgain_hi", "Minus Lot among names in the near-the-high half (252-session high)",
       gated=True)  # fmt: skip
def pr46_lotgain_hi(p, c):
    return ops.gate(-_pr46_lot(p, c), _pr46_xr(p, c, "cgo_hi") >= 0, hold=5)


@_pr46("__hi_lowpx", "As __hi252 among names priced below the universe median (retail)",
       gated=True)  # fmt: skip
def pr46_hi_lowpx(p, c):
    low = c.rank(ops.delay(np.asarray(p.close, dtype=np.float32), 1)) < 0
    return ops.gate(_pr46_score(p, c, ref="hi"), low, hold=5)


@_pr46("__g21", "Lot x xr(CGO as of 21 sessions earlier): the overhang without the last month")
def pr46_g21(p, c):
    lot = _pr46_lot(p, c)
    g = c.rank(ops.delay(_pr46_cgo(p, c), 22))
    return _pr46_demean(lot * g, c)


@_pr46("__hi_qsiv", "xr(QS) and xr(iv63) mean (no SMAX) x xr(gain against the 252-session high)")
def pr46_hi_qsiv(p, c):
    return _pr46_score(p, c, parts=("qs", "iv"), ref="hi")


# PR46, third round: against the 252-session high the asymmetry the thesis predicts shows
# (__lotloss_hi 0.89 against __lotgain_hi 0.51), and the turnover-weighted CGO works once
# its last month is skipped (__g21). These check the loss-side form's plateau and reversal
# content, and the double sort on the skip-month CGO.


@_pr46("__hi126_loss", "Lot x min(xr(gain against the 126-session high), 0) (plateau)")
def pr46_hi126_loss(p, c):
    return _pr46_score(p, c, ref="hi126", side="loss")


@_pr46("__hi504_loss", "Lot x min(xr(gain against the 504-session high), 0) (plateau)")
def pr46_hi504_loss(p, c):
    return _pr46_score(p, c, ref="hi504", side="loss")


@_pr46("__hi_loss_xrev", "As __hi_loss, after removing the 5- and 21-session returns")
def pr46_hi_loss_xrev(p, c):
    return _cs_resid(_pr46_score(p, c, ref="hi", side="loss"), _pr2_rets(p, c), c.univ)


@_pr46("__g21_loss", "Lot x min(xr(CGO as of 21 sessions earlier), 0): losers only")
def pr46_g21_loss(p, c):
    return _pr46_score(p, c, ref="g21", side="loss")


@_pr46("__lotloss_g21", "Minus Lot among CGO (21 sessions earlier) below the median",
       gated=True)  # fmt: skip
def pr46_lotloss_g21(p, c):
    return ops.gate(-_pr46_lot(p, c), _pr46_xr(p, c, "cgo_g21") < 0, hold=5)


@_pr46("__lotgain_g21", "Minus Lot among CGO (21 sessions earlier) above the median",
       gated=True)  # fmt: skip
def pr46_lotgain_g21(p, c):
    return ops.gate(-_pr46_lot(p, c), _pr46_xr(p, c, "cgo_g21") >= 0, hold=5)


# --------------------------------------------------------------------------- PR58
#
# PR58 ``liq_shock``: when a stock suddenly becomes more liquid its required return falls; the
# price should rise at once, but investors notice slowly and it drifts up for months; the
# reverse for a fall in liquidity (Bali, Peng, Shen & Tang 2014). Report:
# docs/alpha_research/reports/px_risk/PR58.md.
#
# Timing: every window ends at t-1 (bars up to t-1 only; the 09:30-15:30 reading uses the
# minute-bar snapshot of earlier sessions only). Raw panels are built on rows <= s and the
# score is delayed one session; ranks are taken by the evaluator among the universe of t.
#
# LIQU = -(IL_0 - mean IL_1..IL_12) / std IL_1..IL_12, IL_k the mean daily Amihud ratio over
# the k-th most recent non-overlapping 21-session block (k = 0 the last 21 sessions; at least
# 15 valid days a block, 9 of 12 history blocks). Look-back: 13 x 21 = 273 sessions + 1.

_PR58_B = 21  # block length (sessions)
_PR58_K = 12  # history blocks


def _pr58_amihud(p, c: Ctx, kind: str = "d") -> np.ndarray:
    """Daily Amihud ratio 1e6 |r| / dv at row s (row s only), NaN where dv <= 0 or unknown.
    ``d``: close-to-close return (suspect bars out) over the daily bar's dollar volume;
    ``oc``: open-to-close return over the same; ``reg``: the 09:30-15:30 window of the minute
    bars, |open -> 15:30 return| over volume_1530 x vwap_1530 (no extended hours, no closing
    auction: PS31's lesson on the daily bar)."""

    def f():
        if kind == "reg":
            dv = c.snap("volume_1530") * c.snap("vwap_1530")
            r = c.r_id_1530
        else:
            dv = p.dv
            r = _r(p, c) if kind == "d" else np.where(p.suspect, np.nan, p.r_id)
        with np.errstate(invalid="ignore", divide="ignore"):
            a = np.where(dv > 0, 1e6 * np.abs(r) / dv, np.nan)
        return np.where(np.isfinite(a), a, np.nan).astype(np.float32)

    return c.get(f"r2pr58_A_{kind}", f)


def _pr58_shock(x: np.ndarray, b: int = _PR58_B, k: int = _PR58_K, log: bool = False,
                cur: int | None = None) -> np.ndarray:  # fmt: skip
    """Minus the standardised level of the last block mean of ``x`` against the k block means
    before it, at row s (rows <= s), winsorised at +-5. Block means need 70% valid days, the
    history 70% valid blocks. ``cur``: length of the current window (default one block);
    the history blocks start where it ends. ``log``: on ln of the block means."""
    cur = b if cur is None else cur
    il = ops.ts_mean(x, b, _mp(b))
    il0 = il if cur == b else ops.ts_mean(x, cur, _mp(cur))
    if log:
        with np.errstate(invalid="ignore", divide="ignore"):
            il = np.where(il > 0, np.log(il), np.nan).astype(np.float32)
            il0 = np.where(il0 > 0, np.log(il0), np.nan).astype(np.float32)
    T, N = x.shape
    s1, s2 = np.zeros((T, N)), np.zeros((T, N))
    n = np.zeros((T, N), dtype=np.float32)
    for j in range(k):
        lag = cur + b * j
        v = il[: T - lag].astype(np.float64)
        ok = np.isfinite(v)
        v[~ok] = 0.0
        s1[lag:] += v
        s2[lag:] += v * v
        n[lag:] += ok
    with np.errstate(invalid="ignore", divide="ignore"):
        mu = s1 / n
        sd = np.sqrt(np.clip((s2 - s1 * mu) / (n - 1), 0, None))
        z = (il0 - mu) / sd
    z[(n < np.ceil(0.7 * k)) | ~np.isfinite(z)] = np.nan
    return np.clip(-z, -5.0, 5.0).astype(np.float32)


def _pr58_liqu(p, c: Ctx, kind: str = "d", log: bool = False, cur: int | None = None):
    """LIQU through t-1 (row t), on the Amihud ratio ``kind``."""
    key = f"r2pr58_liqu_{kind}_{int(log)}_{cur}"
    return c.get(key, lambda: ops.delay(_pr58_shock(_pr58_amihud(p, c, kind), log=log,
                                                    cur=cur), 1))  # fmt: skip


def _pr58_turnover(p, c: Ctx) -> np.ndarray:
    """Daily turnover dv / market cap of the previous session (carried at most 70 sessions),
    capped at 0.5; NaN without a bar or a market cap."""

    def f():
        mc = ops.delay(ops.ffill(np.asarray(c.fund("mcap"), dtype=np.float64), 70), 1)
        with np.errstate(invalid="ignore", divide="ignore"):
            v = np.where(mc > 0, p.dv / mc, np.nan)
        return np.where(np.isfinite(p.ret), np.clip(v, 0.0, 0.5), np.nan).astype(np.float32)

    return c.get("r2pr58_to", f)


def _pr58_vol_chg(x: np.ndarray, s: int = 21, l_: int = 252) -> np.ndarray:
    """ln(mean x over s sessions / mean x over the l_ sessions before them), through t-1."""
    a = ops.ts_mean(x, s, _mp(s))
    b = ops.delay(ops.ts_mean(x, l_, _mp(l_)), s)
    return ops.delay(_log_ratio(a, b).astype(np.float32), 1)


def _pr58(name: str, desc: str, horizon: str = "1-3m", **kw):
    return alpha(f"r2_pr58_liq_shock{name}", FAMILY, "PR58", desc, horizon=horizon, **kw)


@_pr58("", "LIQU: minus the 21-session Amihud ratio standardised against the 12 blocks before")
def pr58_main(p, c):
    return _pr58_liqu(p, c, "d")


@_pr58("__oc", "LIQU on the open-to-close Amihud ratio (catalogue: expected best)")
def pr58_oc(p, c):
    return _pr58_liqu(p, c, "oc")


@_pr58("__reg", "LIQU on the 09:30-15:30 minute-bar Amihud ratio (no extended hours, no auction)")
def pr58_reg(p, c):
    return _pr58_liqu(p, c, "reg")


@_pr58("__log", "LIQU on ln of the block means (robust to a single wild block)")
def pr58_log(p, c):
    return _pr58_liqu(p, c, "d", log=True)


@_pr58("__w63", "LIQU with a 63-session current window against the 12 blocks before it")
def pr58_w63(p, c):
    return _pr58_liqu(p, c, "d", cur=63)


@_pr58("__dv", "Volume only: ln(mean dv over 21 sessions / mean dv over the 252 before)")
def pr58_dv(p, c):
    return _pr58_vol_chg(p.dv)


@_pr58("__to", "Turnover only: ln(mean turnover over 21 sessions / over the 252 before)")
def pr58_to(p, c):
    return _pr58_vol_chg(_pr58_turnover(p, c))


@_pr58("__xpr", "LIQU after removing the 21-session return and sum of |r| (a shock in volume)")
def pr58_xpr(p, c):
    lr = np.log1p(_r(p, c))
    r21 = ops.delay(ops.ts_sum(lr, 21, 15), 1)
    a21 = ops.delay(ops.ts_sum(np.abs(lr), 21, 15), 1)
    return _cs_resid(_pr58_liqu(p, c, "d"), [r21, a21], c.univ).astype(np.float32)


def _pr58_ar_prod(p, c: Ctx) -> np.ndarray:
    """Abdi-Ranaldo two-day product at row s: (c_{s-1} - eta_{s-1}) (c_{s-1} - eta_s), eta the
    mid-range, c the log close; c_{s-1} - eta_s = -(ln(1 + r_on,s) + eta_s - ln open_s) on
    adjusted returns. Known at the close of s; NaN where either bar is suspect."""

    def f():
        def lg(x):
            with np.errstate(invalid="ignore", divide="ignore"):
                return np.where(x > 0, np.log(x), np.nan)

        eta = 0.5 * (lg(p.high) + lg(p.low))
        a = lg(p.close) - eta
        d = np.log1p(p.r_on) + eta - lg(p.open)
        out = np.full(a.shape, np.nan, dtype=np.float32)
        out[1:] = -a[:-1] * d[1:]
        out[1:][p.suspect[1:] | p.suspect[:-1]] = np.nan
        return out

    return c.get("r2pr58_arp", f)


def _pr58_spread(p, c: Ctx, w: int) -> np.ndarray:
    """Abdi-Ranaldo spread estimate over w sessions ending at row s (rows <= s)."""
    s2 = 4.0 * ops.ts_mean(_pr58_ar_prod(p, c), w, _mp(w))
    return np.sqrt(np.clip(s2, 0, None))


@_pr58("__ar", "Minus the change in the Abdi-Ranaldo spread: 21 sessions against the 252 before")
def pr58_ar(p, c):
    d = _pr58_spread(p, c, 21) - ops.delay(_pr58_spread(p, c, 252), 21)
    return ops.delay(-d, 1)


@_pr58("__half_s", "LIQU in the less liquid half only (ranks 1,001-2,000)", gated=True)
def pr58_half_s(p, c):
    small = ops.delay(c.liq_rank(63), 1) < 0
    return ops.gate(_pr58_liqu(p, c, "d"), small, hold=5)


@_pr58("__illiq_ctrl", "Control: ln mean Amihud ratio over 252 sessions (illiquidity level)")
def pr58_illiq_ctrl(p, c):
    a = ops.ts_mean(_pr58_amihud(p, c, "d"), 252, _mp(252))
    with np.errstate(invalid="ignore", divide="ignore"):
        return ops.delay(np.where(a > 0, np.log(a), np.nan).astype(np.float32), 1)


@_pr58("__tolvl_ctrl", "Control: minus ln mean turnover over 252 sessions (turnover level)")
def pr58_tolvl_ctrl(p, c):
    a = ops.ts_mean(_pr58_turnover(p, c), 252, _mp(252))
    with np.errstate(invalid="ignore", divide="ignore"):
        return ops.delay(np.where(a > 0, -np.log(a), np.nan).astype(np.float32), 1)


# PR58, second round: LIQU's P&L is -0.41 (h0) / -0.82 (h60) correlated with 1-month reversal
# (a liquidity rise comes with a price rise, which then reverts), and it gains after removing
# it; the 63-session current window was best and fastest. These remove the past returns over
# the shock window and check the window's plateau.


def _pr58_rets(p, c: Ctx, w: int) -> list[np.ndarray]:
    """w-session log return and sum of |log return| through t-1."""
    lr = np.log1p(_r(p, c))
    mp = _mp(w)
    return [ops.delay(ops.ts_sum(lr, w, mp), 1), ops.delay(ops.ts_sum(np.abs(lr), w, mp), 1)]


@_pr58("__w42", "LIQU with a 42-session current window against the 12 blocks before it")
def pr58_w42(p, c):
    return _pr58_liqu(p, c, "d", cur=42)


@_pr58("__w126", "LIQU with a 126-session current window against the 12 blocks before it")
def pr58_w126(p, c):
    return _pr58_liqu(p, c, "d", cur=126)


@_pr58("__w63_xpr", "As __w63, after removing the 21- and 63-session returns and sums of |r|")
def pr58_w63_xpr(p, c):
    xs = _pr58_rets(p, c, 21) + _pr58_rets(p, c, 63)
    return _cs_resid(_pr58_liqu(p, c, "d", cur=63), xs, c.univ).astype(np.float32)


# The turnover change (__to) has a negative IC at lag 1 that turns positive and grows to lag
# 20: a rise in turnover first reverts a little, then drifts. These skip the first month, use
# the 63-session window and the catalogue's standardised shock on turnover.


@_pr58("__skip21", "LIQU as of 21 sessions earlier (skips the first month after the shock)")
def pr58_skip21(p, c):
    return ops.delay(_pr58_liqu(p, c, "d"), 21)


@_pr58("__to_skip21", "As __to, as of 21 sessions earlier (skips the first month)")
def pr58_to_skip21(p, c):
    return ops.delay(_pr58_vol_chg(_pr58_turnover(p, c)), 21)


@_pr58("__to63", "ln(mean turnover over 63 sessions / over the 252 before)")
def pr58_to63(p, c):
    return _pr58_vol_chg(_pr58_turnover(p, c), 63, 252)


@_pr58("__toz", "Turnover shock: the 21-session mean standardised against the 12 blocks before")
def pr58_toz(p, c):
    return ops.delay(_pr58_shock(-_pr58_turnover(p, c)), 1)


# PR58, third round: the Amihud LIQU and the dollar-volume change are 0.85-0.98 P&L-correlated
# with each other and uncorrelated with the turnover change (h0 -0.03): dv = turnover x market
# cap, so most of the Amihud shock is the change in market cap, i.e. the price against its
# past-year level. These add that price trend as a control, remove it from LIQU, and put
# turnover (not dollars) under the Amihud ratio.


def _pr58_px_trend(p, c: Ctx, s: int = 21, l_: int = 252) -> np.ndarray:
    """Mean log total-return index over s sessions minus its mean over the l_ before, through
    t-1 (the price against its past-year level)."""

    def f():
        lp = np.asarray(p.logp, dtype=np.float64)
        a = ops.ts_mean(lp, s, _mp(s))
        b = ops.delay(ops.ts_mean(lp, l_, _mp(l_)), s)
        return ops.delay(a - b, 1).astype(np.float32)

    return c.get(f"r2pr58_pxt_{s}_{l_}", f)


@_pr58("__px_ctrl", "Control: mean log price over 21 sessions minus over the 252 before")
def pr58_px_ctrl(p, c):
    return _pr58_px_trend(p, c)


def _pr58_amihud_to(p, c: Ctx) -> np.ndarray:
    """Amihud ratio per unit of turnover: |r| / turnover (no price or size in the scale)."""

    def f():
        to = _pr58_turnover(p, c)
        with np.errstate(invalid="ignore", divide="ignore"):
            a = np.where(to > 0, np.abs(_r(p, c)) / to, np.nan)
        return np.where(np.isfinite(a), a, np.nan).astype(np.float32)

    return c.get("r2pr58_A_to", f)


@_pr58("__ato", "LIQU on |r| / turnover (the Amihud ratio without the market-cap trend)")
def pr58_ato(p, c):
    return ops.delay(_pr58_shock(_pr58_amihud_to(p, c)), 1)


@_pr58("__xpx", "LIQU after removing the price trend, the 21-session return and sum of |r|")
def pr58_xpx(p, c):
    xs = [_pr58_px_trend(p, c)] + _pr58_rets(p, c, 21)
    return _cs_resid(_pr58_liqu(p, c, "d"), xs, c.univ).astype(np.float32)


# PR58, fourth round: after the price trend, the Amihud LIQU keeps 0.2-0.4 (__xpx 0.55 / 0.45);
# the turnover change (__to) is the cleanest liquidity reading (P&L -0.23 with the price
# trend). Turnover also rises with |r| (attention); these isolate a volume shock without a
# price move, and blend the two clean readings.


@_pr58("__to_xpx", "As __to, after removing the price trend, the 21-session return and sum of |r|")
def pr58_to_xpx(p, c):
    xs = [_pr58_px_trend(p, c)] + _pr58_rets(p, c, 21)
    return _cs_resid(_pr58_vol_chg(_pr58_turnover(p, c)), xs, c.univ).astype(np.float32)


# PR58, fifth round: the 63-session turnover change (__to63) is the strongest reading and flat
# across half-lives. These test whether it is the share count in the market cap (dollar-volume
# change net of the price trend), the extended-hours and auction volume in the daily bar
# (09:30-15:30 minute-bar volume), attention (net of |r|), the window plateau, and a blend
# with the price-free Amihud shock.


def _pr58_turnover_reg(p, c: Ctx) -> np.ndarray:
    """As ``_pr58_turnover`` with the 09:30-15:30 minute-bar dollar volume (volume_1530 x
    vwap_1530) of each session in place of the daily bar's."""

    def f():
        mc = ops.delay(ops.ffill(np.asarray(c.fund("mcap"), dtype=np.float64), 70), 1)
        dv = c.snap("volume_1530") * c.snap("vwap_1530")
        with np.errstate(invalid="ignore", divide="ignore"):
            v = np.where(mc > 0, dv / mc, np.nan)
        return np.where(np.isfinite(v), np.clip(v, 0.0, 0.5), np.nan).astype(np.float32)

    return c.get("r2pr58_to_reg", f)


@_pr58(
    "__to63_reg", "As __to63 on 09:30-15:30 minute-bar dollar volume (no extended hours or auction)"
)
def pr58_to63_reg(p, c):
    return _pr58_vol_chg(_pr58_turnover_reg(p, c), 63, 252)


@_pr58("__to126", "ln(mean turnover over 126 sessions / over the 252 before)")
def pr58_to126(p, c):
    return _pr58_vol_chg(_pr58_turnover(p, c), 126, 252)


@_pr58(
    "__to63_xpx",
    "As __to63, after removing the 63-session price trend, 63-session return and sum of |r|",
)
def pr58_to63_xpx(p, c):
    xs = [_pr58_px_trend(p, c, 63)] + _pr58_rets(p, c, 63)
    return _cs_resid(_pr58_vol_chg(_pr58_turnover(p, c), 63, 252), xs, c.univ).astype(np.float32)


@_pr58(
    "__dv63_xpx",
    "ln(mean dv over 63 sessions / over the 252 before) after removing the price trend",
)
def pr58_dv63_xpx(p, c):
    return _cs_resid(_pr58_vol_chg(p.dv, 63, 252), [_pr58_px_trend(p, c, 63)], c.univ).astype(
        np.float32)  # fmt: skip


@_pr58(
    "__mix", "Mean of the ranks of __to63 and __xpx (turnover shock and price-free Amihud shock)"
)
def pr58_mix(p, c):
    a = c.rank(_pr58_vol_chg(_pr58_turnover(p, c), 63, 252))
    xs = [_pr58_px_trend(p, c)] + _pr58_rets(p, c, 21)
    b = c.rank(_cs_resid(_pr58_liqu(p, c, "d"), xs, c.univ).astype(np.float32))
    return np.where(np.isfinite(a) & np.isfinite(b), 0.5 * (a + b), np.nan).astype(np.float32)


# PR58, sixth round: the dollar-volume change net of the price trend (__dv63_xpx) is the best
# and cleanest reading (uncorrelated with 1-month reversal, the price trend and both
# liquidity levels). Plateau over the window, and the catalogue's half S prediction.


def _pr58_dv_xpx(p, c: Ctx, s: int) -> np.ndarray:
    """ln(mean dv over s sessions / over the 252 before) net of the price trend over the same
    windows (cross-sectional OLS among the universe), through t-1."""
    return _cs_resid(_pr58_vol_chg(p.dv, s, 252), [_pr58_px_trend(p, c, s)], c.univ).astype(
        np.float32)  # fmt: skip


@_pr58("__dv21_xpx", "As __dv63_xpx with a 21-session current window (plateau)")
def pr58_dv21_xpx(p, c):
    return _pr58_dv_xpx(p, c, 21)


@_pr58("__dv126_xpx", "As __dv63_xpx with a 126-session current window (plateau)")
def pr58_dv126_xpx(p, c):
    return _pr58_dv_xpx(p, c, 126)


@_pr58("__dv63_xpx_half_s", "__dv63_xpx in the less liquid half only (ranks 1,001-2,000)",
       gated=True)  # fmt: skip
def pr58_dv63_xpx_half_s(p, c):
    small = ops.delay(c.liq_rank(63), 1) < 0
    return ops.gate(_pr58_dv_xpx(p, c, 63), small, hold=5)
