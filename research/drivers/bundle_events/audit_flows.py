import sys
sys.stdout.reconfigure(encoding="utf-8")
import numpy as np, polars as pl
from veyra.research.intraday.alphas import auction as A, r2_flows as R
OUT = "C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/r2_flows/"
v = A.View()
e = R.sp500_events(v).filter(pl.col("pit") & pl.col("trade_day").dt.year().is_between(2012, 2019))
e = e.filter((pl.col("action") == "add") | pl.col("continues"))
t = e.select(pl.col("trade_day").alias("session"), "security_id", pl.col("flow").alias("side"))
print("M9a rows", t.height, "dup cells", t.height - t.select("session", "security_id").unique().height)
mcap = R.fund_slice(v)["mcap"]
m = R.russell_migrations(v, mcap, 900, (750, 1080)).filter(pl.col("recon").str.slice(0, 4).cast(int).is_between(2012, 2019))
ids = np.array(v.ad.ids)
t = m.select(pl.Series("session", v.dates[m["r_eff"].to_numpy()]), pl.Series("security_id", ids[m["col"].to_numpy()]), pl.col("flow").alias("side"))
print("M9R rows", t.height, "dup cells", t.height - t.select("session", "security_id").unique().height)
ev = pl.read_parquet(OUT + "m8_events.parquet")
print("M8 raw rows", ev.height, "dup cells", ev.height - ev.select("date", "col").unique().height, "(script dedups keep=first)")
