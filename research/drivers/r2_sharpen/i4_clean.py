"""C1 (a2)+no 8-K end to end with eod.robust_vwap (clean bucket VWAPs for the stock and the SPY hedge)."""
import logging, pickle, polars as pl
from veyra.research import panel as P, slots
from veyra.research.intraday import events as E, costs as C
from veyra.research.intraday.alphas import r2_sharpen as R, eod
logging.basicConfig(level=logging.WARNING)
pl.Config(tbl_rows=60, tbl_cols=30, tbl_width_chars=250)
slots.acquire_slot()
p = P.cached()
spec = E.Spec(exit="close", cost=C.CostModel(spread_model="quote"))
name = "C1 Jev no-news (a2) + no 8-K, close, quote costs, clean VWAPs"
with eod.robust_vwap():
    r = E.run(R.overextension_r2(2.0, None, "jev_wide", True), spec, name=name, p=p)
E.log_run(r, R.FAMILY, "I4 end-to-end (quote costs, clean VWAPs)", {"news": "jev_wide", "no_8k": True, "clean_vwap": True})
print(r, flush=True); print(r.by_year)
t = r.trades.with_columns(pl.col("session").cast(pl.Date))
c2 = t.filter(pl.col("sd_d") >= 0.018) if "sd_d" in t.columns else None
print("cols", t.columns)
pickle.dump((r.summary, r.by_year, r.trades), open(R.ROOT / "i4_clean.pkl", "wb"))
