import sys, json, numpy as np, polars as pl
sys.stdout.reconfigure(encoding="utf-8")
from veyra.research.intraday import costs as C
from veyra.research.intraday.alphas import r2_flows as R
OUT = "C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/r2_flows/"
d = pl.read_parquet(OUT + "etf_days.parquet").filter(~pl.col("early"))
spy = d.filter(pl.col("ticker") == "SPY").sort("session").with_columns(
    (pl.col("c1555") / pl.col("c1500") - 1).alias("r_late"),
    (pl.col("c1555") / pl.col("prev_ca") - 1).alias("r_day"))
spy = spy.with_columns(
    pl.col("r_late").shift(1).rolling_quantile(0.1, window_size=250, min_samples=120).alias("q10"),
    pl.col("r_late").shift(1).rolling_quantile(0.9, window_size=250, min_samples=120).alias("q90"))
spy = spy.filter(pl.col("session").dt.year().is_between(2012, 2019))
sess = spy["session"].to_numpy()
rows = []
def ev(name, side, leg, params, cm=R.QUOTE, log=True):
    tl = R.etf_trades(spy, side, leg, cm)
    res = R.summarise(name, tl, sess, "M14", params, log=log, spec=R.E.Spec(exit="next_open", hedge=None, cost=cm))
    r = R.table_row(res, name); r["by_year"] = R.by_year(res); rows.append(r); print(res); return res
ev("M14_uncond_close_open", pl.lit(1), "close_open", {"trigger": "all"})
ev("M14_uncond_close_v0935", pl.lit(1), "close_v0935", {"trigger": "all"})
bot = (pl.col("r_late") <= pl.col("q10"))
big = pl.col("r_day") <= -0.015
trig = (bot | big)
for nm, cond in [("bot10_or_day-1.5", trig), ("bot10", bot), ("day-1.5", big)]:
    ev(f"M14_{nm}_close_open", pl.when(cond).then(1).otherwise(0), "close_open", {"trigger": nm})
    ev(f"M14_{nm}_close_v0935", pl.when(cond).then(1).otherwise(0), "close_v0935", {"trigger": nm})
ev("M14_bot10_or_day-1.5_close_open_3bp", pl.when(trig).then(1).otherwise(0), "close_open", {"trigger": "both", "auction_bps": 3}, cm=C.CostModel(spread_model="quote", auction_bps=3))
# mirror: late rally top decile -> short overnight (information)
ev("M14_top10_short_close_open", pl.when(pl.col("r_late") >= pl.col("q90")).then(-1).otherwise(0), "close_open", {"trigger": "top10 mirror"})
ev("M14_top10_long_close_open", pl.when(pl.col("r_late") >= pl.col("q90")).then(1).otherwise(0), "close_open", {"trigger": "top10 mirror long"})
# controls: does the trigger beat a matched down-day at 15:00?
c2 = (pl.col("c1500") / pl.col("prev_ca") - 1 <= -0.01)
ev("M14_ctrl_down1pct_at1500_close_open", pl.when(c2).then(1).otherwise(0), "close_open", {"trigger": "control: day to 15:00 <= -1%"})
json.dump(rows, open(OUT + "m14_rows.json", "w"), default=str, indent=1)
print(spy.select(trig.sum().alias("a"), bot.sum().alias("b"), big.sum().alias("c")))
