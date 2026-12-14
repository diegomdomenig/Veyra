import sys, numpy as np, polars as pl
sys.stdout.reconfigure(encoding="utf-8")
from veyra.research.intraday.alphas import auction as A, r2_flows as R
v = A.View(); sess = R.is_sessions(v.dates)
e = R.paydate_events(v).filter(pl.col("top"))
tl = R.hold_log(v, e["dec"].to_numpy(), e["r_pay"].to_numpy(), e["col"].to_numpy(), np.ones(e.height), "close", "open")
print(R.summarise("check", tl, sess, "M13", log=False))
