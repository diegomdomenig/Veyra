from ana import *
t = pl.read_parquet(f"{OUT}/slot_base.parquet"); d = pl.read_parquet(f"{OUT}/slot_base_daily.parquet")
base = E.Result("slot", E.Spec(exit=6), t, d, {}, None)
r = res(base, pl.Series([True]*t.height), "slot_all", log=False); print(row(r)); print("  ", years(r))
t = t.with_columns(((pl.col("bucket") + 1) // 6).alias("slot"), pl.col("session").dt.year().alias("year"))
base.trades = t
print(t.group_by("slot").agg(pl.len(), (pl.col("gross").mean()*1e4).round(2).alias("g"), (pl.col("cost").mean()*1e4).round(2).alias("c"),
      ((pl.col("gross")>0).mean()).round(3).alias("hit")).sort("slot"))
for s in range(1, 13):
    r = res(base, t["slot"] == s, f"slot_h{s}", "slot_scan", {"slot": s}); print(row(r)); print("   ", years(r))
