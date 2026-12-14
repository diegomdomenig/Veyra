"""Heavy run: EOD variants (exit before the auction, later / earlier entry, next close)."""
import os, sys
os.environ.setdefault("VEYRA_EVAL_SLOTS", "4")
from veyra.research import slots
slots.acquire_slot()
from veyra.research import panel as P
from veyra.research.intraday import events as E
from veyra.research.intraday.alphas import eod
OUT = os.path.dirname(os.path.abspath(__file__))
p = P.cached()
V = {
  "x4":      (dict(zmin=0.5), 4),                               # 15:30-15:35 VWAP -> 15:55-16:00 VWAP (no auction)
  "nclose":  (dict(zmin=0.5), "next_close"),
  "at1545":  (dict(zmin=0.5, at="15:45"), "close"),
  "at1550x": (dict(zmin=0.5, end="15:50", at="15:50"), "close"),  # move to 15:50, enter 15:50-15:55
  "at1500":  (dict(zmin=0.5, end="15:00", at="15:00"), "close"),
}
S = {"slot12_x4": (dict(window=40, frac=0.05, slots=(12,)), 4),
     "slot12_nopen": (dict(window=40, frac=0.05, slots=(12,)), "next_open"),
     "slot12_w20": (dict(window=20, frac=0.05, slots=(12,)), "close"),
     "slot12_w60": (dict(window=60, frac=0.05, slots=(12,)), "close")}
for k in sys.argv[1:]:
    kw, ex = V.get(k) or S[k]
    sigf = eod.eod_signal if k in V else eod.slot_signal
    with eod.robust_vwap():
        r = E.run(sigf(**kw), E.Spec(exit=ex, hedge="SPY"), name=f"eod_{k}", p=p)
    print(r, flush=True); print(r.by_year)
    r.trades.write_parquet(f"{OUT}/var_{k}.parquet"); r.daily.write_parquet(f"{OUT}/var_{k}_daily.parquet")
    E.log_run(r, "eod", "eod_reversal_variant", {**kw, "exit": ex, "vwap": "clean"})
