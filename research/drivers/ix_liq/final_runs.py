"""End-to-end E.run of the candidates (signals rebuilt from bars, independent of the event table)."""
import logging, pickle
from veyra.research import panel as P, slots
from veyra.research.intraday import events as E
from veyra.research.intraday.alphas import liq
import polars as pl
logging.basicConfig(level=logging.WARNING)
slots.acquire_slot()
p = P.cached()
runs = [
  ("C1 overextension fade, close", liq.overextension(2.0), E.Spec(exit="close"), {"tot": 2, "ret1": 0, "ret5": 0}),
  ("C1 overextension fade, 1h", liq.overextension(2.0), E.Spec(exit=12), {"tot": 2, "exit": 12}),
  ("C1 overextension fade, close, cap 10/day", liq.overextension(2.0, cap=10), E.Spec(exit="close"), {"tot": 2, "cap": 10}),
  ("C2 overextension fade, sigma>=1.8%, close", liq.overextension(2.0, min_sd=0.018), E.Spec(exit="close"), {"tot": 2, "min_sd": 0.018}),
  ("C3 no-news gap fade z3 09:35, close", liq.gap_fade(3.0, 0), E.Spec(exit="close"), {"z": 3, "k": 0}),
  ("C3 no-news gap fade z3 09:35, 10:30", liq.gap_fade(3.0, 0), E.Spec(exit=10), {"z": 3, "k": 0, "exit": "10:30"}),
]
out = {}
for name, fn, spec, prm in runs:
    r = E.run(fn, spec, name=name, p=p)
    E.log_run(r, "liq", name, prm)
    print(r, "| hit", round(r.summary["hit_rate"], 3), "top5", round(r.summary["top5pct_days_share"], 2), "capped", round(r.summary["capped_share"], 3), flush=True)
    print(r.by_year.select("year", "n", pl.col("gross_bps").round(1), pl.col("net_bps").round(1)).transpose(include_header=True), flush=True)
    print(liq.group_table(r.__class__(r.name, r.spec, r.trades.with_columns(pl.lit(0).alias("liq_rank")), r.daily, r.summary, r.by_year), pl.col("bucket") // 12, "hour_block"), flush=True)
    out[name] = (r.summary, r.by_year, r.trades.select("session", "bucket", "security_id", "col", "side", "gross", "cost", "net", "capped"))
pickle.dump(out, open("cache/final_runs.pkl", "wb"))
