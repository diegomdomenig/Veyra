"""Summary table for evaluated ix alphas: gross h0, net, turnover, IC t, +yrs, IC kept +1d,
max gross-P&L correlation with library and rx alphas."""
import sys, json, numpy as np, polars as pl
from veyra.research import evaluate
R = evaluate.REGISTRY_DIR
s = pl.read_parquet(R / "summary_is.parquet")
names = sys.argv[1].split(",") if len(sys.argv) > 1 and sys.argv[1] else s.filter(pl.col("alpha").str.starts_with("ix_"))["alpha"].to_list()
base = s.filter(~pl.col("alpha").str.contains(r"\.") & ~pl.col("family").is_in(["combo", "combiner", "J"]))
lib = [a for a in base["alpha"] if not a.startswith("rx_")]
rx = [a for a in base["alpha"] if a.startswith("rx_")]
def pnl(n):
    f = R / "pnl" / "is" / f"{n}.parquet"
    return pl.read_parquet(f).select("date", pl.col("gross_h0").alias(n)) if f.exists() else None
def frame(ns):
    fs = [x for x in (pnl(n) for n in ns) if x is not None]
    out = fs[0]
    for f in fs[1:]:
        out = out.join(f, on="date", how="full", coalesce=True)
    return out.sort("date").fill_null(0.0)
L = frame(lib); X = frame(rx); M = frame(names)
def maxcorr(a, F):
    J = M.select("date", a).join(F, on="date", how="inner")
    v = J[a].to_numpy()
    best = (0.0, "")
    for c in F.columns[1:]:
        r = np.corrcoef(v, J[c].to_numpy())[0, 1]
        if np.isfinite(r) and abs(r) > abs(best[0]):
            best = (r, c)
    return best
rows = []
for n in names:
    r = s.filter(pl.col("alpha") == n).sort("created").tail(1).row(0, named=True)
    by = r["by_year"]; by = json.loads(by) if isinstance(by, str) else by
    dec = r["decay"]; dec = json.loads(dec) if isinstance(dec, str) else dec
    pos = sum(1 for y in by if y.get("sharpe_gross_h0", y.get("sharpe_gross", 0)) > 0)
    lc = maxcorr(n, L); xc = maxcorr(n, X)
    g = M[n].to_numpy(); 
    yrs = M["date"].dt.year().to_numpy()
    posy = sum(1 for y in np.unique(yrs) if g[yrs == y].mean() > 0)
    rows.append(dict(alpha=n, gross_h0=r["sharpe_gross_h0"], gross_best=r["sharpe_gross"], h=r["halflife"],
                     net=r["sharpe_net"], tvr=r["turnover"], style_r2=r["style_r2"], ic_t=r["ic_t_nw"],
                     kept1d=(dec[1] / dec[0]) if dec and dec[0] else float("nan"), yrs=posy,
                     top5=float(np.sort(g)[::-1][: max(1, len(g) // 20)].sum() / g.sum()) if g.sum() > 0 else float("nan"),
                     lib=f"{lc[0]:.2f} {lc[1]}", rx=f"{xc[0]:.2f} {xc[1]}"))
df = pl.DataFrame(rows)
pl.Config.set_tbl_rows(300); pl.Config.set_tbl_cols(30); pl.Config.set_fmt_str_lengths(40); pl.Config.set_tbl_width_chars(250)
print(df)
if len(sys.argv) > 2:
    df.write_parquet(sys.argv[2])
