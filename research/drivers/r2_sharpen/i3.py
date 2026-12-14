import logging, numpy as np, polars as pl
from veyra.research import panel as P, slots
from veyra.research.intraday.alphas import r2_sharpen as R
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
slots.acquire_slot()
p = P.cached()
ev = R.jc_events()
print("J-C events", ev.height, "gross h60", round(ev["g_h60"].mean() * 1e4, 2))
t = R.minute_close_trades(ev, p)
t.write_parquet(R.ROOT / "i3_jc_close.parquet")
print(t.height)
