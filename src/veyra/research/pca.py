"""Residual mean reversion against statistical factors (after Avellaneda and Lee, 2010).

At the close of each session t, for the members that are tradable that day:
1. Standardize each stock's returns over the last ``window`` sessions and take the top
   ``n_factors`` principal components of their correlation matrix. Eigenportfolio k holds
   ``v_k[i] / sd[i]`` of stock i; its return series is a factor.
2. Regress each stock's last ``resid_window`` returns on the factors. The cumulative residual
   X is modelled as an Ornstein-Uhlenbeck process, fitted as an AR(1): X[n+1] = a + b X[n].
   Mean-reversion speed kappa = -ln(b) * 252; equilibrium m = a / (1 - b); equilibrium
   standard deviation sd_eq = sqrt(var(noise) / (1 - b^2)).
3. The s-score is (X_last - (m - mean m)) / sd_eq. A stock whose residual has fallen
   (s < -s_open) is bought, one that has risen (s > s_open) is sold; a long closes when
   s > -s_close_long, a short when s < s_close_short. Only stocks with kappa > kappa_min
   (residuals revert within about a month) open positions.
4. Portfolio construction (``hedge``):
   - ``"dollar"``: equal weights, half the capital long and half short;
   - ``"market"``: equal weights, each position hedged with its exposure to the first
     eigenportfolio (the market factor);
   - ``"factors"``: each position hedged with its exposure to every factor, as in the paper.
     The hedges spread small weights over all members, which dilutes the signal names and
     adds turnover.

Everything at row t uses rows up to t only.
"""

from __future__ import annotations

import logging
from dataclasses import asdict, dataclass

import numpy as np

from veyra.research.panel import Panel

log = logging.getLogger(__name__)


@dataclass(frozen=True)
class Params:
    window: int = 252  # sessions for the correlation matrix
    n_factors: int = 15
    resid_window: int = 60  # sessions for the residual regression and OU fit
    min_obs: int = 200  # returns needed in the correlation window to trade a stock
    kappa_min: float = 252 / 30  # mean reversion within about 30 sessions
    s_open: float = 1.25
    s_close_long: float = 0.5
    s_close_short: float = 0.75
    hedge: str = "dollar"  # "dollar", "market" or "factors"
    min_names: int = 50  # gross exposure is n / min_names below this many positions

    def describe(self) -> dict:
        return asdict(self)


def scores(R: np.ndarray, params: Params) -> dict[str, np.ndarray]:
    """s-scores for the columns of R, a (window, n) block of returns ending at the decision
    session (NaN = no bar). Columns without ``min_obs`` returns come back invalid."""
    W, n = R.shape
    ok = np.isfinite(R).sum(axis=0) >= params.min_obs
    Rz = np.where(np.isfinite(R), R, 0.0)
    mu = np.nanmean(np.where(ok, R, np.nan), axis=0) if ok.any() else np.zeros(n)
    mu = np.where(ok, np.nan_to_num(mu), 0.0)
    sd = np.sqrt(np.nanmean(np.where(np.isfinite(R), (R - mu) ** 2, np.nan), axis=0))
    sd = np.where(ok & (sd > 0), sd, 1.0)
    Y = np.where(np.isfinite(R) & ok, (R - mu) / sd, 0.0)

    k = min(params.n_factors, int(ok.sum()) - 1, W - 1)
    _, _, Vt = np.linalg.svd(Y / np.sqrt(W - 1), full_matrices=False)
    Q = np.where(ok, Vt[:k] / sd, 0.0)  # (k, n) eigenportfolio weights
    F = Rz @ Q.T  # (W, k) factor returns

    L = params.resid_window
    X = np.column_stack([np.ones(L), F[-L:]])
    coef, *_ = np.linalg.lstsq(X, Rz[-L:], rcond=None)  # (k + 1, n)
    E = Rz[-L:] - X @ coef
    Xc = np.cumsum(E, axis=0)

    x, y = Xc[:-1], Xc[1:]
    xm, ym = x.mean(axis=0), y.mean(axis=0)
    sxx = ((x - xm) ** 2).sum(axis=0)
    b = np.divide(((x - xm) * (y - ym)).sum(axis=0), sxx, out=np.zeros(n), where=sxx > 0)
    a = ym - b * xm
    zeta = y - a - b * x
    var_z = zeta.var(axis=0)
    with np.errstate(divide="ignore", invalid="ignore"):
        kappa = -np.log(b) * 252
        valid = ok & (b > 0) & (b < 1) & (kappa > params.kappa_min) & (var_z > 0)
        m = np.where(valid, a / (1 - b), 0.0)
        sd_eq = np.where(valid, np.sqrt(var_z / (1 - b**2)), np.nan)
    m_c = m - (m[valid].mean() if valid.any() else 0.0)
    s = np.where(valid, (Xc[-1] - m_c) / sd_eq, np.nan)
    return {"s": s, "valid": valid, "kappa": kappa, "Q": Q, "beta": coef[1:], "ok": ok}


def weights(
    p: Panel, params: Params = Params(), start_row: int | None = None, end_row: int | None = None
) -> tuple[np.ndarray, dict]:
    """Target weights (T, N); rows before ``start_row`` are zero."""
    start = max(params.window - 1, start_row or 0)
    end = p.T - 1 if end_row is None else end_row
    Wt = np.zeros((p.T, p.N))
    state = np.zeros(p.N, dtype=np.int8)
    n_valid = []
    for t in range(start, end + 1):
        cols = np.flatnonzero(p.primary[t])
        state[~p.primary[t]] = 0  # not tradable today: close
        if len(cols) == 0:
            continue
        sc = scores(p.ret[t - params.window + 1 : t + 1, cols], params)
        s, valid, ok = sc["s"], sc["valid"], sc["ok"]
        n_valid.append(int(valid.sum()))
        st = state[cols].copy()
        st[~ok] = 0
        with np.errstate(invalid="ignore"):
            # Positions in names whose fit is no longer mean reverting are closed.
            st[(st != 0) & ~valid] = 0
            st[(st == 1) & (s > -params.s_close_long)] = 0
            st[(st == -1) & (s < params.s_close_short)] = 0
            st[(st == 0) & valid & (s < -params.s_open)] = 1
            st[(st == 0) & valid & (s > params.s_open)] = -1
        state[cols] = st
        if not st.any():
            continue
        w = st.astype(np.float64)
        if params.hedge == "dollar":
            half = params.min_names / 2
            w = np.where(w > 0, 0.5 / max((w > 0).sum(), half), 0.0) - np.where(
                w < 0, 0.5 / max((w < 0).sum(), half), 0.0
            )
            Wt[t, cols] = w
            continue
        if params.hedge == "market":
            w = w - np.outer(sc["Q"][0], sc["beta"][0]) @ w
        elif params.hedge == "factors":
            w = w - sc["Q"].T @ (sc["beta"] @ w)
        else:
            raise ValueError(params.hedge)
        Wt[t, cols] = w / max(np.abs(w).sum(), params.min_names)
    info = {"mean_valid_names": float(np.mean(n_valid)) if n_valid else 0.0}
    return Wt, info
