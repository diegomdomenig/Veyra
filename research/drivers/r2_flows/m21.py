import sys, json, numpy as np, polars as pl
sys.stdout.reconfigure(encoding="utf-8")
from veyra.research.intraday import events as E
from veyra.research.intraday.alphas import auction as A, r2_flows as R
OUT = "C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/r2_flows/"
ad = __import__("veyra.research.intraday.alphas._auction_data", fromlist=["x"]).load()
cal = R.calendar(ad.dates).filter(pl.col("session").dt.year().is_between(2012, 2019))
opex = set(cal.filter(pl.col("opex"))["session"].to_list())
fri = set(cal.filter(pl.col("fri") & ~pl.col("opex") & (pl.col("session").dt.weekday() == 5))["session"].to_list())
print(len(opex), len(fri))
base = E.run(R.pin_signal(opex | fri), E.Spec(exit="close", entry="vwap", hedge="SPY", cost=R.QUOTE), "is", "M21 base")
base.trades.write_parquet(OUT + "m21_trades.parquet")
rows = []
for lab, ds in [("opex", opex), ("placebo_fri", fri), ("quad", set(cal.filter(pl.col("quad"))["session"].to_list()))]:
    keep = base.trades.filter(pl.col("session").is_in(list(ds))).select("session", "security_id")
    res = R.subset_result(base, keep, f"M21_{lab}_1400_moc", "M21", {"days": lab, "grid": 5, "band": [0.0015, 0.0075]})
    r = R.table_row(res); r["by_year"] = R.by_year(res); rows.append(r); print(res)
json.dump(rows, open(OUT + "m21_rows.json", "w"), default=str, indent=1)
