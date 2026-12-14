import polars as pl
from an import clust
pl.Config.set_tbl_rows(100); pl.Config.set_tbl_width_chars(200)
s = pl.read_parquet("shock_txt10_comp_news_bz_sic_tnic3_2012_2019.parquet").filter(pl.col("g").is_in(["txt10", "tnic3", "comp"]))
s = s.with_columns(pl.col("S").sign().alias("sg"))
for h in ("f6", "f12", "fclose"):
    s = s.with_columns((pl.col(h) * pl.col("sg")).alias("s" + h[1:]))
s = s.with_columns(pl.when(pl.col("S").abs() > 8).then(8).when(pl.col("S").abs() > 5).then(5).otherwise(3).alias("Sb"),
                   pl.when(pl.col("w") >= 3).then(3).when(pl.col("w") >= 2).then(2).otherwise(1).alias("wb"))
print(clust(s, "s12", ["g", "Sb"]))
print(clust(s, "sclose", ["g", "Sb"]))
print(clust(s.filter(pl.col("Sb") >= 5), "s12", ["g", "wb"]))
