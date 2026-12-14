import numpy as np, polars as pl, pickle, time
from veyra.research.intraday import costs as C
from veyra.research.intraday.alphas import r2_auction_orders as R
pl.Config.set_tbl_rows(40)
SCR = "C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/r2_auction_orders"
t=time.time()
ctx=R.Ctx()
fp=R.footprint(ctx)
print("fp", time.time()-t, flush=True)
J, zJ, vr = fp["J"], fp["zJ"], fp["vr"]
m = ctx.member & np.isfinite(zJ) & np.isfinite(vr)
print("triggers/day z3 v3:", ((np.abs(zJ)>=3)&(vr>=3)&m).sum()/ctx.T, " z3:", ((np.abs(zJ)>=3)&m).sum()/ctx.T)
# validation: J sign vs the rest of the close (print over the last trade at t0+2)
with np.errstate(invalid="ignore", divide="ignore"):
    rest = np.log(ctx.ca / ctx.p_at(1))
    disl = np.log(ctx.ca / np.asarray(ctx.ad.last_reg, dtype=np.float64))
trig = m & (np.abs(zJ)>=3) & (vr>=3)
for nm, x in (("t0+2 -> print", rest), ("last trade -> print", disl)):
    a = np.sign(J[trig]) * x[trig]
    a = a[np.isfinite(a)]
    print(nm, "mean signed bp", a.mean()*1e4, "share same sign", (a>0).mean())
out={}
for leg in ("B","A","B_moc"):
    r=R.run_footprint(ctx,leg,3.0,3.0)
    print(r, flush=True); print(r.by_year.select("year","n","gross_bps").transpose())
    print(R.liq_table(r))
    out[leg]=r
# sensitivity of leg B
for z,vm in ((2.0,2.0),(3.0,1.0),(4.0,3.0),(5.0,5.0)):
    r=R.run_footprint(ctx,"B",z,vm)
    print(r, flush=True)
    out[f"B_{z}_{vm}"]=r
r=R.run_footprint(ctx,"B",3.0,3.0,cm=C.CostModel(auction_bps=3.0),name="M3 leg B 3bp stress")
print(r)
b=out["B"]
print(b.trades.group_by("side").agg(pl.len(),(pl.col("gross").mean()*1e4)))
print(b.trades.group_by("lx").agg(pl.len(),(pl.col("gross").mean()*1e4)))
print(R.calendar_split(ctx,b))
with open(f"{SCR}/m3.pkl","wb") as fh:
    pickle.dump({k:v.trades for k,v in out.items()},fh)
print("done",time.time()-t)
