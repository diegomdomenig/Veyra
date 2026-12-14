import sys
sys.stdout.reconfigure(encoding="utf-8")
from datetime import timedelta
import numpy as np, polars as pl
from veyra.research.intraday import bars as B
from veyra.research.intraday.alphas import liq as L

def old(b):
    lo, hi = b.dates[0].astype(object), b.dates[-1].astype(object)
    f = (pl.scan_parquet(L.DAILY_FEATURES).filter(pl.col("security_id").is_in(b.ids))
         .filter(pl.col("session_date").is_between(lo - timedelta(days=45), hi))
         .select("security_id", "session_date", "pre_volume").sort("security_id", "session_date")
         .with_columns(pl.col("pre_volume").shift(1).rolling_mean(20, min_samples=10).over("security_id").alias("pm"))
         .filter(pl.col("session_date") >= lo).collect())
    pos = {s: i for i, s in enumerate(b.ids)}
    j = np.array([pos[s] for s in f["security_id"].to_list()], dtype=np.int64)
    di = np.searchsorted(b.dates, f["session_date"].to_numpy().astype("datetime64[D]"))
    out = np.full((b.D, b.N), np.nan)
    with np.errstate(invalid="ignore", divide="ignore"):
        v = (f["pre_volume"] / f["pm"]).to_numpy()
    ok = di < b.D
    out[di[ok], j[ok]] = v[ok]
    return out

for y in range(2012, 2020):
    b = B.load_year(y)
    a, n = old(b), L._pre_volume(b)
    diff = ~((a == n) | (np.isnan(a) & np.isnan(n)))
    print(y, "cells differing:", int(diff.sum()), "of", int(np.isfinite(a).sum()), flush=True)
