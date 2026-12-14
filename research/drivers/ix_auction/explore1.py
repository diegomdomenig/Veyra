import polars as pl, json
from veyra.intraday import trades as T
meta = json.load(open("data/research/intraday/bars5/2016/meta.json"))
print({k: (v if not isinstance(v, list) else len(v)) for k, v in meta.items()})
t = T.scan([2016]).filter(pl.col("ticker") == "SPY").select("session_date","security_id","open_auction_price","open_auction_source","close_auction_price","close_official","close_auction_share").collect()
print(t.head(5)); print(t.null_count())
t = T.scan([2016]).select(pl.col("open_auction_source").value_counts()).collect(); print(t)
f = pl.scan_parquet("data/raw/minute/flat/2016/2016-03.parquet").filter(~pl.col("regular")).filter(pl.col("ts").dt.hour() < 10)
g = f.group_by(pl.col("ts").dt.hour()).agg(pl.len(), pl.col("volume").sum()).sort("ts").collect(); print(g)
