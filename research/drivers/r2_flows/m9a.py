import sys, json, time, numpy as np, polars as pl
sys.stdout.reconfigure(encoding="utf-8")
from veyra.research.intraday.alphas import auction as A, r2_flows as R
OUT = "C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/r2_flows/"
v = A.View()
e = R.sp500_events(v).filter(pl.col("pit") & pl.col("trade_day").dt.year().is_between(2012, 2019))
e = e.filter((pl.col("action") == "add") | pl.col("continues"))
tbl = e.select(pl.col("trade_day").alias("session"), "security_id", pl.col("flow").alias("side"), "action")
t0 = time.time()
base = R.run_bucket(tbl, 71, "M9a base 15:30->MOC with flow")
print(base, time.time() - t0)
rows = []
for act in ("add", "delete"):
    k = tbl.filter(pl.col("action") == act)
    res = R.subset_result(base, k, f"M9a_{act}_1530_moc", "M9", {"leg": "a", "action": act, "entry": "15:30-15:35 vwap", "exit": "MOC", "cost": "quote"})
    print(res); r = R.table_row(res); r["by_year"] = R.by_year(res); rows.append(r)
json.dump(rows, open(OUT + "m9a_rows.json", "w"), default=str, indent=1)
base.trades.write_parquet(OUT + "m9a_trades.parquet")
