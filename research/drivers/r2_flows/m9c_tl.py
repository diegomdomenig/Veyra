import sys, numpy as np, polars as pl
sys.stdout.reconfigure(encoding="utf-8")
from veyra.research.intraday.alphas import auction as A, r2_flows as R
v = A.View(); sess = R.is_sessions(v.dates)
e = R.sp500_events(v).filter(pl.col("pit") & pl.col("trade_day").dt.year().is_between(2012, 2019))
for g, sub in {"add": e.filter(pl.col("action") == "add"), "del": e.filter((pl.col("action") == "delete") & pl.col("continues"))}.items():
    kn = sub.filter(pl.col("r_kn") >= 0)
    tl = R.hold_log(v, kn["r_kn"].to_numpy(), kn["r_kn"].to_numpy(), kn["col"].to_numpy(), -kn["flow"].to_numpy(), "open", "close")
    t, n = R.cluster_t(tl)
    print(g, "fade announcement morning: n", tl.height, "days", n, "gross %.1f t %.2f hit %.2f median %.1f" % (tl["gross"].mean()*1e4, t, (tl["gross"] > 0).mean(), tl["gross"].median()*1e4))
    print("   by year", tl.group_by(pl.col("session").dt.year()).agg(pl.len(), (pl.col("gross").mean()*1e4).round(1)).sort("session").rows())
    # announcement gap itself (MOC before -> MOO known) with the flow, for context
    tg = R.hold_log(v, kn["r_kn"].to_numpy() - 1, kn["r_kn"].to_numpy(), kn["col"].to_numpy(), kn["flow"].to_numpy(), "close", "open", max_abs=0.5)
    print("   announcement gap with flow: %.1f bp" % (tg["gross"].mean()*1e4))
