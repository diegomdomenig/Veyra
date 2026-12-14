"""N10 PH: fetch the 2020-21 overnight 8-Ks of members (priority list), <= 6 requests/s."""
import json, logging, sys
from datetime import date
import polars as pl
from veyra.sec import r2_overnight as R
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
logging.getLogger("httpx").setLevel(logging.WARNING)
prio = json.load(open(sys.argv[1]))
tg = R.targets().filter(pl.col("accn").is_in(prio))
assert tg["filed"].max() < date(2022, 1, 1) and tg["accepted"].dt.year().min() >= 2020
print(R.download("8k", accns=prio, workers=6, max_rps=6.0))
