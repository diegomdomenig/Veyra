import sys, json, numpy as np, polars as pl
sys.stdout.reconfigure(encoding="utf-8")
from veyra.research.intraday.alphas import auction as A, r2_flows as R
OUT = "C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/r2_flows/"
v = A.View()
mcap = R.fund_slice(v)["mcap"]
m = R.russell_migrations(v, mcap, 900, (750, 1080)).filter(pl.col("recon").str.slice(0, 4).cast(int).is_between(2012, 2019))
ids = np.array(v.ad.ids)
tbl = m.select(pl.Series("session", v.dates[m["r_eff"].to_numpy()]), pl.Series("security_id", ids[m["col"].to_numpy()]), pl.col("flow").alias("side"))
base = R.run_bucket(tbl, 71, "M9R base")
rows = []
for lab, f in [("all", None), ("up_moves_index_sells", -1), ("down_moves_index_buys", 1)]:
    k = tbl if f is None else tbl.filter(pl.col("side") == f)
    res = R.subset_result(base, k, f"M9R_brk900_a_1530_moc_{lab}", "M9-russell", {"leg": "a", "subset": lab})
    r = R.table_row(res); r["by_year"] = R.by_year(res); rows.append(r); print(res)
json.dump(rows, open(OUT + "m9ra_rows.json", "w"), default=str, indent=1)
