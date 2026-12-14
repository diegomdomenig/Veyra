"""Heavy run: EOD base signal (|z| >= zmin) with exits close and next_open, cleaned VWAPs."""
import os, sys, time
os.environ.setdefault("VEYRA_EVAL_SLOTS", "4")
from veyra.research import slots
slots.acquire_slot()
import polars as pl
from veyra.research import panel as P
from veyra.research.intraday import bars as B, events as E
from veyra.research.intraday.alphas import eod
OUT = os.path.dirname(os.path.abspath(__file__))
p = P.cached()
what = sys.argv[1:]
if "feat" in what:
    prev = B.load_year(2011)
    fs = []
    for y in range(2012, 2020):
        b = B.load_year(y)
        fs.append(eod.eod_features(b, p, prev))
        prev = b
    pl.concat(fs).write_parquet(f"{OUT}/feat.parquet")
for ex in [w for w in what if w in ("close", "next_open")]:
    with eod.robust_vwap():
        t0 = time.time()
        r = E.run(eod.eod_signal(0.5), E.Spec(exit=ex, hedge="SPY"), name=f"eod_base_{ex}", p=p)
    print(r, time.time() - t0, flush=True)
    print(r.by_year)
    r.trades.write_parquet(f"{OUT}/base_{ex}.parquet")
    r.daily.write_parquet(f"{OUT}/base_{ex}_daily.parquet")
    E.log_run(r, "eod", "eod_reversal_base", {"vwap": "clean", "zmin": 0.5, "end": "15:00", "at": "15:30", "exit": ex})
