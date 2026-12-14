import numpy as np, polars as pl
from an import clust, ols
pl.Config.set_tbl_rows(80); pl.Config.set_tbl_cols(20); pl.Config.set_tbl_width_chars(200)
df = pl.read_parquet("j4_sample.parquet")
s = df.filter(pl.col("samp"))
print("random sample rows", s.height)
for Lw in ():
    x = s.filter(pl.col("L") == Lw)
    for h in ("f1", "f3", "f6", "f12"):
        print("L", Lw, h, "on ETF move ze and own move zo:", ols(x, h, ["ze", "zo"]), " on gap g:", ols(x, h, ["g"]))
tod = pl.when(pl.col("k") <= 5).then(pl.lit("a:open-10:00")).when(pl.col("k") <= 23).then(pl.lit("b:-11:30")).when(pl.col("k") <= 59).then(pl.lit("c:-14:30")).otherwise(pl.lit("d:-15:30"))
df = df.with_columns(tod.alias("tod"),
    pl.when(pl.col("g") > 4).then(4).when(pl.col("g") > 3).then(3).when(pl.col("g") < -4).then(-4).when(pl.col("g") < -3).then(-3).otherwise(0).alias("gb"),
    (pl.col("ze").abs() > 3).alias("etfbig"))
t = df.filter(pl.col("gb") != 0).with_columns((pl.col("f3") * pl.col("gb").sign()).alias("s3"), (pl.col("f6") * pl.col("gb").sign()).alias("s6"),
    (pl.col("f1") * pl.col("gb").sign()).alias("s1"), (pl.col("f12") * pl.col("gb").sign()).alias("s12"), (pl.col("fclose") * pl.col("gb").sign()).alias("sc"))
for y in ("s1", "s3", "s6", "s12", "sc"):
    print(y); print(clust(t, y, ["L", "gb"]))
print(clust(t, "s6", ["L", "etfbig"]))
print(clust(t, "s6", ["L", "tod"]))
print(clust(t.filter(pl.col("etfbig")), "s6", ["L", "tod"]))
