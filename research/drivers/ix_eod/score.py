"""Leave-one-year-out linear score of EOD-reversal gross from the 15:30 features."""
from ana import *

def design(t):
    c = lambda e, lo, hi: e.fill_nan(None).fill_null(strategy="mean").clip(lo, hi)
    X = t.select(
        pl.lit(1.0).alias("one"),
        c(pl.col("az").log(), -1, 2).alias("laz"),
        ((pl.col("rk") <= .02) | (pl.col("rk") >= .98)).cast(pl.Float64).alias("tail"),
        c(pl.col("roib_a"), -1, 1).alias("roib_a"), c(pl.col("rshare"), 0, .3).alias("rshare"),
        c(pl.col("ofi_a"), -.5, .5).alias("ofi_a"), c(pl.col("ofi30_a"), -1, 1).alias("ofi30_a"),
        c(pl.col("z30_a"), -3, 3).alias("z30_a"), (pl.col("news") > 0).cast(pl.Float64).alias("news"),
        c(pl.col("news").log1p(), 0, 3).alias("lnews"), pl.col("earn").cast(pl.Float64).alias("earn"),
        *[(pl.col("liq") == k).cast(pl.Float64).alias(f"liq{k}") for k in (0, 1, 2)],
        c(pl.col("sigma"), 0, .06).alias("sigma"), c(pl.col("svr"), 0, 1).alias("svr"),
        c(pl.col("vsurp").log(), -2, 2).alias("lvs"), c(pl.col("rvr"), 0, 3).alias("rvr"),
        c(pl.col("trf"), 0, 1).alias("trf"), c(pl.col("vix"), 9, 40).alias("vix"),
        c(pl.col("spy_a") * 100, -3, 3).alias("spy_a"),
    )
    side = t["side"].cast(pl.Float64)
    X = X.with_columns([(pl.col(n) * side).alias(f"s_{n}") for n in X.columns])
    return X

if __name__ == "__main__":
    base = load("close"); t = base.trades
    X = design(t).to_numpy(); y = np.clip(t["gross"].to_numpy() * 1e4, -200, 200)
    yr = t["year"].to_numpy()
    pred = np.full(len(y), np.nan)
    for Y in range(2012, 2020):
        tr = yr != Y
        A = X[tr]; lam = 1e-3 * len(A)
        beta = np.linalg.solve(A.T @ A + lam * np.eye(A.shape[1]), A.T @ y[tr])
        pred[~tr] = X[~tr] @ beta
    A = X; beta = np.linalg.solve(A.T @ A + 1e-3 * len(A) * np.eye(A.shape[1]), A.T @ y)
    names = design(t.head(1)).columns
    for n, b_ in sorted(zip(names, beta), key=lambda z: -abs(z[1]))[:20]:
        print(f"{n:12s} {b_:8.2f}")
    t = t.with_columns(pl.Series("score", pred))
    base.trades = t
    t.select("session", "bucket", "col", "score").write_parquet(f"{OUT}/score_close.parquet")
    # per-day rank of score
    t = t.with_columns((pl.col("score").rank() / pl.len()).over("session").alias("srk"))
    base.trades = t
    for q in (0.5, 0.8, 0.9, 0.95, 0.98):
        r = res(base, t["srk"] >= q, f"score_loyo_top{1-q:.2f}", "eod_score_loyo", {"q": q, "model": "ridge_loyo_v1"})
        print(row(r)); print("   ", years(r)); print("   ", liq(r))
    for thr in (2, 4, 6, 8):
        r = res(base, t["score"] >= thr, f"score_loyo_ge{thr}", "eod_score_loyo", {"thr": thr, "model": "ridge_loyo_v1"})
        print(row(r)); print("   ", years(r)); print("   ", liq(r))
