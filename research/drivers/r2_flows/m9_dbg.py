import sys, numpy as np, polars as pl
sys.stdout.reconfigure(encoding="utf-8")
from veyra.research.intraday.alphas import auction as A, r2_flows as R
v = A.View()
e = R.sp500_events(v).filter(pl.col("pit") & pl.col("trade_day").dt.year().is_between(2012, 2019) & (pl.col("action")=="add"))
tl = R.hold_log(v, e["r_td"].to_numpy(), e["r_td"].to_numpy()+1, e["col"].to_numpy(), -e["flow"].to_numpy(), "close", "open")
ids = np.array(v.ad.ids)
tl = tl.with_columns(pl.Series("sid", ids[tl["col"].to_numpy()]))
print((tl["gross"]*1e4).describe())
print(tl.sort("gross").select("session","sid","ret","hedge_ret","gross").head(8))
print(tl.sort("gross").select("session","sid","ret","hedge_ret","gross").tail(5))
