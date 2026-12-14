"""Heavy run: same-slot seasonality. Base trades (tails of the 40-day slot mean, 30-min hold)
and the slot-return panel (per-year files) for features and the execution-overlay statistics."""
import os, sys
os.environ.setdefault("VEYRA_EVAL_SLOTS", "4")
from veyra.research import slots
slots.acquire_slot()
import numpy as np, polars as pl
from veyra.research import panel as P
from veyra.research.intraday import bars as B, events as E
from veyra.research.intraday.alphas import eod
OUT = os.path.dirname(os.path.abspath(__file__))
p = P.cached()
what = sys.argv[1:]
if "trades" in what:
    with eod.robust_vwap():
        r = E.run(eod.slot_signal(40, 0.05), E.Spec(exit=6, hedge="SPY"), name="slot_base_w40_f05", p=p)
    print(r, flush=True); print(r.by_year)
    r.trades.write_parquet(f"{OUT}/slot_base.parquet"); r.daily.write_parquet(f"{OUT}/slot_base_daily.parquet")
    E.log_run(r, "eod", "slot_seasonality_base", {"window": 40, "frac": 0.05, "exit": 6, "vwap": "clean"})
if "panel" in what:
    f32 = lambda a: a.astype(np.float32)
    for y in range(2012, 2020):
        b = B.load_year(y)
        m = eod._members(b, p) & ~b.early[:, None]
        r = eod.slot_returns(b, p)
        mus = {w: eod.slot_mean(b, p, w) for w in (5, 20, 40)}
        mu40 = mus[40]
        pos = eod.F._past_mean(np.where(np.isfinite(r), (r > 0).astype(float), np.nan), 40, 20)
        liq = eod._liq_group(b, p)
        sd, _ = eod._sigma(b, p)
        d, h, j = np.nonzero(m[:, None, :] & np.isfinite(mu40) & np.isfinite(r))
        pl.DataFrame({
            "session": b.dates[d], "slot": h.astype(np.int8), "col": b.col[j].astype(np.int32),
            "r": f32(r[d, h, j]), "mu5": f32(mus[5][d, h, j]), "mu20": f32(mus[20][d, h, j]),
            "mu40": f32(mu40[d, h, j]), "pos40": f32(pos[d, h, j]), "liq": liq[d, j],
            "sigma": f32(sd[d, j])}).write_parquet(f"{OUT}/slot_panel_{y}.parquet")
        print("panel", y, flush=True)
