import sys, time
import polars as pl
from veyra.news import jev
from veyra.research.intraday import minute_events as ME
from veyra.research import panel as P

a = jev.cached(False)
th = 0.6
ev = a.with_columns(
    pl.when(pl.col("direction_p_up") >= th).then(1).when(pl.col("direction_p_down") >= th).then(-1).otherwise(0).alias("side"),
    pl.col("published").alias("ts"),
).filter(pl.col("side") != 0)
print("events with p>=0.6:", ev.height, "of", a.height)
p = P.cached()
for delay in (1, 5):
    t0 = time.time()
    r = ME.run(ev, ME.MSpec(delay=delay, width=3, hold=30), p=p, name=f"jev p>=.6 d{delay}")
    print(r, f"[{time.time()-t0:.0f}s] dropped {r.summary['dropped']}")
    tr = r.trades
    print(tr.group_by("category").agg(pl.len(), (pl.col("gross").mean()*1e4).round(1).alias("g")).sort("len", descending=True).head(8))
