from ana import *
import glob
t = pl.read_parquet(f"{OUT}/slot_base.parquet"); d = pl.read_parquet(f"{OUT}/slot_base_daily.parquet")
t = t.with_columns(((pl.col("bucket") + 1) // 6).cast(pl.Int8).alias("slot"))
t12 = t.filter(pl.col("slot") == 12)
pan = pl.scan_parquet(f"{OUT}/slot_panel_*.parquet").filter(pl.col("slot") == 12).drop("r").collect()
f = pl.read_parquet(f"{OUT}/feat.parquet").select("session", "col", "z", "rk", "news", "rshare", "roib", "spy_rod")
t12 = (t12.join(pan, on=["session", "slot", "col"], how="left").join(f, on=["session", "col"], how="left")
       .with_columns((pl.col("mu40") / pl.col("sigma")).abs().alias("amu"),
                     (pl.col("side") * (pl.col("pos40") - .5)).alias("pos_a"),
                     (pl.col("side") * pl.col("mu5")).alias("mu5_a"), (pl.col("side") * pl.col("mu20")).alias("mu20_a"),
                     (-pl.col("side") * pl.col("z")).alias("eod_a"),  # >0: EOD reversal agrees
                     pl.col("session").dt.year().alias("year")))
t12.write_parquet(f"{OUT}/slot12_trades.parquet")
base = E.Result("slot12", E.Spec(exit=6), t12, d, {}, None)
r = res(base, pl.Series([True] * t12.height), "slot12_all", "slot12_scan"); print(row(r)); print("   ", liq(r))
qq = lambda c: [-1e9] + [round(t12[c].filter(t12[c].is_finite()).quantile(x), 5) for x in (.2, .4, .6, .8)] + [1e9]
for c in ["amu", "pos_a", "mu5_a", "mu20_a", "eod_a", "rshare"]:
    print("---", c); binned(base, c, qq(c), "slot12_scan")
for l in range(4):
    r = res(base, t12["liq"] == l, f"slot12_liq{l}", "slot12_scan"); print(row(r))
for sd in (1, -1):
    r = res(base, t12["side"] == sd, f"slot12_side{sd}", "slot12_scan"); print(row(r))
