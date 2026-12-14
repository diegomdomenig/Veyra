import sys, json, numpy as np, polars as pl
sys.stdout.reconfigure(encoding="utf-8")
from veyra.research.intraday.alphas import auction as A, r2_flows as R
OUT = "C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/r2_flows/"
ad = __import__("veyra.research.intraday.alphas._auction_data", fromlist=["x"]).load()
ev = pl.read_parquet(OUT + "m8_events.parquet")
ids = np.array(ad.ids)
ev = ev.with_columns(pl.Series("security_id", ids[ev["col"].to_numpy()]), pl.col("date").alias("session"), pl.col("flow").alias("side"))
# a name can be in both indexes on one day: keep low-vol first (bigger fund)
tbl = ev.unique(["session", "security_id"], keep="first", maintain_order=True)
base = R.run_bucket(tbl.select("session", "security_id", "side"), 71, "M8a base")
rows = []
for kind in ("lowvol", "highbeta"):
    k = tbl.filter(pl.col("kind") == kind)
    res = R.subset_result(base, k, f"M8a_{kind}_1530_moc_with_flow", "M8", {"kind": kind, "leg": "a"})
    r = R.table_row(res); r["by_year"] = R.by_year(res); rows.append(r); print(res)
json.dump(rows, open(OUT + "m8a_rows.json", "w"), default=str, indent=1)
