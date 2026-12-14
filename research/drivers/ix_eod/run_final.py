import os, sys
os.environ.setdefault("VEYRA_EVAL_SLOTS", "4")
from veyra.research import slots
slots.acquire_slot()
import polars as pl
from veyra.research import panel as P
from veyra.research.intraday import events as E
from veyra.research.intraday.alphas import eod
OUT = os.path.dirname(os.path.abspath(__file__))
p = P.cached()
CFG = {
  "cs_full": dict(),
  "cs_L012": dict(max_liq=2),
  "cs_noeod": dict(need_eod=False, min_amu=0.0),
  "cs_full_f10": dict(frac=0.10),
}
for k in sys.argv[1:]:
    kw = CFG[k]
    with eod.robust_vwap():
        r = E.run(eod.close_seasonal_signal(**kw), E.Spec(exit="close", hedge="SPY"), name=k, p=p)
    print(r, flush=True); print(r.by_year)
    r.trades.write_parquet(f"{OUT}/final_{k}.parquet"); r.daily.write_parquet(f"{OUT}/final_{k}_daily.parquet")
    E.log_run(r, "eod", "close_seasonality_final", {**kw, "vwap": "clean"})
