"""Heavy-ish: closing-auction table 2012-2019 and SPY day table (clean VWAP)."""
import os
os.environ.setdefault("VEYRA_EVAL_SLOTS", "4")
from veyra.research import slots
slots.acquire_slot()
import polars as pl
from veyra.research import panel as P
from veyra.research.intraday import bars as B
from veyra.research.intraday.alphas import eod
OUT = os.path.dirname(os.path.abspath(__file__))
p = P.cached()
eod.spy_days(list(range(2012, 2020)), p).write_parquet(f"{OUT}/spy_days.parquet")
print("spy done", flush=True)
prev = B.load_year(2011); out = []
for y in range(2012, 2020):
    b = B.load_year(y)
    out.append(eod.auction_days(b, p, prev)); prev = b
    print("auc", y, flush=True)
pl.concat(out).write_parquet(f"{OUT}/auction.parquet")
