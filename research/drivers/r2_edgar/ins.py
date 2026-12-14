import polars as pl
pl.Config.set_tbl_rows(40); pl.Config.set_tbl_width_chars(220)
t = pl.scan_parquet("data/clean/sec/insider_trades.parquet").filter(
    pl.col("code") == "P", ~pl.col("derivative"), pl.col("filed").dt.year().is_between(2011, 2019), pl.col("in_universe")).collect()
print(t.height, t["accepted"].is_null().mean(), t["amendment"].mean(), t["aff10b5one"].mean(), t["plan_fn"].mean())
print(t.select("form","trans_form_type","acq_disp","ownership","timeliness").describe())
print(t.group_by("form").agg(pl.len()))
print(t.select("officer_title").to_series().value_counts().sort("count",descending=True).head(15))
