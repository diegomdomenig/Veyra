"""Post-hoc lever: LOC ladder placed at 15:58 (imbalance-offsetting orders), P0 = last trade at 15:58."""
import numpy as np, polars as pl
from veyra.research.intraday.alphas import r2_auction_orders as R
ctx=R.Ctx(); news=R.news_table()
for minute in (55, 58):
    i = minute - 30  # p index: end of the minute starting 15:(minute-1)... index i -> minute 15:30+i
    p0 = np.asarray(ctx.md.p[:, :, i - 1], dtype=np.float64)  # last trade at the end of 15:(minute-1) = 15:minute
    fresh = np.asarray(ctx.md.v[:, :, i - 10:i], dtype=np.float64).sum(2) > 0
    p0 = np.where(fresh & np.isfinite(ctx.cut), p0, np.nan)
    with np.errstate(invalid="ignore", divide="ignore"):
        x = np.where(ctx.close_ok, np.log(ctx.ca / p0), np.nan)
    s = R.robust_scale(x, 60, 40)
    ctx._c["p0"] = p0; ctx._c["s_close"] = s
    for k in (2.0, 3.0):
        f = R.loc_fills(ctx, k)
        r = R.run_loc(ctx, k, "moo", news=None, fills=f, name=f"M1-late (post hoc) LOC ladder at 15:{minute} k={k:g} MOO")
        print(r); print(r.by_year.select("year","gross_bps").transpose())
        print(r.trades.group_by("side").agg(pl.len(),(pl.col("gross").mean()*1e4)))
        print(R.liq_table(r))
# M2 robustness: without the week of 2015-08-24
ctx=R.Ctx()
for ex in ("moc","vwap6"):
    r=R.run_loo(ctx,2.0,ex,log_it=False)
    wk=pl.col("session").is_between(pl.date(2015,8,24),pl.date(2015,8,28))
    print(ex, "week share of P&L", r.trades.filter(wk)["gross"].sum()/r.trades["gross"].sum(), r.trades.filter(wk).height)
    print(R.resummarise(ctx,r,~wk,f"M2 k=2 {ex} ex 2015-08-24 week",2e-4))
    dm=r.daily.filter(pl.col("n")>0).with_columns((pl.col("gross")/pl.col("n")).alias("m"))["m"].mean()*1e4
    print("day-weighted mean bp", dm)
    print(r.trades.group_by("side").agg(pl.len(),(pl.col("gross").mean()*1e4)))
