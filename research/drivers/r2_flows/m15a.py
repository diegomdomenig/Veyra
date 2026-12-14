import sys, time, numpy as np, polars as pl
sys.stdout.reconfigure(encoding="utf-8")
from veyra.research.intraday.alphas import auction as A, r2_flows as R
OUT = "C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/r2_flows/"
v = A.View()
cal = R.calendar(v.dates).filter(pl.col("month_end") & pl.col("session").dt.year().is_between(2012, 2019))
out = []
for d in cal["session"].to_list():
    t0 = time.time()
    h = R.holdings_known(d)
    for k, mp in [(5, None), (5, 200)]:
        x = R.top_holder_exposure(h, k, mp).with_columns(pl.lit(d).alias("session"), pl.lit(f"k{k}_mp{mp}").alias("var"))
        out.append(x)
    print(d, h.height, round(time.time() - t0, 1), flush=True)
pl.concat(out).write_parquet(OUT + "m15_exposure.parquet")
