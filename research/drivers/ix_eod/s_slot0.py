from ana import *
p = pl.scan_parquet(f"{OUT}/slot_panel_*.parquet").filter(pl.col("slot") == 0).collect()
p = p.with_columns((pl.col("mu40").rank() / pl.len()).over("session").alias("rk"), pl.col("session").dt.year().alias("year"),
                   ((pl.col("pos40") - .5) * pl.col("mu40").sign()).alias("cons"))
for lab, m in [("tails5", (pl.col("rk") >= .95) | (pl.col("rk") <= .05)), ("tails5_cons20", ((pl.col("rk") >= .95) | (pl.col("rk") <= .05)) & (pl.col("cons") >= .2)),
               ("tails5_L01", ((pl.col("rk") >= .95) | (pl.col("rk") <= .05)) & (pl.col("liq") <= 1))]:
    t = p.filter(m).with_columns((pl.col("mu40").sign() * pl.col("r")).alias("g"))
    print(lab, t.height / p["session"].n_unique(), "per day; gross bp", round(t["g"].mean() * 1e4, 2), "by year",
          t.group_by("year").agg(pl.col("g").mean().mul(1e4).round(1)).sort("year")["g"].to_list())
