import numpy as np, polars as pl
pl.Config.set_tbl_cols(20); pl.Config.set_tbl_width_chars(250)
ev=pl.read_parquet("cache/moves_2015.parquet")
print(ev.select(pl.col(["z3","z6","vs3","ts3","spy_rv12","vix","breadth","liq_rank","gap_z","pre_vol","prev_retail_oib","ofi_first30","zsec","sec_z3"])).describe())
print(ev.group_by("sector").len().sort("len"))
print(ev.select(pl.col("^news_.*$").gt(0).mean(), pl.col("earn_now").mean(), pl.col("earn_prev").mean()))
