"""Walk-forward linear score of the fade's gross return (expanding window, train on years < y)."""
import sys
from common import *
target = sys.argv[1] if len(sys.argv) > 1 else "g_close"
ev = load_moves()
P = ev.filter((pl.col("rec") | pl.col("cal")) & NONEWS)
F = {
  "move_dsig": pl.col("move_dsig").clip(0, 2),
  "log_vs3": pl.col("vs3").clip(0.05, 20).log(),
  "log_ts3": pl.col("ts3").clip(0.2, 5).log(),
  "log_vs_pre": pl.col("vs_pre").clip(0.05, 20).log(),
  "early": (pl.col("bucket") <= 8).cast(pl.Float64),
  "late": (pl.col("bucket") >= 36).cast(pl.Float64),
  "liq": pl.col("liq_rank") / 1000,
  "gap_s": pl.col("gap_s").clip(-4, 4),
  "pre_zs": pl.col("pre_zs").clip(-4, 4),
  "ret1_zs": pl.col("ret1_zs").clip(-4, 4),
  "ret5_zs": pl.col("ret5_zs").clip(-4, 4),
  "quiet3": (pl.col("news_prev3_any") == 0).cast(pl.Float64),
  "no_pre": (pl.col("pre_vol") == 0).cast(pl.Float64),
  "spy_z3s": pl.col("spy_z3s").clip(-4, 4),
  "sec_z3s": pl.col("sec_z3s").clip(-4, 4),
  "zsecs": pl.col("zsecs").clip(-8, 8),
  "z1s": pl.col("z1s").clip(-8, 8),
  "spy_rvday": pl.col("spy_rvday").clip(0, 5),
  "vix": pl.col("vix").clip(0, 50) / 10,
  "breadth": pl.col("breadth").clip(0, 0.2) * 10,
  "roib_s": pl.col("roib_s").fill_nan(0).fill_null(0),
  "pofi_s": pl.col("pofi_s").fill_nan(0).fill_null(0),
  "ofi30_s": pl.col("ofi30_s").fill_nan(0).fill_null(0),
  "sd_d": pl.col("sd_d").clip(0, 0.08) * 100,
}
X = P.select(**{k: v.cast(pl.Float64) for k, v in F.items()}).fill_nan(0).fill_null(0).to_numpy()
y = P[target].fill_null(np.nan).to_numpy()
yr = P["session"].dt.year().to_numpy()
score = np.full(P.height, np.nan)
coefs = {}
for ty in range(2014, 2020):
    tr = (yr < ty) & np.isfinite(y)
    mu, sd = X[tr].mean(0), X[tr].std(0) + 1e-12
    Z = (X[tr] - mu) / sd
    yt = np.clip(y[tr], -0.05, 0.05)  # winsorise the target
    A = np.column_stack([np.ones(tr.sum()), Z])
    lam = 1e-3 * tr.sum()
    beta = np.linalg.solve(A.T @ A + lam * np.eye(A.shape[1]), A.T @ yt)
    te = yr == ty
    score[te] = np.column_stack([np.ones(te.sum()), (X[te] - mu) / sd]) @ beta
    coefs[ty] = beta
print("coef (t-stat-free, bp per sd) final fit:")
for k, b in zip(["const", *F], coefs[2019]):
    print(f"  {k:12s} {b * 1e4:7.2f}")
P = P.with_columns(pl.Series("score", score)).filter(pl.col("score").is_finite())
P.select("row", "score").write_parquet(f"cache/score_{target}.parquet")
# OOS: pooled thresholds on score in bp
rows = []
for thr in (0, 2, 4, 6, 8, 10, 12, 15):
    sub = liq.first_per_session(P.filter(pl.col("score") * 1e4 >= thr))
    rows.append({"score>=": thr, **stats(sub), "per_day_oos": round(sub.height / (ND * 6 / 8), 2)})
show(rows)
