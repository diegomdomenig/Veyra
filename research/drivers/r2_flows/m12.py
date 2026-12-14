import sys, json, numpy as np, polars as pl
sys.stdout.reconfigure(encoding="utf-8")
from veyra.research.intraday import costs as C
from veyra.research.intraday.alphas import r2_flows as R
OUT = "C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/r2_flows/"
d = pl.read_parquet(OUT + "etf_days.parquet").filter(pl.col("ticker").is_in(["SPY", "TLT"]))
cal = R.calendar(d["session"].unique().sort().to_numpy())
d = d.join(cal, on="session")
# month-to-date to 15:30: c1530 over the last close of the previous month (total return: add dividends since)
d = d.sort("ticker", "session").with_columns(pl.col("session").dt.strftime("%Y-%m").alias("ym"))
pm = d.filter(pl.col("month_end")).select("ticker", pl.col("ca").alias("pm_close"), (pl.col("session").dt.offset_by("1mo")).dt.strftime("%Y-%m").alias("ym"))
d = d.join(pm, on=["ticker", "ym"], how="left").with_columns(
    pl.col("div").cum_sum().over("ticker", "ym").alias("div_mtd"))
d = d.with_columns(((pl.col("c1530") + pl.col("div_mtd")) / pl.col("pm_close") - 1).alias("mtd"))
w = d.pivot(on="ticker", index="session", values="mtd")
d = d.join(w.select("session", (pl.col("SPY") - pl.col("TLT")).alias("spread")), on="session")
d = d.filter(pl.col("session").dt.year().is_between(2012, 2019) & ~pl.col("early"))
sess = d["session"].unique().sort().to_numpy()
rows = []
def ev(name, side, leg, params, cm=R.QUOTE, sub=None):
    tl = R.etf_trades(sub if sub is not None else d, side, leg, cm)
    res = R.summarise(name, tl, sess, "M12", params, spec=R.E.Spec(exit="close", hedge=None, cost=cm))
    r = R.table_row(res, name); r["by_year"] = R.by_year(res); rows.append(r); print(res)
    return res
# SPY against the sign, TLT with it (balanced funds sell the winner)
sgn = pl.col("spread").sign()
spy_side = pl.when(pl.col("ticker") == "SPY").then(-sgn).otherwise(sgn)
for thr in (0.03, 0.02):
    trig = pl.col("last2") & (pl.col("spread").abs() >= thr)
    s = pl.when(trig).then(spy_side).otherwise(0)
    ev(f"M12_last2_thr{thr}_pair_1530_close", s, "1530_close", {"thr": thr, "days": "last2", "legs": "SPY+TLT"})
    ev(f"M12_last2_thr{thr}_SPY_1530_close", s, "1530_close", {"thr": thr, "legs": "SPY"}, sub=d.filter(pl.col("ticker") == "SPY"))
    ev(f"M12_last2_thr{thr}_TLT_1530_close", s, "1530_close", {"thr": thr, "legs": "TLT"}, sub=d.filter(pl.col("ticker") == "TLT"))
    ev(f"M12_last2_thr{thr}_pair_close_open", s, "close_open", {"thr": thr, "leg": "overnight reversal? same side"})
trig = pl.col("last2") & (pl.col("spread").abs() >= 0.03)
print(d.filter(trig & (pl.col("ticker") == "SPY")).select("session", "spread").with_columns(pl.col("session").dt.year().alias("y")).group_by("y").len().sort("y"))
# placebo: same rule on sessions 5-6 before month end
pl_ = pl.col("session").is_in(d.filter(pl.col("last2")).select(pl.col("session").dt.offset_by("-7d")).to_series().implode())
json.dump(rows, open(OUT + "m12_rows.json", "w"), default=str, indent=1)
