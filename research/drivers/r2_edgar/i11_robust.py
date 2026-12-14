import numpy as np, polars as pl
from veyra.research.intraday.alphas import r2_edgar as X
cx = X.Ctx(); v = cx.v
ev = cx.one_per_company(pl.read_parquet(X.OUT / "i11_events.parquet").filter(pl.col("member")))
on = ev.filter(pl.col("kind") == X.OVERNIGHT)
r = X.eval_overnight(cx, cx.to_signal(on), "diag", "diag", log_run=False)
tl = r.trades
d = np.searchsorted(v.dates, tl["session"].to_numpy().astype("datetime64[D]")); j = tl["col"].to_numpy()
ok = np.asarray(v.ad.oa_ok)[d, j] > 0
rid = np.asarray(v.ad.r_id, dtype=np.float64)[d, j]
spy_open_close = v.spy_id[d]
side = tl["side"].to_numpy()
print("auction print ok share", ok.mean(), "gross on ok", tl.filter(pl.Series(ok))["gross"].mean()*1e4)
print("daily-open version gross", np.nanmean(side*(rid - spy_open_close))*1e4)
# entry 09:35-09:40 VWAP instead of the auction (vw0940 -> close)
vw = np.asarray(v.ad.vw0940, dtype=np.float64)[d, j]
g2 = side*(v.close[d, j]/vw - 1 - spy_open_close)
print("09:35-09:40 VWAP to close (SPY from its open):", np.nanmean(g2)*1e4, np.isfinite(g2).mean())
