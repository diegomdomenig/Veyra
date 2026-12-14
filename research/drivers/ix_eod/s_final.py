from ana import *
f = pl.read_parquet(f"{OUT}/feat.parquet").select("session", "col", "liq")
for k in ["cs_full", "cs_L012", "cs_noeod", "cs_full_f10"]:
    t = pl.read_parquet(f"{OUT}/final_{k}.parquet").join(f, on=["session", "col"], how="left")
    d = pl.read_parquet(f"{OUT}/final_{k}_daily.parquet")
    r = E.summarise(k, E.Spec(), t, d["session"].to_numpy(), 0)
    print(row(r)); print("   ", years(r)); print("   ", liq(r))
    print("    side:", t.group_by("side").agg(pl.len(), (pl.col("gross").mean()*1e4).round(2)).sort("side").rows(),
          " cost split bp: spread", round(t["cost_spread"].mean()*1e4, 2), "impact", round(t["cost_impact"].mean()*1e4, 2), "hedge", round(t["cost_hedge"].mean()*1e4, 2))
    # unhedged view and best-days
    print("    unhedged side*ret bp", round((t["side"]*t["ret"]).mean()*1e4, 2), " median gross", round(t["gross"].median()*1e4, 2))
