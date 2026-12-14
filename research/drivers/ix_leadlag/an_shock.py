import sys, numpy as np, polars as pl
from an import clust, ols
pl.Config.set_tbl_rows(100); pl.Config.set_tbl_width_chars(200); pl.Config.set_tbl_cols(12)
tag = sys.argv[1]
s = pl.read_parquet(f"shock_{tag}.parquet")
print("shock rows", s.height)
s = s.with_columns(pl.col("S").sign().alias("sg"))
for h in ("f3", "f6", "f12", "fclose"):
    s = s.with_columns((pl.col(h) * pl.col("sg")).alias("s" + h[1:]))
s = s.with_columns(pl.when(pl.col("Sn").is_finite()).then(pl.lit("news")).otherwise(pl.lit("nonews")).alias("src"),
                   (pl.col("own").abs() < 0.5).alias("still"))
for y in ("s3", "s6", "s12", "sclose"):
    print(clust(s, y, ["g", "src"]))
print(clust(s.filter(pl.col("src") == "news"), "s6", ["g", "still"]))
for g in s["g"].unique().sort():
    print(g, ols(s.filter(pl.col("g") == g), "f6", ["S", "own"]))
ll = pl.read_parquet(f"ll_{tag}.parquet")
r = ll.filter(pl.col("samp"))
for g in r["g"].unique().sort():
    for Lw in (3, 12):
        x = r.filter((pl.col("g") == g) & (pl.col("L") == Lw))
        print("LL", g, Lw, "f3", ols(x, "f3", ["lead", "own"]), "f6", ols(x, "f6", ["lead", "own"]), "f12", ols(x, "f12", ["lead", "own"]))
t = ll.filter((pl.col("lead") - pl.col("own")).abs() > 3).with_columns((pl.col("lead") - pl.col("own")).sign().alias("sg"),
     ((pl.col("lead").abs() > 2) & (pl.col("own").abs() < 1)).alias("leadbig"))
for h in ("f3", "f6", "f12", "fclose"):
    t = t.with_columns((pl.col(h) * pl.col("sg")).alias("s" + h[1:]))
print(clust(t, "s6", ["g", "L", "leadbig"]))
print(clust(t.filter(pl.col("leadbig")), "s12", ["g", "L"]))
