"""Phase 4 Avellaneda-Lee PCA residual s-scores as continuous alphas (family A, A13/A14).

Phase 4 traded the s-score with open/close thresholds; here the score itself (minus s) is the
alpha, so the evaluator's smoothing and cost tests apply to it like any other signal.
Variants change the return series the residuals are built from (A1) and gate on the
estimated speed of mean reversion (A14)."""

from __future__ import annotations

import math

import numpy as np

from veyra.research import pca
from veyra.research.alphas.base import Ctx, alpha
from veyra.research.panel import Panel


def _sscores(p: Panel, c: Ctx, R: np.ndarray, key: str) -> dict[str, np.ndarray]:
    def f():
        prm = pca.Params()
        s = np.full((p.T, p.N), np.nan)
        kappa = np.full((p.T, p.N), np.nan)
        for t in range(max(prm.window - 1, c.start_row), p.T):
            cols = np.flatnonzero(p.primary[t])
            if len(cols) < 50:
                continue
            sc = pca.scores(R[t - prm.window + 1 : t + 1, cols], prm)
            s[t, cols] = sc["s"]
            kappa[t, cols] = np.where(sc["valid"], sc["kappa"], np.nan)
        return np.stack([s, kappa])

    out = c.get(key, f)
    return {"s": out[0], "kappa": out[1]}


@alpha("pca_s", "A", "A13", "Minus the Avellaneda-Lee PCA residual s-score (Phase 4 signal)",
       horizon="1-2w")  # fmt: skip
def pca_s(p, c):
    return -_sscores(p, c, p.ret, "pca_ret")["s"]


@alpha("pca_s_id", "A", "A1,A13",
       "Minus the PCA s-score built from intraday (open-to-close) returns", horizon="1-2w")  # fmt: skip
def pca_s_id(p, c):
    return -_sscores(p, c, p.r_id, "pca_id")["s"]


@alpha("pca_s_vwap", "A", "A1,A13",
       "Minus the PCA s-score built from VWAP-to-VWAP returns", horizon="1-2w")  # fmt: skip
def pca_s_vwap(p, c):
    return -_sscores(p, c, p.r_vwap, "pca_vwap")["s"]


@alpha("pca_s_fast", "A", "A13,A14",
       "PCA s-score only where the fitted half-life is at most 10 sessions", horizon="1w")  # fmt: skip
def pca_s_fast(p, c):
    sc = _sscores(p, c, p.ret, "pca_ret")
    kappa_min = 252 * math.log(2) / 10
    return np.where(sc["kappa"] >= kappa_min, -sc["s"], np.nan)
