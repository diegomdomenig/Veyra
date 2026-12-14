import numpy as np, polars as pl
from veyra.research.intraday.alphas import r2_auction_orders as R
ctx=R.Ctx(); news=R.news_table()
for k in (1.5, 2.0, 3.0):
    f=R.loc_fills(ctx,k)
    r=R.run_loc(ctx,k,"moo",news=news,fills=f,beta=True, name=f"M1 LOC ladder k={k:g} moo beta-hedged")
    print(r); print(r.by_year.select("year","gross_bps").transpose())
    if k==2.0:
        zs=R.spy_late_z(ctx)
        dec=np.searchsorted(ctx.dates, r.trades["dec"].to_numpy().astype("datetime64[D]"))
        r.trades=r.trades.with_columns(pl.Series("spy_z",zs[dec]))
        print(R.resummarise(ctx,r,pl.col("spy_z").abs()<=2,"M1 k=2 beta, |SPY late z|<=2",2e-4,True,"M1_loc_ladder",{"k":2,"beta":True,"spy_late_max":2}))
        print(r.trades.group_by("side").agg(pl.len(),(pl.col("gross").mean()*1e4)))
