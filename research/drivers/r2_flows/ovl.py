import sys, json, numpy as np, polars as pl
from datetime import date
sys.stdout.reconfigure(encoding="utf-8")
from veyra.research.intraday.alphas import r2_flows as R
OUT = "C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/r2_flows/"
d = pl.read_parquet(OUT + "etf_days.parquet").filter(~pl.col("early"))
spy = d.filter(pl.col("ticker") == "SPY").select("session", (pl.col("c1530") / pl.col("prev_ca") - 1).alias("spy_rod"), (pl.col("ca")/pl.col("v1530")-1).alias("spy_exec"), "hs")
# big-day momentum book (eod C): SPY 15:30->close with the day's sign when |rod|>=1%
bd = spy.filter(pl.col("spy_rod").abs() >= 0.01).with_columns((pl.col("spy_rod").sign() * pl.col("spy_exec")).alias("bd"))
# M11 l2_094 triggers
spyd = R._clean_daily(["SPY"], date(2006, 1, 1)).filter(pl.col("security_id").str.starts_with("SPY@")).sort("date")
e = R.vol_control_exposure(spyd["ret"].to_numpy(), lag=2)
ex = pl.DataFrame({"session": spyd["date"], "e": e}).with_columns((pl.col("e") - pl.col("e").shift(1)).alias("de"))
ex = ex.with_columns(pl.col("de").abs().shift(1).rolling_quantile(0.9, window_size=250, min_samples=120).alias("q90"))
m11 = spy.join(ex, on="session").filter((pl.col("de").abs() >= pl.col("q90")) & pl.col("session").dt.year().is_between(2012, 2019))
m11 = m11.with_columns((pl.col("de").sign() * pl.col("spy_exec")).alias("m11"))
print("M11 days:", m11.height, "share that are big-day momentum days:", m11.join(bd, on="session").height / m11.height)
j = m11.join(bd.select("session", "bd"), on="session", how="left").fill_null(0)
print("M11 vs big-day: same direction share on overlap:", (j.filter(pl.col("bd") != 0).select((pl.col("de").sign() == pl.col("spy_rod").sign()).mean())))
allx = spy.filter(pl.col("session").dt.year().is_between(2012, 2019)).join(m11.select("session", "m11"), on="session", how="left").join(bd.select("session", "bd"), on="session", how="left").fill_null(0)
print("daily P&L corr M11 vs big-day (all sessions): %.3f" % np.corrcoef(allx["m11"], allx["bd"])[0, 1])
json.dump({"m11_bigday_overlap": m11.join(bd, on="session").height / m11.height, "corr": float(np.corrcoef(allx["m11"], allx["bd"])[0, 1])}, open(OUT + "ovl_m11.json", "w"))
