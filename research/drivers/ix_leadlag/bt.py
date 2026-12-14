"""Run a named batch of backtests (every one is logged with events.log_run)."""
import clean  # noqa: F401  (clean VWAPs)
import sys, pickle, logging
import numpy as np, polars as pl
from veyra.research import slots
slots.acquire_slot()
from veyra.research import panel as P
from veyra.research.intraday import events as E
from veyra.research.intraday.alphas import leadlag as L
import batches
p = P.cached()
batch = sys.argv[1]
variants, params = batches.BATCHES[batch]()
suffix = '_cleanvwap'
variants = [(n + suffix, f, sp) for n, f, sp in variants]
res = L.run_many(variants, p=p, params={**params, 'vwap': 'clean (eod.robust_vwap)'}, log_family=None if '--nolog' in sys.argv else L.FAMILY)
out = {}
for n, r in res.items():
    print(r, flush=True)
    t = r.trades
    out[n] = dict(summary=r.summary, by_year=r.by_year, liq=L.breakdown(r, p, "liq"), tod=L.breakdown(r, p, "tod"),
                  trades=t.select("session", "bucket", "security_id", "col", "side", "gross", "cost", "net", "capped"))
pickle.dump(out, open(f"bt_{batch}_clean.pkl", "wb"))
