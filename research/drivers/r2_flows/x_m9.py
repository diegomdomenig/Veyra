import numpy as np, polars as pl
from veyra.research.intraday.alphas import auction as A
v = A.View()
ad = v.ad
pos = {s: i for i, s in enumerate(ad.ids)}
e = pl.read_parquet("data/clean/sec/events_sp500.parquet").filter(pl.col("trade_day").dt.year().is_between(2012, 2019))
print(e.height, e["security_id"].is_null().sum())
e = e.filter(pl.col("security_id").is_not_null())
e = e.with_columns(pl.col("security_id").replace_strict(pos, default=-1).alias("col"))
print("in auction ids:", (e["col"] >= 0).sum())
dates = v.dates
def row(d): 
    r = np.searchsorted(dates, np.datetime64(d)); return r if r < len(dates) and dates[r] == np.datetime64(d) else -1
e = e.with_columns(pl.col("trade_day").map_elements(row, return_dtype=pl.Int64).alias("r_td"),
                   pl.col("known").map_elements(row, return_dtype=pl.Int64).alias("r_kn"))
cas = np.asarray(ad.ca_share, dtype=np.float64)
mem = v.member
out = []
for r in e.iter_rows(named=True):
    j, d = r["col"], r["r_td"]
    if j < 0 or d < 0: out.append((None,)*6); continue
    base = np.nanmedian(cas[max(0,d-21):d, j])
    out.append((cas[d, j], base, cas[d+1, j] if d+1 < len(dates) else np.nan, cas[d-1,j], bool(mem[d, j]), (d - r["r_kn"]) if r["r_kn"]>=0 else None))
o = pl.DataFrame(out, schema=["ca_td","ca_base","ca_next","ca_prev","member","lead"], orient="row")
e = pl.concat([e, o], how="horizontal")
print(e.group_by("action").agg(pl.len(), (pl.col("col")>=0).sum().alias("in"), pl.col("member").sum(), (pl.col("ca_td")/pl.col("ca_base")).median().alias("ratio_td"),(pl.col("ca_prev")/pl.col("ca_base")).median().alias("ratio_prev"),(pl.col("ca_next")/pl.col("ca_base")).median().alias("ratio_next"), pl.col("lead").median()))
print(e.group_by("action","trade_basis").agg(pl.len(), (pl.col("ca_td")/pl.col("ca_base")).median()))
print(e.filter(pl.col("action")=="delete")["reason"].value_counts().sort("count", descending=True).head(5))
e.write_parquet("C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/r2_flows/m9_events.parquet")
