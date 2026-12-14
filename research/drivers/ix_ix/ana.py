import json, numpy as np, polars as pl
from veyra.research import evaluate
R = evaluate.REGISTRY_DIR
s = pl.read_parquet(R / "summary_is.parquet")
ix = sorted(a for a in s["alpha"] if a.startswith("ix_"))
def last(n): return s.filter(pl.col("alpha") == n).sort("created").tail(1).row(0, named=True)
print("by size (IC) and by year gross h0 pnl")
def pnl(n, col="gross_h0"):
    return pl.read_parquet(R / "pnl" / "is" / f"{n}.parquet").select("date", pl.col(col).alias(n))
for n in ix:
    r = last(n); bs = json.loads(r["by_size"]) if isinstance(r["by_size"], str) else r["by_size"]
    d = pnl(n); y = d["date"].dt.year().to_numpy(); g = d[n].to_numpy()
    ys = " ".join(f"{(g[y==k].mean()/g[y==k].std()*np.sqrt(252)):+.1f}" for k in range(2012, 2020))
    print(f"{n:24s} size={ {k: round(v*1e3,2) for k,v in bs.items()} } yrs: {ys}")
# clustering among ix and EW combos
base = s.filter(~pl.col("alpha").str.contains(r"\.") & ~pl.col("family").is_in(["combo", "combiner", "J"]))
from veyra.research.alphas import REDUNDANT_OF
lib = [a for a in base["alpha"] if not a.startswith("rx_") and a not in REDUNDANT_OF]
def frame(ns):
    out = pnl(ns[0])
    for n in ns[1:]:
        out = out.join(pnl(n), on="date", how="full", coalesce=True)
    return out.sort("date").fill_null(0.0)
F = frame(ix); M = F.drop("date").to_numpy()
C = np.corrcoef(M.T)
print("\nix pairwise corr >= 0.6:")
for i in range(len(ix)):
    for j in range(i+1, len(ix)):
        if C[i, j] >= 0.6: print(f"  {ix[i]} ~ {ix[j]}: {C[i,j]:.2f}")
def ew(M):
    Z = M / M.std(axis=0, ddof=1); c = Z.mean(axis=1); return c
def sh(c): return c.mean() / c.std(ddof=1) * np.sqrt(252)
L = frame(lib); Lc = ew(L.drop("date").to_numpy())
J = L.select("date").join(F, on="date", how="left").fill_null(0.0)
sets = {
 "ix all kept (gross h0>=0.2)": [a for a in ix if a != "ix_tsize_chg"],
 "ix 15:30-safe": ["ix_retail_oib_1530_1","ix_retail_oib_1530_5","ix_retail_oib_1530_20","ix_ofi_1530_1","ix_trf_chg1_1530","ix_range_shock_e","ix_rkurt_e_21","ix_rskew_e_21","ix_rv_e_21","ix_rev_pre_cut","ix_vwap_slip_1530","ix_rev_on_1","ix_pre_vol_shock5","ix_vs_pre_cut_shock","ix_oddlot_lvl"],
 "ix 15:30-safe slow (kept1d>=0.5)": ["ix_retail_oib_1530_5","ix_retail_oib_1530_20","ix_rkurt_e_21","ix_rskew_e_21","ix_rv_e_21","ix_pre_vol_shock5","ix_oddlot_lvl"],
 "ix 16:00 close-dependent": ["ix_rev_last30","ix_rev_last30_5","ix_vwap_slip_last30","ix_vwap_slip_tr","ix_ofi_last30_5"],
}
print(f"\nlibrary EW ({len(lib)}): {sh(Lc):.2f}")
for k, ns in sets.items():
    c = ew(J.select(ns).to_numpy())
    both = ew(np.column_stack([L.drop("date").to_numpy(), J.select(ns).to_numpy()]))
    print(f"{k} ({len(ns)}): EW gross h0 {sh(c):.2f}, corr with lib EW {np.corrcoef(c, Lc)[0,1]:.2f}, lib+set {sh(both):.2f}")
