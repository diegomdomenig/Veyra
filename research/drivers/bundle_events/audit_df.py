import sys
sys.stdout.reconfigure(encoding="utf-8")
import numpy as np, polars as pl
from veyra.research.intraday import bars as B
from veyra.research.intraday.alphas import liq as L
YRS = list(range(2011, 2020))
f = pl.scan_parquet(L.DAILY_FEATURES).filter(pl.col("session_date").dt.year().is_between(2011, 2019)).select("security_id", "session_date", "pre_volume").collect()
d = f.filter(pl.struct("security_id", "session_date").is_duplicated())
print(d.with_columns(pl.col("security_id").str.slice(0, 4)))
cal = np.concatenate([np.asarray(B.load_year(y).dates).astype("datetime64[D]") for y in YRS])
off = f.filter(~pl.Series(np.isin(f["session_date"].to_numpy().astype("datetime64[D]"), cal)))
print(off.group_by("session_date").agg(pl.len(), pl.col("pre_volume").is_not_null().sum().alias("nn")).sort("session_date"))
# does any off-calendar row map onto a session where the same name has a row?
nxt = np.searchsorted(cal, off["session_date"].to_numpy().astype("datetime64[D]"))
o2 = off.with_columns(pl.Series("mapped", cal[np.minimum(nxt, len(cal)-1)]).cast(pl.Date))
hit = o2.join(f.select("security_id", "session_date"), left_on=["security_id", "mapped"], right_on=["security_id", "session_date"])
print("off-calendar rows colliding with a real session row:", hit.height)
