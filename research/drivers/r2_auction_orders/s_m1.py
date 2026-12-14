"""M1 LOC ladder: first runs."""
import pickle
import sys
import time

import numpy as np
import polars as pl

from veyra.research.intraday.alphas import r2_auction_orders as R

pl.Config.set_tbl_rows(60)
pl.Config.set_tbl_cols(20)
SCR = "C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/r2_auction_orders"
t = time.time()
ctx = R.Ctx()
news = R.news_table()
print("ctx", time.time() - t, flush=True)
ctx.b5("vw1")
print("b5", time.time() - t, flush=True)
x = ctx.x_close
s = ctx.s_close
print("scale", time.time() - t, np.nanmedian(s[ctx.member]), flush=True)
out = {}
for k in (1.5, 2.0, 3.0):
    f = R.loc_fills(ctx, k)
    r = R.run_loc(ctx, k, "moo", news=news, fills=f)
    out[k] = r
    print(r, flush=True)
    print(r.by_year, flush=True)
r = out[2.0]
tl = r.trades
print(tl.group_by("side").agg(pl.len(), (pl.col("gross").mean() * 1e4).alias("g")))
print(tl.group_by("lx").agg(pl.len(), (pl.col("gross").mean() * 1e4).alias("g")))
print(R.liq_table(r))
with open(f"{SCR}/m1_first.pkl", "wb") as fh:
    pickle.dump({k: v.trades for k, v in out.items()}, fh)
print("done", time.time() - t)
sys.exit(0)
