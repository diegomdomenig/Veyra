from ana import *
from veyra.research.intraday.alphas import eod
sd = eod.spy_days(list(range(2012, 2020)), None)
sd.write_parquet(f"{OUT}/spy_days.parquet")
print(sd.describe())
base = load("close"); t = base.trades
day = t.group_by("session").agg(pl.col("ret").mean().alias("stk"), pl.col("hedge_ret").first().alias("spy_h"), pl.col("spy_rod").first())
day = day.join(sd.select("session","r_exec","r_last","rod"), on="session")
day = day.with_columns(pl.col("spy_rod").qcut([.2,.4,.6,.8], labels=["m1","m2","m3","m4","m5"]).alias("qm"))
print(day.group_by("qm").agg(pl.len(), *[pl.col(c).mean().mul(1e4) for c in ["stk","spy_h","r_exec","r_last"]]).sort("qm"))
