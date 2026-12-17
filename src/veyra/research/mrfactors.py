"""Momentum and short-term reversal factor returns, for the residual Sharpe of an alpha
(decision 11 of docs/alpha_research/decisions.md).

Each factor is a rank long-short portfolio built exactly as the evaluator builds an alpha's
unsmoothed book (``evaluate.prepare`` then ``evaluate.weights`` at half-life 0), under the
same neutralisation as the version being judged, so that the alpha and the factors are
measured in the same units (gross 1, half long, half short):

- ``mom``: 12-1 month momentum, the log return from t-252 to t-22 (the classic 12-1 window,
  ending one session earlier because a weight of t is decided at 15:30 of t, before its
  close);
- ``rev``: 5-day short-term reversal, minus the log return from t-5 to t-1.

Both use daily closes through t-1 only. Row t of a factor return is ``sum(w[t-1] * ret[t])``,
the same accounting as the alpha's gross P&L (``backtest.run``). The rows are computed once
per panel and neutralisation and kept in the derived disk cache (keys ``mrfactor_*``).

``resid`` regresses an alpha's daily gross P&L on the two factor returns (with an intercept)
and reports the betas, the R² and the annualised Sharpe of the P&L with the factor part
removed (the intercept, which is the alpha's own mean, is kept).
"""

from __future__ import annotations

import re

import numpy as np

from veyra.research import ops, risk
from veyra.research.alphas import Ctx

KINDS = ("mom", "rev")
ANN = 252


def _key(kind: str, neutral: str) -> str:
    return f"mrfactor_{kind}_{re.sub(r'[^A-Za-z0-9]+', '_', neutral)}"


def score(ctx: Ctx, kind: str) -> np.ndarray:
    """(T, N) raw factor score of row t, from closes through t-1 (larger = buy)."""
    if kind == "mom":
        return ops.delay(ops.ts_sum(ctx.lr, 231, 150), 22)
    if kind == "rev":
        return -ops.delay(ops.ts_sum(ctx.lr, 5, 4), 1)
    raise ValueError(f"unknown factor {kind!r}")


def _neutralise(x: np.ndarray, ctx: Ctx, neutral: str) -> np.ndarray:
    """``evaluate.neutralise`` (kept here so the derived cache's code signature covers it)."""
    base, plus, rest = neutral.partition("+")
    if plus:
        return risk.neutralise(x, ctx, base, risk.factor_set(rest.partition(":")[2]))
    m = ctx.univ & np.isfinite(x)
    if base == "industry":
        return ops.cs_demean(x, m, ctx.sic)
    return ops.cs_demean(x, m)


def weights(ctx: Ctx, kind: str, neutral: str) -> np.ndarray:
    """(T, N) unsmoothed rank long-short weights of the factor, gross 1: ranked over the
    universe, neutralised, neutralised again and scaled, as ``evaluate.weights`` at h=0."""
    lay = ops.Packed(ctx.univ)
    raw = score(ctx, kind)
    m = ctx.univ & np.isfinite(raw)
    rk = ops.cs_rank(lay.gather(raw), lay.gather(m, False)).astype(ctx.float_dtype, copy=False)
    x = _neutralise(lay.scatter(rk), ctx, neutral)
    x = np.where(ctx.univ, x, np.nan)
    return ops.cs_scale(_neutralise(x, ctx, neutral), 1.0)


def returns(ctx: Ctx, neutral: str) -> np.ndarray:
    """(T, 2) daily gross returns of the ``mom`` and ``rev`` factor portfolios under
    ``neutral``; NaN before the context's start row and while a book is empty."""

    def build(kind):
        def f():
            w = weights(ctx, kind, neutral)
            r = np.nan_to_num(ctx.p.ret)
            out = np.full(r.shape[0], np.nan)
            # summed in float64 (decision 12: P&L in double precision on a float32 panel)
            kw = {} if w.dtype == r.dtype == np.float64 else {"dtype": np.float64}
            out[1:] = np.einsum("ij,ij->i", w[:-1], r[1:], **kw)
            out[1:][~(w[:-1] != 0).any(axis=1)] = np.nan  # no book yet (warm-up)
            out[: max(ctx.start_row, 1)] = np.nan
            return out

        return ctx.get(_key(kind, neutral), f)

    return np.column_stack([build(k) for k in KINDS])


def resid(g: np.ndarray, F: np.ndarray) -> dict:
    """Regress daily gross P&L ``g`` on the factor returns ``F`` (rows aligned, columns
    ``KINDS``) with an intercept. ``mr_beta_<kind>``, ``mr_r2`` and ``mr_resid_sharpe``: the
    annualised Sharpe of ``g`` minus the fitted factor part."""
    out = {f"mr_beta_{k}": float("nan") for k in KINDS}
    out.update(mr_r2=float("nan"), mr_resid_sharpe=float("nan"))
    ok = np.isfinite(g) & np.isfinite(F).all(axis=1)
    if ok.sum() < 60 or np.var(g[ok]) == 0:
        return out
    y, X = g[ok], F[ok]
    A = np.column_stack([np.ones(len(y)), X])
    b, *_ = np.linalg.lstsq(A, y, rcond=None)
    r = y - X @ b[1:]
    out.update({f"mr_beta_{k}": float(b[1 + j]) for j, k in enumerate(KINDS)})
    out["mr_r2"] = float(1 - np.var(r - b[0]) / np.var(y))
    sd = r.std(ddof=1)
    out["mr_resid_sharpe"] = float(r.mean() / sd * np.sqrt(ANN)) if sd > 0 else float("nan")
    return out
