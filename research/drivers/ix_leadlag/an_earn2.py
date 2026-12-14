import numpy as np, polars as pl
from an import clust
pl.Config.set_tbl_rows(200); pl.Config.set_tbl_cols(20); pl.Config.set_tbl_width_chars(220)
df = pl.read_parquet("earn_tnic3_news_bz_sic_txt10_comp_supply_corr.parquet").filter(~pl.col("near") & (pl.col("at") == 0))
df = df.filter(pl.col("g").is_in(["comp", "txt10", "tnic3", "corr"]))
# union: mean lead over the graphs where j has reporting peers
u = df.group_by("year", "d", "j").agg(pl.col("lead").mean(), pl.col("own").first(), pl.col("ladv").mean(), pl.col("adv").first(),
     pl.col("nxt").first(), pl.col("rk").first(), pl.len().alias("ng"), *[pl.col(c).first() for c in ("f6", "f12", "f24", "fclose", "fnext")])
u = u.with_columns(pl.col("lead").sign().alias("sg"))
for h in ("f6", "f12", "f24", "fclose", "fnext"):
    u = u.with_columns((pl.col(h) * pl.col("sg")).alias("s" + h[1:]))
u = u.with_columns((pl.col("sclose") + pl.col("snext")).alias("s2c"),
    pl.when(pl.col("lead").abs() > 6).then(6).when(pl.col("lead").abs() > 4).then(4).when(pl.col("lead").abs() > 3).then(3).when(pl.col("lead").abs() > 2).then(2).otherwise(0).alias("zb"),
    (pl.col("sg") * pl.col("own") / pl.col("lead").abs()).alias("fol"))
u = u.with_columns(pl.when(pl.col("fol") < 0).then(pl.lit("a<0")).when(pl.col("fol") < 0.5).then(pl.lit("b<.5")).otherwise(pl.lit("c>=.5")).alias("fb"))
print("union rows", u.height)
print(clust(u, "sclose", ["zb", "fb"]))
t = u.filter((pl.col("zb") >= 3) & (pl.col("fb") != "c>=.5"))
for y in ("s6", "s12", "s24", "sclose", "snext", "s2c"):
    print(clust(t, y, ["ng"]))
print(clust(t, "sclose", ["year"]))
t = t.with_columns((pl.col("ladv") > 3 * pl.col("adv")).alias("bigleader"), (pl.col("nxt") <= 30).alias("later"),
                   pl.when(pl.col("rk") < 300).then(pl.lit("1:<300")).when(pl.col("rk") < 600).then(pl.lit("2:<600")).otherwise(pl.lit("3:600+")).alias("liq"))
print(clust(t, "sclose", ["bigleader"]))
print(clust(t, "sclose", ["later"]))
print(clust(t, "sclose", ["liq"]))
