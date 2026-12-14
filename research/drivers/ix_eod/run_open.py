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
prev = B.load_year(2011); out = []
for y in range(2011, 2020):
    b = B.load_year(y)
    out.append(eod.open_slot_days(b, p, prev if y > 2011 else None)); prev = b
    print("open", y, flush=True)
pl.concat(out).write_parquet(f"{OUT}/open_slot.parquet")
