"""Key-uniqueness audit of the data loaders that scatter long tables into (D, N) arrays."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import numpy as np, polars as pl
from veyra.intraday import trades as TR
from veyra.research.intraday import bars as B
from veyra.research.intraday.alphas import liq as L, eod as EOD, r2_auction_orders as RAO
from veyra.research.alphas.ix import _ix_data as IX

def dups(df, keys):
    return df.height - df.select(keys).unique().height

YRS = list(range(2011, 2020))
tr = TR.scan(YRS).select("security_id", "session_date", "known").filter(pl.col("session_date").dt.year() <= 2019).collect()
print("trades summary rows", tr.height, "dup (sid, session_date)", dups(tr, ["security_id", "session_date"]),
      "dup (sid, known)", dups(tr, ["security_id", "known"]))
f = pl.scan_parquet(L.DAILY_FEATURES).filter(pl.col("session_date").dt.year().is_between(2011, 2019)).select("security_id", "session_date").collect()
print("daily_features rows", f.height, "dup (sid, session_date)", dups(f, ["security_id", "session_date"]))
cal = np.concatenate([np.asarray(B.load_year(y).dates).astype("datetime64[D]") for y in YRS])
fd = f["session_date"].to_numpy().astype("datetime64[D]")
print("daily_features dates off the bars calendar:", int((~np.isin(fd, cal)).sum()))
td = tr["session_date"].to_numpy().astype("datetime64[D]")
print("trades dates off the bars calendar:", int((~np.isin(td, cal)).sum()))
kd = tr["known"].drop_nulls().to_numpy().astype("datetime64[D]")
print("trades known off calendar:", int((~np.isin(kd, cal)).sum()))
# r2_auction_orders monthly reductions
mf = sorted((RAO.ROOT / "months").glob("*.parquet"))
if mf:
    m = pl.concat([pl.read_parquet(x).select("security_id", "session_date") for x in mf])
    print("r2_auction_orders months rows", m.height, "dup", dups(m, ["security_id", "session_date"]))
print("ix FEATURES_PATH", IX.FEATURES_PATH, "== liq daily features:", str(IX.FEATURES_PATH) == str(L.DAILY_FEATURES))
