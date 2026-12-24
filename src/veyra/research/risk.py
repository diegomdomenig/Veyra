"""Style exposures, factor sets, style neutralisation and factor attribution.

Exposures, each known at the close of session t, z-scored across the universe, clipped at ±3,
missing values set to 0 (a name without history is treated as average). ``exposure(ctx, name,
lag)`` with ``lag`` k z-scores the descriptors of session t-k over the universe of t: the
evaluator neutralises the weights of session t to ``lag = ctx.style_lag`` (1: a weight for t
is decided at 15:30 of t, before its close, decision 1 of docs/alpha_research/decisions.md).
They follow the Barra USE4 style descriptors where our data allows:

- ``beta``: 252-session beta on the equal-weighted market;
- ``vol``: log 63-session volatility of total returns;
- ``resvol``: log 63-session volatility of residual returns (return minus the previous
  session's beta times the market return), orthogonalised to beta and size as in Barra.
  Total volatility is 0.97 correlated with it, so ``barra`` uses ``resvol`` and not ``vol``;
- ``size``: log market capitalisation from EDGAR share counts (``veyra.research.fund``).
  Where it is unknown (about 9% of members: foreign filers, some multi-class companies) it
  is imputed from that session's cross-sectional fit of log market cap on log dollar volume;
- ``dvsize``: log 63-session mean dollar volume, the size proxy used before EDGAR data;
- ``nlsize``: non-linear size, the cube of ``size`` orthogonalised to ``size`` (mid caps
  against both ends);
- ``liquidity``: log share turnover, 63-session mean dollar volume over market cap,
  orthogonalised to ``size`` (0 where market cap is imputed);
- ``mom``: log return from t-251 to t-21 (12-1 momentum);
- ``rev``: log return over the last 5 sessions;
- ``ltrev``: log return from t-755 to t-252 (long-term reversal);
- ``liqtrend``: log of 21- over 252-session mean dollar volume (rising or fading trading);
- ``divyld``: dividends paid over the last 252 sessions, in today's shares, over today's
  close;
- ``btop``: book equity over market cap;
- ``eyield``: trailing-twelve-month earnings and operating cash flow over market cap (the
  mean of the two yields where both are known);
- ``leverage``: liabilities over assets (assets minus equity where liabilities are not
  tagged);
- ``growth``: log change of trailing-twelve-month revenue from a year (252 sessions) earlier.

Fundamental styles are 0 (average) where the company's filings do not give them.

``FACTOR_SETS`` names the sets a score can be neutralised to. ``core`` (beta, volatility,
size) is the library default; ``core_dv`` is the core set before EDGAR data (dollar-volume
size); ``fund`` the fundamental styles; ``barra`` every style except total ``vol`` and
``dvsize``. Neutralisation is chosen with
the evaluator's ``neutral`` string: ``"industry+style"`` uses ``core``,
``"industry+style:barra"`` a named set, ``"industry+style:beta,size"`` an explicit list (and
``market`` in place of ``industry`` for alphas that bet on industries).

``neutralise`` removes industry (2-digit SIC) or market means together with the chosen styles:
by Frisch-Waugh, demeaning the score and the exposures within industries and then regressing
on the exposures equals a regression on industry dummies and exposures.

``factor_returns`` are the daily cross-sectional regression coefficients of returns on the
previous close's ``barra`` exposures (within industries), with the equal-weighted market
return as the first column. ``attribute`` regresses an alpha's daily P&L on all of them.
"""

from __future__ import annotations

import warnings

import numpy as np

from veyra.research import ops
from veyra.research.alphas import Ctx

STYLES = (
    "beta", "vol", "resvol", "size", "dvsize", "nlsize", "liquidity", "mom", "rev", "ltrev",
    "liqtrend", "divyld", "btop", "eyield", "leverage", "growth",
)  # fmt: skip
FACTOR_SETS: dict[str, tuple[str, ...]] = {
    "core": ("beta", "vol", "size"),
    "core_dv": ("beta", "vol", "dvsize"),
    "fund": ("btop", "eyield", "leverage", "growth"),
    "barra": tuple(x for x in STYLES if x not in ("vol", "dvsize")),
}
DEFAULT_SET = "core"
NEUTRAL_STYLES = FACTOR_SETS[DEFAULT_SET]
ATTRIBUTION = FACTOR_SETS["barra"]
FACTORS = ("mkt", *ATTRIBUTION)
# styles orthogonalised to others after standardising, as Barra does
ORTHOGONAL_TO: dict[str, tuple[str, ...]] = {
    "nlsize": ("size",),
    "resvol": ("beta", "size"),
    "liquidity": ("size",),
}
CLIP = 3.0


def factor_set(spec: str | None) -> tuple[str, ...]:
    """Styles named by a set name, a comma-separated list, or None / "" for the default."""
    if not spec:
        return FACTOR_SETS[DEFAULT_SET]
    if spec in FACTOR_SETS:
        return FACTOR_SETS[spec]
    names = tuple(x.strip() for x in spec.split(",") if x.strip())
    bad = [n for n in names if n not in STYLES]
    if bad or not names:
        raise ValueError(
            f"unknown factor set or style {spec!r}; sets: {', '.join(FACTOR_SETS)}; "
            f"styles: {', '.join(STYLES)}"
        )
    return names


def _z(x: np.ndarray, ctx: Ctx) -> np.ndarray:
    z = ops.cs_zscore(x, ctx.univ, clip=CLIP)
    return np.where(ctx.univ, np.nan_to_num(z), np.nan)


def _log_pos(x: np.ndarray) -> np.ndarray:
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where(x > 0, np.log(x), np.nan)


def _trailing_dividends(ctx: Ctx, w: int = 252) -> np.ndarray:
    """Cash dividends over the last w sessions per share as of today (rebased for splits)."""
    p = ctx.p
    split = p.split.astype(np.float64)
    logsplit = np.cumsum(np.log(np.where(split > 0, split, 1.0)), axis=0)
    paid = np.nan_to_num(p.div.astype(np.float64)) * np.exp(logsplit)
    return ops.ts_sum(paid, w, 1) * np.exp(-logsplit)


def _log_mcap(ctx: Ctx) -> np.ndarray:
    """Log market cap; where unknown, the session's cross-sectional fit on log dollar
    volume (over members with both)."""
    lm = _log_pos(ctx.fund("mcap"))
    ldv = _log_pos(ctx.dv_mean(63))
    out = lm.copy()
    for t in range(lm.shape[0]):
        u = ctx.univ[t] & np.isfinite(ldv[t])
        both = u & np.isfinite(lm[t])
        miss = u & ~np.isfinite(lm[t])
        if both.sum() < 30 or not miss.any():
            continue
        b, a = np.polyfit(ldv[t, both], lm[t, both], 1)
        out[t, miss] = a + b * ldv[t, miss]
    return out


def _ratio(num: np.ndarray, den: np.ndarray) -> np.ndarray:
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where(den > 0, num / den, np.nan)


def _fundamental(ctx: Ctx, name: str) -> np.ndarray:
    f = ctx.fund
    if name == "btop":
        return _ratio(f("equity"), f("mcap"))
    if name == "eyield":
        ys = np.stack([_ratio(f("net_income_ttm"), f("mcap")), _ratio(f("cfo_ttm"), f("mcap"))])
        with np.errstate(invalid="ignore"), warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)  # all-NaN means
            return np.nanmean(ys, axis=0)
    if name == "leverage":
        liab = np.where(np.isfinite(f("liabilities")), f("liabilities"), f("assets") - f("equity"))
        return _ratio(liab, f("assets"))
    if name == "growth":
        rev = f("revenue_ttm")
        return _log_pos(_ratio(rev, ops.delay(rev, 252)))
    raise ValueError(f"unknown fundamental style {name!r}")


def _raw(ctx: Ctx, name: str) -> np.ndarray:
    if name == "beta":
        return ctx.beta
    if name == "vol":
        return _log_pos(ctx.vol63)
    if name == "resvol":
        resid = ctx.p.ret - ops.delay(ctx.beta, 1) * ctx.mkt[:, None]
        return _log_pos(ops.ts_std(resid, 63))
    if name == "size":
        return ctx.get("log_mcap", lambda: _log_mcap(ctx))
    if name == "dvsize":
        return _log_pos(ctx.dv_mean(63))
    if name == "liquidity":
        return _log_pos(ctx.dv_mean(63)) - ctx.get("log_mcap", lambda: _log_mcap(ctx))
    if name == "mom":
        return ops.delay(ops.ts_sum(ctx.lr, 231, 150), 21)
    if name == "rev":
        return ops.ts_sum(ctx.lr, 5, 4)
    if name == "ltrev":
        return ops.delay(ops.ts_sum(ctx.lr, 504, 300), 252)
    if name == "liqtrend":
        return _log_pos(ctx.dv_mean(21) / ctx.dv_mean(252))
    if name == "divyld":
        close = ctx.p.close.astype(np.float64)
        with np.errstate(divide="ignore", invalid="ignore"):
            return np.where(close > 0, _trailing_dividends(ctx) / close, np.nan)
    if name in ("btop", "eyield", "leverage", "growth"):
        return _fundamental(ctx, name)
    raise ValueError(f"unknown style {name!r}")


def exposure(ctx: Ctx, name: str, lag: int = 0) -> np.ndarray:
    """(T, N) z-scored exposure to style ``name``, NaN outside the universe. ``lag`` k: row t
    holds the descriptors of session t-k (data through the close of t-k), z-scored and
    orthogonalised over the universe of session t."""

    def f():
        if name == "nlsize":
            raw = exposure(ctx, "size", lag) ** 3
        else:
            raw = _raw(ctx, name)
            if lag:
                raw = ops.delay(raw, lag)
        z = _z(raw, ctx)
        if name in ORTHOGONAL_TO:
            # after clipping, so the clipped tails do not re-correlate it with the others
            X = [exposure(ctx, o, lag) for o in ORTHOGONAL_TO[name]]
            r = ops.cs_neutralize(z, X, ctx.univ)
            with np.errstate(invalid="ignore", divide="ignore"):
                sd = np.nanstd(r, axis=1, keepdims=True)
                z = np.where(ctx.univ, np.nan_to_num(r / np.where(sd > 0, sd, np.nan)), np.nan)
        return z

    return ctx.get(f"style_{name}" if not lag else f"style_{name}_lag{lag}", f)


def by_rows(ctx: Ctx, name: str) -> np.ndarray:
    """``ctx.univ`` or ``ctx.sic`` in C order. The panel is stored column by column; the
    cross-sectional work goes row by row, and reading a row across that layout costs a cache
    miss per name."""
    return ctx.get(f"rows_{name}", lambda: np.ascontiguousarray(getattr(ctx, name)))


NOISE = 1e-6  # about the precision of a float32 score


def _xs_regress(
    y: np.ndarray,
    X: list[np.ndarray],
    mask: np.ndarray,
    groups: np.ndarray | None,
    first_row: int = 0,
) -> tuple[np.ndarray, np.ndarray]:
    """Per row: demean y and every X within groups (or overall), regress y on the X.
    Returns (coefficients (T, k), residuals (T, N), NaN off the mask). The demeaning and the
    regression are in float64 whatever the inputs; the residuals are float32 when y is
    (decision 12).

    A row with fewer than k + 10 names, or no more names than groups and X take up between
    them, gives NaN (no view): there the fit is exact, and what is left is rounding noise,
    which ranks and signs would read as a score (the second rule since 2026-12-24). For the
    same reason a residual below ``NOISE`` of the row's largest score is exactly 0: names of an
    industry that all have the same score."""
    T, k = y.shape[0], len(X)
    coef = np.full((T, k), np.nan)
    resid = np.full(y.shape, np.nan, dtype=ops.out_dtype(y))
    for t in range(first_row, T):
        o = np.flatnonzero(mask[t])
        n = len(o)
        if n < k + 10:
            continue
        Y = np.empty((n, k + 1))
        Y[:, 0] = y[t][o]
        tiny = NOISE * np.abs(Y[:, 0]).max()
        for j, x in enumerate(X, 1):
            Y[:, j] = x[t][o]
        if groups is not None:
            g = groups[t][o].astype(np.int64)
            g -= g.min()
            c = np.bincount(g).astype(np.float64)
            if k and n - np.count_nonzero(c) <= k:
                continue
            c[c == 0] = 1.0  # codes between the groups present: never indexed
            for j in range(k + 1):
                s = np.bincount(g, weights=Y[:, j])
                s /= c
                Y[:, j] -= s[g]
        else:
            Y -= Y.mean(axis=0)
        b, *_ = np.linalg.lstsq(Y[:, 1:], Y[:, 0], rcond=None)
        coef[t] = b
        e = Y[:, 0] - Y[:, 1:] @ b
        e[np.abs(e) <= tiny] = 0.0
        resid[t][o] = e
    return coef, resid


def neutralise(
    x: np.ndarray, ctx: Ctx, base: str = "industry", styles: tuple[str, ...] = NEUTRAL_STYLES,
    first_row: int = 0, lag: int | None = None, rows: slice | None = None,
) -> np.ndarray:  # fmt: skip
    """Residual of x after industry (``base="industry"``) or market means and the styles,
    from ``max(ctx.start_row, first_row)`` on (NaN before). The styles are the exposures
    known when row t's weight is decided: ``lag`` sessions old (default ``ctx.style_lag``,
    1 on the close panel, so the close of t never enters the weights of t). With ``rows``
    (a slice of the panel's rows), ``x`` holds only those rows, and so does the result."""
    lag = ctx.style_lag if lag is None else lag
    sl = slice(0, x.shape[0]) if rows is None else rows
    m = by_rows(ctx, "univ")[sl] & np.isfinite(x)
    groups = by_rows(ctx, "sic")[sl] if base == "industry" else None
    X = [exposure(ctx, s, lag)[sl] for s in styles]
    return _xs_regress(x, X, m, groups, max(max(ctx.start_row, first_row) - sl.start, 0))[1]


def factor_returns(ctx: Ctx) -> np.ndarray:
    """(T, 1 + len(ATTRIBUTION)): market return, then the style returns per unit of z-score earned
    on session t by the exposures of session t-1, within industries."""

    def f():
        p = ctx.p
        X = [ops.delay(exposure(ctx, s), 1) for s in ATTRIBUTION]
        univ_prev = np.zeros_like(ctx.univ)
        univ_prev[1:] = ctx.univ[:-1]
        m = univ_prev & np.isfinite(p.ret) & ~p.suspect
        for x in X:
            m &= np.isfinite(x)
        y = np.clip(p.ret, -0.5, 0.5)
        sic_prev = np.full_like(ctx.sic, -1)
        sic_prev[1:] = ctx.sic[:-1]
        coef, _ = _xs_regress(y, X, m, sic_prev, max(ctx.start_row, 1))
        return np.column_stack([ctx.mkt, coef])

    return ctx.get("factor_returns", f)


def attribute(gross: np.ndarray, net: np.ndarray, F: np.ndarray) -> dict:
    """Regress daily gross P&L on the factor returns F (rows aligned). Returns the R², the
    annualised Sharpe of the net P&L with the factor part removed, and the correlation of the
    P&L with each factor."""
    ok = np.isfinite(gross) & np.isfinite(net) & np.isfinite(F).all(axis=1)
    out: dict = {"style_r2": float("nan"), "sharpe_resid_net": float("nan")}
    for name in FACTORS:
        out[f"corr_{name}"] = float("nan")
    if ok.sum() < 60:
        return out
    g, n, X = gross[ok], net[ok], F[ok]
    A = np.column_stack([np.ones(len(g)), X])
    b, *_ = np.linalg.lstsq(A, g, rcond=None)
    fit = X @ b[1:]
    out["style_r2"] = float(1 - np.var(g - fit - b[0]) / np.var(g)) if np.var(g) > 0 else 0.0
    r = n - fit
    sd = r.std(ddof=1)
    out["sharpe_resid_net"] = float(r.mean() / sd * np.sqrt(252)) if sd > 0 else float("nan")
    for j, name in enumerate(FACTORS):
        if X[:, j].std() > 0 and g.std() > 0:
            out[f"corr_{name}"] = float(np.corrcoef(g, X[:, j])[0, 1])
    return out
