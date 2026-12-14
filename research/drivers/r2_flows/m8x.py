import sys, numpy as np, polars as pl
from datetime import date
sys.stdout.reconfigure(encoding="utf-8")
from veyra.research.intraday.alphas import r2_flows as R
e = pl.read_parquet(R.SP500).filter(pl.col("security_id").is_not_null())
print(e.group_by(pl.col("effective").dt.year() // 5 * 5).len().sort("effective"))
# status as of 2012-01-03
t = date(2012, 1, 3)
ev = e.sort("effective")
before = ev.filter(pl.col("effective") <= t).group_by("security_id").agg(pl.col("action").last())
after = ev.filter(pl.col("effective") > t).group_by("security_id").agg(pl.col("action").first().alias("nxt"))
st = before.join(after, on="security_id", how="full", coalesce=True)
mem = st.filter((pl.col("action") == "add") | (pl.col("action").is_null() & (pl.col("nxt") == "delete")))
print("table-implied members at", t, mem.height)
print(st.filter(pl.col("action").is_null() & (pl.col("nxt") == "add")).height, "future adds")
