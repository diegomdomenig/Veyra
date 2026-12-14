"""Sparse cross-sectional lead-lag (Chinco, Clark-Joseph & Ye 2019) at 5 minutes, cheap version.

For each month of the sample years: lagged correlations corr(z_i(t-1), z_j(t)) of residual
5-minute z-scores over the previous 20 sessions (buckets 1-77, fresh prices at both ends);
each target keeps up to M predictors with |t| > T_MIN (a screen in place of LASSO, then OLS
on the kept ones). Out of sample over the month: the prediction of z_j(t+1) from z_i(t)
(pure lead-lag, not tradeable at our latency), and of the tradeable forward return (entry at
bucket t+1's VWAP, exit h buckets later)."""
import clean  # noqa: F401  (clean VWAPs)
import sys, time
import numpy as np, polars as pl
from veyra.research import slots
slots.acquire_slot()
from veyra.research import panel as P
from veyra.research.intraday import bars as B
from veyra.research.intraday.alphas import leadlag as L
p = P.cached()
years = [int(a) for a in sys.argv[1].split(",")]
T_MIN, M, WIN = float(sys.argv[2]) if len(sys.argv) > 2 else 4.0, 5, 20
rows = []
for y in years:
    b = B.load_year(y); c = L.context(b, p)
    z = c.res / (c.lvl[:, None, :] * c.shape[:, :, None])
    ok = c.fresh.copy(); ok[:, 1:] &= c.fresh[:, :-1]
    z = np.where(ok & np.isfinite(z), np.clip(z, -6, 6), 0.0).astype(np.float32)
    z[:, 0] = 0
    z[b.early, B.NB_EARLY:] = 0
    f3 = c.fwd(3); f1 = c.fwd(1)
    months = b.dates.astype("datetime64[M]")
    for mo in np.unique(months):
        dm = np.flatnonzero(months == mo)
        if dm[0] < WIN:
            continue
        tr = np.arange(dm[0] - WIN, dm[0])
        cols = np.flatnonzero(c.mem[dm[0]] & (c.etf_col >= 0))
        X = z[tr][:, 1:76][:, :, cols].reshape(-1, cols.size)  # predictors at t
        Y = z[tr][:, 2:77][:, :, cols].reshape(-1, cols.size)  # targets at t+1
        n = X.shape[0]
        Xs = (X - X.mean(0)) / (X.std(0) + 1e-9); Ys = (Y - Y.mean(0)) / (Y.std(0) + 1e-9)
        Cm = (Xs.T @ Ys) / n  # C[i, j] = corr(x_i(t), y_j(t+1))
        tC = Cm * np.sqrt(n)
        np.fill_diagonal(tC, 0)  # own lag excluded (reversal is another family)
        # each target j: top-M predictors with |t| > T_MIN
        order = np.argsort(-np.abs(tC), axis=0)[:M]  # (M, Nc)
        sel = np.take_along_axis(np.abs(tC), order, axis=0) > T_MIN
        # OOS month
        Xo = z[dm][:, :, cols]  # (dm, 78, Nc)
        pred = np.zeros(Xo.shape, np.float32)
        for q in range(M):
            idx = order[q]
            coef = np.where(sel[q], Cm[idx, np.arange(cols.size)], 0.0)
            pred += Xo[:, :, idx] * coef
        has = sel.any(axis=0)
        nxt = np.zeros_like(Xo); nxt[:, :-1] = Xo[:, 1:]
        for jj in np.flatnonzero(has):
            pass
        P_ = pred[:, 1:76][:, :, has].ravel(); Yn = nxt[:, 1:76][:, :, has].ravel()
        F1 = f1[dm][:, 1:76][:, :, cols[has]].ravel(); F3 = f3[dm][:, 1:76][:, :, cols[has]].ravel()
        m1 = np.isfinite(F1) & (P_ != 0); m3 = np.isfinite(F3) & (P_ != 0)
        rows.append(dict(month=str(mo), targets=int(has.sum()), n_pairs=int(sel.sum()),
                         ic_next=float(np.corrcoef(P_[P_ != 0], Yn[P_ != 0])[0, 1]),
                         ic_f1=float(np.corrcoef(P_[m1], F1[m1])[0, 1]),
                         ic_f3=float(np.corrcoef(P_[m3], F3[m3])[0, 1]),
                         # tradeable spread: mean fwd1 (bp) of top vs bottom 1% predictions
                         top_f1=float(np.mean(F1[m1][P_[m1] > np.quantile(P_[m1], 0.99)]) * 1e4),
                         bot_f1=float(np.mean(F1[m1][P_[m1] < np.quantile(P_[m1], 0.01)]) * 1e4),
                         n_obs=int(m1.sum())))
        print(rows[-1], flush=True)
    del c
pl.DataFrame(rows).write_parquet(f"sparse_{'_'.join(map(str, years))}_{T_MIN}.parquet")
