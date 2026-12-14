import sys, numpy as np, polars as pl
from datetime import date
sys.stdout.reconfigure(encoding="utf-8")
from veyra.research.intraday.alphas import r2_flows as R
OUT = "C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/r2_flows/"
spyd = R._clean_daily(["SPY"], date(2006, 1, 1)).filter(pl.col("security_id").str.starts_with("SPY@")).sort("date")
d = pl.read_parquet(OUT + "etf_days.parquet").filter(pl.col("ticker") == "SPY").sort("session")
for lag in (1, 2, 3):
    e = R.vol_control_exposure(spyd["ret"].to_numpy(), lag=lag)
    ex = pl.DataFrame({"session": spyd["date"], "e": e}).with_columns((pl.col("e") - pl.col("e").shift(1)).alias("de"))
    ex = ex.with_columns(pl.col("de").abs().shift(1).rolling_quantile(0.9, window_size=250, min_samples=120).alias("q90"))
    x = d.join(ex, on="session", how="left").filter(pl.col("session").dt.year().is_between(2012, 2019) & ~pl.col("early"))
    x = x.with_columns(((pl.col("oa_next") + pl.col("div_next")) / pl.col("ca") - 1).alias("on"), (pl.col("ca")/pl.col("v1530")-1).alias("lh"))
    t = x.filter(pl.col("de").abs() >= pl.col("q90"))
    print(lag, t.group_by(pl.col("de").sign()).agg(pl.len(), (pl.col("on").mean()*1e4).alias("on_bp"), (pl.col("lh").mean()*1e4).alias("lasthalf_bp")).sort("de"))
print("all days on bp", x["on"].mean()*1e4)
