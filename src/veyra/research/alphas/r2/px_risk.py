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
