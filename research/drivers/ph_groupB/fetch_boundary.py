"""The overnight 8-Ks accepted 2019-12-31 .. 2020-01-01 (New York): their trade session is
2020-01-02 (PH), so the in-sample fetch skipped them."""
import logging
from datetime import date
import polars as pl
from veyra.sec import r2_overnight as R
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
logging.getLogger("httpx").setLevel(logging.WARNING)
t = R.targets()
ny = pl.col("accepted").dt.convert_time_zone("America/New_York").dt.date()
b = t.filter(ny.is_between(date(2019, 12, 31), date(2020, 1, 1)), pl.col("filed") < date(2022, 1, 1))
print(R.download("8k", accns=b["accn"].unique().to_list(), workers=2, max_rps=6.0))
