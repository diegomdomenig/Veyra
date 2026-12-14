import sys
sys.stdout.reconfigure(encoding="utf-8")
from types import SimpleNamespace
import numpy as np, polars as pl
from veyra.research.alphas.ix import _ix_data as IX
from veyra.intraday import minute as M
df = pl.scan_parquet(IX.FEATURES_PATH).filter(pl.col("session_date").dt.year().is_between(2011, 2019)).collect()
dup = df.filter(pl.struct("security_id", "session_date").is_duplicated())
ids = dup["security_id"].unique().to_list()
dates = np.array([d for d in M.trading_sessions() if 2011 <= d.year <= 2019], dtype="datetime64[D]")
p = SimpleNamespace(ids=ids, N=len(ids), dates=dates, T=len(dates))
sub = df.filter(pl.col("security_id").is_in(ids))
cols = [c for c in df.columns if c not in ("security_id", "session_date") and df[c].dtype.is_numeric()]
# old _lay: plain scatter after the join
pos = pl.DataFrame({"security_id": p.ids, "_c": np.arange(p.N, dtype=np.int64)})
j = sub.join(pos, on="security_id", how="inner")
d = j["session_date"].to_numpy().astype("datetime64[D]")
r = np.searchsorted(p.dates, d); ok = (r < p.T) & (p.dates[np.minimum(r, p.T - 1)] == d)
c = j["_c"].to_numpy()
new = IX._lay(p, sub, cols, "session_date")
ndiff = 0
for col in cols:
    a = np.full((p.T, p.N), np.nan, dtype=np.float32)
    a[r[ok], c[ok]] = j[col].cast(pl.Float64).to_numpy()[ok]
    b = new[col]
    ndiff += int((~((a == b) | (np.isnan(a) & np.isnan(b)))).sum())
print("duplicate keys:", dup.select("security_id", "session_date").unique().height, "columns", len(cols), "cells differing old vs new:", ndiff)
