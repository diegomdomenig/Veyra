import sys, json, numpy as np, polars as pl
sys.stdout.reconfigure(encoding="utf-8")
from veyra.research.intraday.alphas import auction as A, r2_flows as R
OUT = "C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/r2_flows/"
v = A.View()
sess = R.is_sessions(v.dates)
t = pl.read_parquet(OUT + "m7_table.parquet").filter(pl.col("event").dt.year().is_between(2012, 2019))
u = t.filter(pl.col("ds").is_finite() & (pl.col("ds").abs() < 0.05) & pl.col("score").is_finite() & (pl.col("ds") != 0))
s = u.with_columns((pl.col("score").rank().over("event") / pl.len().over("event")).alias("pr"))
s = s.filter((pl.col("pr") > 0.9) | (pl.col("pr") <= 0.1)).with_columns(pl.col("score").sign().alias("flow"))
rows = []
for off in (-40, -20, -10, 0, 10, 20, 40):
    tl = R.hold_log(v, s["r_d"].to_numpy() + off, s["r_e"].to_numpy() + off, s["col"].to_numpy(), s["flow"].to_numpy(), "close", "close")
    res = R.summarise(f"M7a_q0.1_placebo_off{off}", tl, sess, "M7", {"placebo_offset": off}, log=off != 0)
    print(off, res)
    tl2 = R.hold_log(v, s["r_d"].to_numpy() + off, s["r_e"].to_numpy() + off - 1, s["col"].to_numpy(), s["flow"].to_numpy(), "close", "close")
    print("   ex-event", R.summarise("x", tl2, sess, "M7", log=False))
# by year and side for the main
tl = R.hold_log(v, s["r_d"].to_numpy(), s["r_e"].to_numpy(), s["col"].to_numpy(), s["flow"].to_numpy(), "close", "close")
print(tl.group_by(pl.col("session").dt.year()).agg(pl.len(), (pl.col("gross").mean()*1e4)).sort("session"))
print(tl.group_by("side").agg(pl.len(), (pl.col("gross").mean()*1e4)))
# hedge with industry/size? check: same window, all names, regression of return on ds sign within event
