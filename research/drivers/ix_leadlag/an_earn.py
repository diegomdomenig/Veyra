import sys
import numpy as np, polars as pl
from an import clust, ols
pl.Config.set_tbl_rows(200); pl.Config.set_tbl_cols(20); pl.Config.set_tbl_width_chars(220)
df = pl.read_parquet(sys.argv[1]).filter(~pl.col("near"))
df = df.with_columns((pl.col("fclose") + pl.col("fnext")).alias("f2c"))
print("rows", df.height)
for g in df["g"].unique().sort():
    for at in (0, 5):
        x = df.filter((pl.col("g") == g) & (pl.col("at") == at))
        print(g, at, "fclose:", ols(x, "fclose", ["lead", "own"]), "fnext:", ols(x, "fnext", ["lead", "own"]))
z = float(sys.argv[2]) if len(sys.argv) > 2 else 2.0
t = df.filter((pl.col("lead").abs() > z) & (pl.col("lead").sign() * pl.col("own") < 0.5 * pl.col("lead").abs()))
for h in ("f6", "f12", "f24", "fclose", "fnext", "f2c"):
    t = t.with_columns((pl.col(h) * pl.col("lead").sign()).alias("s" + h[1:]))
print(clust(t, "sclose", ["g", "at"]))
print(clust(t, "s2c", ["g", "at"]))
print(clust(t, "s12", ["g", "at"]))
