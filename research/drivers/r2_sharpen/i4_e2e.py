"""End-to-end events.run of the I4 candidates with quote-calibrated costs (v2 bars)."""
import logging, pickle, polars as pl
from veyra.research import panel as P, slots
from veyra.research.intraday import events as E, costs as C
from veyra.research.intraday.alphas import r2_sharpen as R, liq
logging.basicConfig(level=logging.WARNING)
slots.acquire_slot()
p = P.cached()
q = C.CostModel(spread_model="quote")
spec = E.Spec(exit="close", cost=q)
runs = [
  ("C1 (liq) close, quote costs", liq.overextension(2.0), {"tot": 2, "news": "any"}),
  ("C1 Jev no-news (a2) + no 8-K, close, quote costs", R.overextension_r2(2.0, None, "jev_wide", True), {"tot": 2, "news": "jev_wide", "no_8k": True}),
  ("C2 (liq) close, quote costs", liq.overextension(2.0, min_sd=0.018), {"tot": 2, "min_sd": 0.018, "news": "any"}),
  ("C2 Jev no-news (a2) + no 8-K, close, quote costs", R.overextension_r2(2.0, 0.018, "jev_wide", True), {"tot": 2, "min_sd": 0.018, "news": "jev_wide", "no_8k": True}),
  ("C3 (liq) 09:35 close, quote costs", liq.gap_fade(3.0, 0), {"z": 3, "news": "any"}),
  ("C3 Jev no-news (a2) + no 8-K, 09:35 close, quote costs", R.gap_fade_r2(3.0, "jev_wide", True), {"z": 3, "news": "jev_wide", "no_8k": True}),
]
out = {}
for name, fn, prm in runs:
    r = E.run(fn, spec, name=name, p=p)
    E.log_run(r, R.FAMILY, "I4 end-to-end (quote costs)", prm)
    print(r, flush=True)
    out[name] = (r.summary, r.by_year, r.trades)
    pickle.dump(out, open(R.ROOT / "i4_e2e.pkl", "wb"))
