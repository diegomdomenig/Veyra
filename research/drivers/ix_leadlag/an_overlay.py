import numpy as np, polars as pl
from an import clust
pl.Config.set_tbl_rows(50); pl.Config.set_tbl_width_chars(200)
s = pl.read_parquet("j4_sample.parquet", columns=["samp", "L", "k", "g", "f1", "f3", "f6", "fclose", "year", "d"]).filter(pl.col("samp") & (pl.col("L") == 3))
print("rows", s.height)
for thr in (1, 2, 3):
    for h in ("f1", "f3", "f6", "fclose"):
        x = s.filter(pl.col(h).is_finite())
        n = x.height
        # a buyer who waits h buckets when g < -thr (and a seller when g > thr) saves -side*f
        sv = x.filter(pl.col("g").abs() > thr).with_columns((pl.col(h) * pl.col("g").sign()).alias("v"))
        print(f"thr {thr} {h}: share {sv.height / n:.3f}, saving when it fires {sv['v'].mean():.2f} bp, per trade overall {sv['v'].sum() / n:.3f} bp")
tod = pl.when(pl.col("k") <= 5).then(pl.lit("a:open-10:00")).when(pl.col("k") <= 23).then(pl.lit("b:-11:30")).when(pl.col("k") <= 59).then(pl.lit("c:-14:30")).otherwise(pl.lit("d:-15:30"))
x = s.filter(pl.col("g").abs() > 2).with_columns(tod.alias("tod"), (pl.col("f6") * pl.col("g").sign()).alias("v6"), (pl.col("fclose") * pl.col("g").sign()).alias("vc"))
print(clust(x, "v6", ["tod"])); print(clust(x, "vc", ["tod"]))
