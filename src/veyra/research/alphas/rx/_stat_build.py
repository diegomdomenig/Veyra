"""Builders for the price-learned relationship alphas (``rx/stat.py``).

Everything here is point in time: a quantity at row t uses panel rows up to and including t.
Statistical graphs are re-estimated every ``every`` sessions (default 21) from a trailing
window and applied unchanged until the next rebuild.

- :func:`pca_resid` - daily statistical-factor residual returns: every ``every`` sessions the
  top ``k`` principal components of the trailing ``window`` correlation matrix are estimated;
  each following day's cross-section of returns is regressed on those loadings.
- :func:`leadlag_graph` - follower -> leader edges from lagged cross-correlations
  (corr(r_i,t, r_j,t-1)), optionally only where the lead is asymmetric (B3).
- :func:`coint_signal` - cointegrated within-industry pairs (``veyra.research.pairs``
  Engle-Granger), each stock's mean spread z-score across its pairs.
- :func:`lag_beta_signal` - Dimson lag-beta catch-up: coefficient of r_i,t on a lagged
  aggregate (market, industry, peers) times the aggregate's latest return (B2/B15).
"""

from __future__ import annotations

import numpy as np

from veyra.research import ops, relations
from veyra.research.pairs import Params as PairParams
from veyra.research.pairs import engle_granger
from veyra.research.panel import Panel


def pca_resid(p: Panel, R: np.ndarray, start: int, window: int = 252, k: int = 15,
              every: int = 21, min_obs: int = 200) -> np.ndarray:  # fmt: skip
    """(T, N) statistical-factor residual of R (NaN before ``start + window``)."""
    out = np.full(R.shape, np.nan)
    t0 = max(start, window - 1)
    for t in range(t0, p.T, every):
        cols = np.flatnonzero(p.primary[t])
        X = R[t - window + 1 : t + 1, cols]
        ok = np.isfinite(X).sum(axis=0) >= min_obs
        cols, X = cols[ok], X[:, ok]
        if cols.size < 50:
            continue
        mu = np.nanmean(X, axis=0)
        sd = np.nanstd(X, axis=0)
        sd = np.where(sd > 0, sd, 1.0)
        Z = np.where(np.isfinite(X), (X - mu) / sd, 0.0)
        _, sv, Vt = np.linalg.svd(Z, full_matrices=False)
        B = (Vt[:k] * sd).T  # (n, k) loadings in return units
        t1 = min(t + every, p.T)
        for s in range(t, t1):
            y = R[s, cols]
            m = np.isfinite(y) & p.primary[s, cols]
            if m.sum() < k + 20:
                continue
            A = np.column_stack([np.ones(m.sum()), B[m]])
            coef, *_ = np.linalg.lstsq(A, y[m], rcond=None)
            out[s, cols[m]] = y[m] - A @ coef
    return out


def leadlag_graph(p: Panel, R: np.ndarray, start: int, window: int = 252, k: int = 10,
                  every: int = 21, mode: str = "lag", within: np.ndarray | None = None,
                  min_obs: int = 200, name: str = "leadlag") -> relations.Graph:  # fmt: skip
    """Edges follower i -> leader j with the largest lagged correlation corr(r_i,t, r_j,t-1)
    (``mode="lag"``) or the largest asymmetry corr(r_i,t, r_j,t-1) - corr(r_j,t, r_i,t-1)
    (``mode="asym"``). ``within`` (T, N) int group labels restrict leaders to the same group
    (as of the rebuild row); weight = the lagged correlation (asymmetry for ``asym``)."""

    def fn(t, cols):
        X = R[t - window + 1 : t + 1, cols]
        ok = np.isfinite(X).sum(axis=0) >= min_obs
        c = cols[ok]
        X = X[:, ok]
        mu = np.nanmean(X, axis=0)
        sd = np.nanstd(X, axis=0)
        Z = np.where(np.isfinite(X), (X - mu) / np.where(sd > 0, sd, np.nan), 0.0)
        Z = np.nan_to_num(Z)
        n = Z.shape[0] - 1
        L = Z[1:].T @ Z[:-1] / n  # L[i, j] = corr(r_i,t, r_j,t-1)
        S = L - L.T if mode == "asym" else L
        if within is not None:
            g = within[t, c]
            S = np.where((g[:, None] == g[None, :]) & (g[:, None] >= 0), S, np.nan)
        return relations.topk_from_matrix(S, c, k, min_value=0.0)

    return relations.from_rows(p, name, fn, every=every, start_row=start, first_row=window)


def coint_signal(p: Panel, start: int, params: PairParams | None = None, every: int = 21,
                 max_pairs: int = 5, hl_max: float = 40.0) -> np.ndarray:  # fmt: skip
    """(T, N) mean over a stock's cointegrated pairs of its signed spread z-score (positive =
    the stock is rich against its partners). Pairs are formed every ``every`` sessions
    within 2-digit SIC on the trailing ``params.window`` log total-return index; a stock
    keeps its ``max_pairs`` most cointegrated partners (lowest ADF t-stat)."""
    prm = params or PairParams(adf_max=-2.86, half_life=(1.0, hl_max))
    out_num = np.zeros((p.T, p.N))
    out_den = np.zeros((p.T, p.N))
    for f in range(max(start, prm.window - 1), p.T, every):
        cand = np.flatnonzero(p.primary[f] & (p.sic2[f] >= 0))
        L = p.logp[f - prm.window + 1 : f + 1]
        R = p.ret[f - prm.window + 2 : f + 1]
        sic = p.sic2[f]
        ys, xs, al, be, sd, ts = [], [], [], [], [], []
        for g in np.unique(sic[cand]):
            idx = cand[sic[cand] == g]
            idx = idx[np.isfinite(L[:, idx]).sum(axis=0) >= prm.min_obs]
            if idx.size < 2:
                continue
            Lg = ops.ffill(L[:, idx])
            keep = np.isfinite(Lg).all(axis=0)
            idx, Lg = idx[keep], Lg[:, keep]
            if idx.size < 2:
                continue
            with np.errstate(invalid="ignore", divide="ignore"):
                C = np.corrcoef(np.nan_to_num(R[:, idx]), rowvar=False)
            a, b = np.triu_indices(idx.size, k=1)
            with np.errstate(invalid="ignore"):
                sel = C[a, b] >= prm.min_corr
            a, b = a[sel], b[sel]
            if a.size == 0:
                continue
            ab = engle_granger(Lg[:, a], Lg[:, b])
            ba = engle_granger(Lg[:, b], Lg[:, a])
            flip = ba["t"] < ab["t"]
            r = {kk: np.where(flip, ba[kk], ab[kk]) for kk in ab}
            yy, xx = np.where(flip, b, a), np.where(flip, a, b)
            with np.errstate(invalid="ignore"):
                good = ((r["t"] <= prm.adf_max) & (r["hl"] >= prm.half_life[0])
                        & (r["hl"] <= prm.half_life[1]) & (r["beta"] >= prm.beta_range[0])
                        & (r["beta"] <= prm.beta_range[1]) & (r["sd"] > 0))  # fmt: skip
            ys.append(idx[yy[good]])
            xs.append(idx[xx[good]])
            for lst, kk in ((al, "alpha"), (be, "beta"), (sd, "sd"), (ts, "t")):
                lst.append(r[kk][good])
        if not ys:
            continue
        ys, xs = np.concatenate(ys), np.concatenate(xs)
        al, be, sd, ts = (np.concatenate(v) for v in (al, be, sd, ts))
        # each stock keeps its max_pairs best pairs (as y or x)
        o = np.argsort(ts)
        cnt: dict[int, int] = {}
        keep = np.zeros(ys.size, dtype=bool)
        for q in o:
            y, x = int(ys[q]), int(xs[q])
            if cnt.get(y, 0) < max_pairs or cnt.get(x, 0) < max_pairs:
                keep[q] = True
                cnt[y] = cnt.get(y, 0) + 1
                cnt[x] = cnt.get(x, 0) + 1
        ys, xs, al, be, sd = ys[keep], xs[keep], al[keep], be[keep], sd[keep]
        t1 = min(f + every, p.T)
        ly, lx = p.logp[f:t1][:, ys], p.logp[f:t1][:, xs]
        z = (ly - al - be * lx) / sd  # (rows, pairs); positive = y rich vs x
        ok = np.isfinite(z)
        zz = np.where(ok, z, 0.0)
        w = ok.astype(np.float64)
        for rows_i in range(t1 - f):
            np.add.at(out_num[f + rows_i], ys, zz[rows_i])
            np.add.at(out_num[f + rows_i], xs, -zz[rows_i])
            np.add.at(out_den[f + rows_i], ys, w[rows_i])
            np.add.at(out_den[f + rows_i], xs, w[rows_i])
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(out_den > 0, out_num / out_den, np.nan)


def lag_beta_signal(own: np.ndarray, agg: np.ndarray, window: int = 252,
                    halflife: float | None = None) -> np.ndarray:  # fmt: skip
    """Dimson-style catch-up: gamma_i from the rolling regression of r_i,t on agg_t-1 (with
    agg_t as a second regressor, partialled out), times agg_t (or its EWMA). ``agg`` (T,) or
    (T, N)."""
    if agg.ndim == 1:
        agg = np.broadcast_to(agg[:, None], own.shape)
    lag = ops.delay(np.ascontiguousarray(agg), 1)
    # partial out contemporaneous agg: residualise both own and lag on agg (rolling)
    b_own = ops.ts_beta(own, agg, window)
    b_lag = ops.ts_beta(lag, agg, window)
    e_own = own - b_own * agg
    e_lag = lag - b_lag * agg
    gamma = ops.ts_beta(e_own, e_lag, window)
    x = agg if halflife is None else ops.ewm(np.ascontiguousarray(agg), halflife)
    return gamma * x
