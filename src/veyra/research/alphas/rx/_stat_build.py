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
- :func:`distance_signal` - Gatev distance-method pairs (closest normalised price paths).
- :func:`leader_graph` - within-industry edges from every name to the industry's leaders by
  dollar volume or trade count (B1/B2).
- :func:`lag_beta_signal` - Dimson lag-beta catch-up: coefficient of r_i,t on a lagged
  aggregate (market, industry, peers) times the aggregate's latest return (B2/B15).
- :func:`industry_var_signal` - shrunk VAR of industry residual returns (B16).
"""

from __future__ import annotations

import numpy as np

from veyra.research import ops, relations
from veyra.research.pairs import Params as PairParams
from veyra.research.pairs import _ffill, engle_granger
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
            Lg = _ffill(L[:, idx])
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


def distance_signal(p: Panel, start: int, window: int = 252, k: int = 5, every: int = 21,
                    same_ind: bool = False, R: np.ndarray | None = None) -> np.ndarray:  # fmt: skip
    """(T, N) Gatev distance-method pairs: each stock's ``k`` partners with the smallest sum
    of squared differences of the normalised cumulative (log) return path over the trailing
    ``window``; signal = mean over partners of (spread_t - mean) / sd, spreads measured from
    the start of the formation window (positive = rich vs partners)."""
    lr = np.log1p(p.ret) if R is None else R
    out = np.full((p.T, p.N), np.nan)
    for f in range(max(start, window), p.T, every):
        cols = np.flatnonzero(p.primary[f])
        X = lr[f - window + 1 : f + 1, cols]
        ok = np.isfinite(X).sum(axis=0) >= window - 20
        cols, X = cols[ok], np.nan_to_num(X[:, ok])
        P = np.cumsum(X, axis=0)  # (W, n) normalised path
        # SSD_ij = sum_t (P_i - P_j)^2
        sq = (P * P).sum(axis=0)
        D = sq[:, None] + sq[None, :] - 2 * P.T @ P
        if same_ind:
            g = p.sic2[f, cols]
            D = np.where(g[:, None] == g[None, :], D, np.nan)
        src, dst, _ = relations.topk_from_matrix(D, np.arange(cols.size), k, largest=False)
        S = P[:, src] - P[:, dst]  # (W, edges) spread path in formation
        mu, sd = S.mean(axis=0), S.std(axis=0)
        base = P[-1] * 0  # spread continues from the last formation value
        t1 = min(f + every, p.T)
        fwd = np.nan_to_num(lr[f + 1 : t1, cols])
        Pf = P[-1] + np.cumsum(fwd, axis=0) if fwd.size else np.empty((0, cols.size))
        Pall = np.vstack([P[-1:] + base, Pf])  # rows f .. t1-1
        Sf = Pall[:, src] - Pall[:, dst]
        z = (Sf - mu) / np.where(sd > 0, sd, np.nan)
        num = np.zeros((t1 - f, cols.size))
        cnt = np.zeros((t1 - f, cols.size))
        for r_ in range(t1 - f):
            np.add.at(num[r_], src, np.nan_to_num(z[r_]))
            np.add.at(cnt[r_], src, np.isfinite(z[r_]))
        with np.errstate(invalid="ignore", divide="ignore"):
            out[f:t1, cols] = np.where(cnt > 0, num / cnt, np.nan)
    # names that left the universe mid-block keep NaN returns -> handled by the evaluator mask
    return out


def leader_graph(p: Panel, attn: np.ndarray, start: int, top: float = 0.3, every: int = 21,
                 group: np.ndarray | None = None, min_group: int = 5,
                 name: str = "leaders") -> relations.Graph:  # fmt: skip
    """Edges from every name of a group to the group's leaders: the top ``top`` share by
    ``attn`` (e.g. 63-session mean dollar volume) at the rebuild row; weight = attn. Leaders
    get edges to the other leaders too (excluding themselves)."""
    grp = p.sic2 if group is None else group

    def fn(t, cols):
        g = grp[t, cols]
        a = attn[t, cols]
        src, dst, w = [], [], []
        for gg in np.unique(g[g >= 0]):
            m = np.flatnonzero((g == gg) & np.isfinite(a))
            if m.size < min_group:
                continue
            nl = max(1, int(round(top * m.size)))
            lead = m[np.argsort(-a[m])[:nl]]
            for i in m:
                ld = lead[lead != i]
                src.append(np.full(ld.size, cols[i]))
                dst.append(cols[ld])
                w.append(a[ld])
        if not src:
            return np.empty(0, np.int64), np.empty(0, np.int64), np.empty(0)
        return np.concatenate(src), np.concatenate(dst), np.concatenate(w)

    return relations.from_rows(p, name, fn, every=every, start_row=start, first_row=63)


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


def industry_var_signal(p: Panel, ind_ret: np.ndarray, sic: np.ndarray, start: int,
                        h: int = 21, window: int = 756, lam: float = 10.0,
                        every: int = 21) -> np.ndarray:  # fmt: skip
    """B16: each stock gets its industry's predicted next-``h`` return from a ridge VAR of
    non-overlapping ``h``-session industry residual returns (market removed) over the last
    ``window`` sessions. ``ind_ret`` (T, G) industry daily returns with columns = SIC2
    codes 0..G-1 (NaN = absent)."""
    T, G = ind_ret.shape
    out = np.full((T, p.N), np.nan)
    for t in range(max(start, window), T, every):
        Y = ind_ret[t - window + 1 : t + 1]
        okg = np.isfinite(Y).mean(axis=0) > 0.95
        gs = np.flatnonzero(okg)
        if gs.size < 10:
            continue
        Yg = np.nan_to_num(Y[:, gs])
        Yg = Yg - Yg.mean(axis=1, keepdims=True)  # residual to the industry average
        n = Yg.shape[0] // h
        A = Yg[Yg.shape[0] - n * h :].reshape(n, h, gs.size).sum(axis=1)  # (n, g)
        Xl, Yn = A[:-1], A[1:]
        Xc = Xl - Xl.mean(axis=0)
        Yc = Yn - Yn.mean(axis=0)
        sc = Xc.std(axis=0)
        sc = np.where(sc > 0, sc, 1.0)
        Xs = Xc / sc
        Bm = np.linalg.solve(Xs.T @ Xs + lam * np.eye(gs.size), Xs.T @ Yc)  # (g, g)
        t1 = min(t + every, T)
        for s in range(t, t1):
            cur = np.nan_to_num(ind_ret[s - h + 1 : s + 1, gs]).sum(axis=0)
            cur = cur - cur.mean()
            pred = ((cur - Xl.mean(axis=0)) / sc) @ Bm
            full = np.full(max(G, 100), np.nan)
            full[gs] = pred
            si = sic[s].astype(np.int64)
            out[s] = np.where(si >= 0, full[np.clip(si, 0, None)], np.nan)
    return out


def industry_returns(p: Panel, lr: np.ndarray, sic: np.ndarray, start: int) -> np.ndarray:
    """(T, 100) equal-weighted mean log return of each SIC2 group's primary members (>= 3)."""
    out = np.full((p.T, 100), np.nan)
    for t in range(start, p.T):
        m = p.primary[t] & np.isfinite(lr[t]) & (sic[t] >= 0)
        if not m.any():
            continue
        g = sic[t, m].astype(np.int64)
        s = np.bincount(g, weights=lr[t, m], minlength=100)
        c = np.bincount(g, minlength=100)
        with np.errstate(invalid="ignore", divide="ignore"):
            out[t] = np.where(c >= 3, s / c, np.nan)
    return out
