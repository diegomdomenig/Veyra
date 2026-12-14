"""M1 LOC ladder: diagnostics and variants."""
import pickle
import time

import numpy as np
import polars as pl

from veyra.research.intraday import costs as C
from veyra.research.intraday.alphas import r2_auction_orders as R

pl.Config.set_tbl_rows(60)
pl.Config.set_tbl_cols(20)
SCR = "C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/r2_auction_orders"
t = time.time()
ctx = R.Ctx()
news = R.news_table()
HC = 2e-4
f2 = R.loc_fills(ctx, 2.0)
base = R.run_loc(ctx, 2.0, "moo", news=news, fills=f2, log_it=False)
tl = base.trades
# late SPY move (diagnostic, known after the close)
zs = R.spy_late_z(ctx)
dec_row = np.searchsorted(ctx.dates, tl["dec"].to_numpy().astype("datetime64[D]"))
tl = tl.with_columns(pl.Series("spy_z", zs[dec_row]))
# decomposition: auction dislocation vs continuous move after P0
lr = np.asarray(ctx.ad.last_reg, dtype=np.float64)
j = tl["col"].to_numpy()
with np.errstate(invalid="ignore", divide="ignore"):
    disl = np.log(ctx.ca[dec_row, j] / lr[dec_row, j]) / tl["s"].to_numpy()
tl = tl.with_columns(pl.Series("disl", disl), (pl.col("z") - pl.Series("disl", disl)).alias("cont"))
base.trades = tl


def g(df, by):
    return df.group_by(by).agg(pl.len().alias("n"), pl.col("session").n_unique().alias("days"),
                               (pl.col("gross").mean() * 1e4).alias("gross_bps")).sort(by)


print(g(tl.with_columns(pl.col("spy_z").abs().cut([1, 2, 3]).alias("b")), "b"))
print(g(tl.with_columns((pl.col("spy_z") * pl.col("side") < 0).alias("with_mkt")), "with_mkt"))
print(g(tl.with_columns((pl.col("disl") * pl.col("side") < 0).alias("disl_same_dir"),
                        pl.col("disl").abs().cut([0.5, 1, 2]).alias("b")), ["disl_same_dir", "b"]))
print("disl share of z:", (tl["disl"] / tl["z"]).median())
res = {}
res["nolate"] = R.resummarise(ctx, base, pl.col("spy_z").abs() <= 2, "M1 k=2 moo, days |SPY late z|<=2",
                              HC, True, "M1_loc_ladder", {"k": 2, "spy_late_max": 2})
res["nolate1"] = R.resummarise(ctx, base, pl.col("spy_z").abs() <= 1, "M1 k=2 moo, days |SPY late z|<=1",
                               HC, True, "M1_loc_ladder", {"k": 2, "spy_late_max": 1})
for k, v in res.items():
    print(k, v)
print(R.calendar_split(ctx, base))
# exits
for ex in ("vwap", "moc"):
    r = R.run_loc(ctx, 2.0, ex, news=news, fills=f2)
    print(r)
    print(r.by_year.select("year", "gross_bps"))
    res[ex] = r
r = R.run_loc(ctx, 2.0, "moo", news=None, fills=f2)
print("no news filter", r)
res["nonews_filter"] = r
r = R.run_loc(ctx, 2.0, "moo", news=news, fills=f2, cm=C.CostModel(auction_bps=3.0))
print("3bp", r)
res["3bp"] = r
# per-side, per-exchange by year
print(tl.group_by(pl.col("session").dt.year().alias("y"), "side").agg(
    (pl.col("gross").mean() * 1e4).alias("g")).pivot(on="side", index="y", values="g").sort("y"))
with open(f"{SCR}/m1b.pkl", "wb") as fh:
    pickle.dump({"base": tl, **{k: v.trades for k, v in res.items()}}, fh)
print("done", time.time() - t)
