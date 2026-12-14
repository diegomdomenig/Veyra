import sys, time, polars as pl
sys.stdout.reconfigure(encoding="utf-8")
from veyra.research.intraday.alphas import r2_flows as R
OUT = "C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/r2_flows/"
t0 = time.time()
df = R.etf_days(list(range(2011, 2020)))
df.write_parquet(OUT + "etf_days.parquet")
print(df.shape, time.time() - t0)
print(df.filter(pl.col("ticker") == "SPY").describe())
print(df.group_by("ticker").agg(pl.len(), pl.col("ca").is_null().sum(), pl.col("oa").is_null().sum(), pl.col("v1530").is_null().sum(), pl.col("hs").median()*1e4).sort("ticker"))
