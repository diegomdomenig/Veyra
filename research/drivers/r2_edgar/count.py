import polars as pl
from veyra.sec import eightk
from veyra.sec import ciks as K
from veyra.news import jev_aliases
from veyra import config
ids = sorted(jev_aliases.load())
rows = [(sid, c, lo, hi) for sid, lst in zip(ids, K.for_ids(ids), strict=True) for c, lo, hi in lst]
m = pl.DataFrame(rows, schema=["security_id", "cik", "lo", "hi"], orient="row")
ny = pl.col("accepted").dt.convert_time_zone("America/New_York")
hm = ny.dt.hour().cast(pl.Int32) * 60 + ny.dt.minute().cast(pl.Int32)
fl = pl.read_parquet(config.DATA_DIR / "clean" / "sec" / "filings.parquet").filter(pl.col("accepted").dt.year().is_between(2012, 2021))
fl = fl.join(m, on="cik").filter((pl.col("lo").is_null() | (pl.col("filed") >= pl.col("lo"))) & (pl.col("hi").is_null() | (pl.col("filed") <= pl.col("hi"))))
fl = fl.with_columns(hm.alias("hm"), ny.dt.weekday().alias("wd"), pl.col("accepted").dt.year().alias("y"))
on = (pl.col("hm") >= 15*60+50) | (pl.col("hm") < 9*60+20) | (pl.col("wd") > 5)
k = fl.filter(pl.col("form").is_in(["8-K","8-K/A"]))
print(k.filter(on).group_by(pl.col("items").fill_null("").str.contains("2.02").alias("earn"), pl.col("y") <= 2019).agg(pl.len(), pl.col("accn").n_unique()))
print(fl.filter(pl.col("form").str.starts_with("424B")).group_by("form", on.alias("on"), pl.col("y")<=2019).agg(pl.len()).sort("len", descending=True).head(30))
print(fl.filter(pl.col("form").str.starts_with("NT ")).group_by("form", on.alias("on")).agg(pl.len()))
