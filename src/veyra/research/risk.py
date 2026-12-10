"""Style exposures, factor sets, style neutralisation and factor attribution.

Exposures, each known at the close of session t, z-scored across the universe, clipped at ±3,
missing values set to 0 (a name without history is treated as average). They follow the
Barra USE4 style descriptors where our data allows:

- ``beta``: 252-session beta on the equal-weighted market;
- ``vol``: log 63-session volatility of total returns;
- ``resvol``: log 63-session volatility of residual returns (return minus the previous
  session's beta times the market return), orthogonalised to beta and size as in Barra.
  Total volatility is 0.97 correlated with it, so ``barra`` uses ``resvol`` and not ``vol``;
- ``size``: log 63-session mean dollar volume. Market capitalisation needs share counts we
  do not have reliably before 2016, so this is a size-and-liquidity proxy until EDGAR
  fundamentals arrive;
- ``nlsize``: non-linear size, the cube of ``size`` orthogonalised to ``size`` (mid caps
  against both ends);
- ``mom``: log return from t-251 to t-21 (12-1 momentum);
- ``rev``: log return over the last 5 sessions;
- ``ltrev``: log return from t-755 to t-252 (long-term reversal);
- ``liqtrend``: log of 21- over 252-session mean dollar volume (rising or fading trading);
- ``divyld``: dividends paid over the last 252 sessions, in today's shares, over today's
  close.

Value, earnings yield, leverage and growth join when point-in-time fundamentals do.

``FACTOR_SETS`` names the sets a score can be neutralised to. ``core`` (beta, volatility,
size) is the library default; ``barra`` is every style above except total ``vol``. Neutralisation is chosen with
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

import numpy as np

from veyra.research import ops
from veyra.research.alphas import Ctx

STYLES = ("beta", "vol", "resvol", "size", "nlsize", "mom", "rev", "ltrev", "liqtrend", "divyld")
FACTOR_SETS: dict[str, tuple[str, ...]] = {
    "core": ("beta", "vol", "size"),
    "barra": tuple(x for x in STYLES if x != "vol"),
}
DEFAULT_SET = "core"
NEUTRAL_STYLES = FACTOR_SETS[DEFAULT_SET]
ATTRIBUTION = FACTOR_SETS["barra"]
FACTORS = ("mkt", *ATTRIBUTION)
# styles orthogonalised to others after standardising, as Barra does
ORTHOGONAL_TO: dict[str, tuple[str, ...]] = {"nlsize": ("size",), "resvol": ("beta", "size")}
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
    logsplit = np.cumsum(np.nan_to_num(np.log(np.where(p.split > 0, p.split, 1.0))), axis=0)
    paid = np.nan_to_num(p.div.astype(np.float64)) * np.exp(logsplit)
    return ops.ts_sum(paid, w, 1) * np.exp(-logsplit)


def _raw(ctx: Ctx, name: str) -> np.ndarray:
    if name == "beta":
        return ctx.beta
    if name == "vol":
        return _log_pos(ctx.vol63)
    if name == "resvol":
        resid = ctx.p.ret - ops.delay(ctx.beta, 1) * ctx.mkt[:, None]
        return _log_pos(ops.ts_std(resid, 63))
    if name == "size":
        return _log_pos(ctx.dv_mean(63))
    if name == "nlsize":
        return exposure(ctx, "size") ** 3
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
    raise ValueError(f"unknown style {name!r}")


def exposure(ctx: Ctx, name: str) -> np.ndarray:
    def f():
        z = _z(_raw(ctx, name), ctx)
        if name in ORTHOGONAL_TO:
            # after clipping, so the clipped tails do not re-correlate it with the others
            r = ops.cs_neutralize(z, [exposure(ctx, o) for o in ORTHOGONAL_TO[name]], ctx.univ)
            with np.errstate(invalid="ignore", divide="ignore"):
                sd = np.nanstd(r, axis=1, keepdims=True)
                z = np.where(ctx.univ, np.nan_to_num(r / np.where(sd > 0, sd, np.nan)), np.nan)
        return z

    return ctx.get(f"style_{name}", f)


def _xs_regress(
    y: np.ndarray,
    X: list[np.ndarray],
    mask: np.ndarray,
    groups: np.ndarray | None,
    first_row: int = 0,
) -> tuple[np.ndarray, np.ndarray]:
    """Per row: demean y and every X within groups (or overall), regress y on the X.
    Returns (coefficients (T, k), residuals (T, N), NaN off the mask)."""
    T, k = y.shape[0], len(X)
    coef = np.full((T, k), np.nan)
    resid = np.full(y.shape, np.nan)
    for t in range(first_row, T):
        o = mask[t]
        n = int(o.sum())
        if n < k + 10:
            continue
        Y = np.column_stack([y[t, o]] + [x[t, o] for x in X])
        if groups is not None:
            g = groups[t, o].astype(np.int64)
            g -= g.min()
            c = np.bincount(g).astype(np.float64)
            for j in range(k + 1):
                Y[:, j] -= (np.bincount(g, weights=Y[:, j]) / c)[g]
        else:
            Y -= Y.mean(axis=0)
        b, *_ = np.linalg.lstsq(Y[:, 1:], Y[:, 0], rcond=None)
        coef[t] = b
        resid[t, o] = Y[:, 0] - Y[:, 1:] @ b
    return coef, resid


def neutralise(
    x: np.ndarray, ctx: Ctx, base: str = "industry", styles: tuple[str, ...] = NEUTRAL_STYLES
) -> np.ndarray:
    """Residual of x after industry (``base="industry"``) or market means and the styles."""
    m = ctx.univ & np.isfinite(x)
    groups = ctx.sic if base == "industry" else None
    X = [exposure(ctx, s) for s in styles]
    return _xs_regress(x, X, m, groups, ctx.start_row)[1]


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
