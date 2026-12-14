import numpy as np, polars as pl, pickle, time
from veyra.research.intraday import costs as C
from veyra.research.intraday.alphas import r2_auction_orders as R
pl.Config.set_tbl_rows(40)
SCR = "C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/r2_auction_orders"
t=time.time()
ctx=R.Ctx()
lb,ls,ok=R.loo_orders(ctx,2.0)
print("eligible/day", ok.sum()/ctx.T, "s median", np.nanmedian(ctx.s_open[ok]), flush=True)
print("eligible by year", [(y, ok[(ctx.dates>=np.datetime64(f'{y}-01-01'))&(ctx.dates<=np.datetime64(f'{y}-12-31'))].sum()/252) for y in range(2012,2020)])
out={}
for k in (1.5,2.0,3.0):
    r=R.run_loo(ctx,k,"moc")
    print(r, flush=True); print(r.by_year.select("year","n","gross_bps").transpose())
    out[k]=r
r=out[2.0]
print(R.liq_table(r))
print(r.trades.group_by("side").agg(pl.len(),(pl.col("gross").mean()*1e4)))
print(r.trades.group_by("lx").agg(pl.len(),(pl.col("gross").mean()*1e4)))
print(R.calendar_split(ctx,r))
r6=R.run_loo(ctx,2.0,"vwap6"); print(r6); print(r6.by_year.select("year","gross_bps").transpose()); out["vwap6"]=r6
tf=R.third_fridays(ctx.dates)
sub=tf[:,None] & (ctx.v.dv_rank < 500)
for k in (1.5, 2.0):
    rt=R.run_loo(ctx,k,"moc",subset=sub,name=f"M2 LOO ladder k={k:g} third Fridays, top 500")
    print(rt); out[f"tf{k}"]=rt
r3=R.run_loo(ctx,2.0,"moc",cm=C.CostModel(auction_bps=3.0),name="M2 LOO k=2 3bp stress"); print(r3)
with open(f"{SCR}/m2.pkl","wb") as fh:
    pickle.dump({k:v.trades for k,v in out.items()},fh)
print("done",time.time()-t)
