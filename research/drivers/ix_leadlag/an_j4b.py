import numpy as np, polars as pl
from an import clust
pl.Config.set_tbl_rows(80); pl.Config.set_tbl_cols(20); pl.Config.set_tbl_width_chars(200)
df = pl.read_parquet("j4_sample.parquet").filter(pl.col("ze").abs() > 3)
df = df.with_columns(pl.col("ze").sign().alias("sg"))
for h in ("f1", "f3", "f6", "f12", "fclose"):
    df = df.with_columns((pl.col(h) * pl.col("sg")).alias("s" + h[1:]))
df = df.with_columns(
    pl.when(pl.col("k") <= 2).then(pl.lit("0:<=09:45")).when(pl.col("k") <= 5).then(pl.lit("1:-10:00")).when(pl.col("k") <= 23).then(pl.lit("2:-11:30")).otherwise(pl.lit("3:later")).alias("tod"),
    (pl.col("zo") / pl.col("ze")).alias("follow"),  # share of the ETF move the stock made
    pl.when(pl.col("rk") < 100).then(pl.lit("1")).when(pl.col("rk") < 300).then(pl.lit("2")).when(pl.col("rk") < 600).then(pl.lit("3")).otherwise(pl.lit("4")).alias("liq"))
df = df.with_columns(pl.when(pl.col("follow") < 0).then(pl.lit("a:<0")).when(pl.col("follow") < 0.5).then(pl.lit("b:0-.5")).when(pl.col("follow") < 1).then(pl.lit("c:.5-1")).otherwise(pl.lit("d:>1")).alias("fb"))
print("ETF |z|>3 rows", df.height)
print(clust(df, "s6", ["L", "fb"]))
x = df.filter(pl.col("L") == 3)
print(clust(x, "s6", ["tod", "fb"]))
x2 = x.filter(pl.col("fb").is_in(["a:<0", "b:0-.5"]))
for y in ("s1", "s3", "s6", "s12", "sclose"):
    print(clust(x2, y, ["tod"]))
print(clust(x2, "s6", ["tod", "year"]))
print(clust(x2, "s6", ["tod", "liq"]))
