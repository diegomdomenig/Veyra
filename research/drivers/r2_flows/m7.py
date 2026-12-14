import sys, json, numpy as np, polars as pl
sys.stdout.reconfigure(encoding="utf-8")
from veyra.research.intraday.alphas import auction as A, r2_flows as R
OUT = "C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/r2_flows/"
v = A.View()
t = R.trueup_table(v)
t.write_parquet(OUT + "m7_table.parquet")
print(t.height, t["event"].n_unique())
print(t.select(pl.col("ds").is_finite().mean(), pl.col("new_count").mean(), (pl.col("ds").abs()<0.05).mean(), pl.col("ds").median(), (pl.col("ds")<0).mean(), (pl.col("ds")>0).mean()))
print(t.filter(pl.col("ds").is_finite()).select(pl.col("ds").quantile(q) for q in (0.01,0.1,0.5,0.9,0.99)))
