import numpy as np, polars as pl, pickle, time
from veyra.research.intraday.alphas import r2_auction_orders as R
pl.Config.set_tbl_rows(40)
SCR = "C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/r2_auction_orders"
t=time.time()
ctx=R.Ctx(); news=R.news_table()
ev=R.open_events(ctx,news,1.0)
print(ev.height, time.time()-t, flush=True)
ev=ev.filter(pl.col("entry").is_finite(), pl.col("spy_entry").is_finite())
print(ev.group_by("year","delayed").len().pivot(on="delayed",index="year",values="len").sort("year"))
print(ev.group_by("delayed","news","earn").len().sort("delayed","news","earn"))
clean=~pl.col("news") & ~pl.col("earn")
out={}
dl=R.run_open_events(ctx, ev.filter(clean & pl.col("delayed")), "fade", "M4 delayed NYSE open, no news, fade", params={"set":"delayed_nonews"})
on=R.run_open_events(ctx, ev.filter(clean & ~pl.col("delayed") & (pl.col("otime")<9*60+31)), "fade", "M4 on-time NYSE open, no news, fade (control)", params={"set":"ontime_nonews"})
print(dl); print(dl.by_year.select("year","n","gross_bps").transpose()); print(on)
print("matched", R.matched_excess(dl,on))
out["dl"]=dl; out["on"]=on
fl=R.run_open_events(ctx, ev.filter(pl.col("news") & ~pl.col("earn") & pl.col("delayed")), "follow", "M4 delayed NYSE open, news, follow", params={"set":"delayed_news"})
fo=R.run_open_events(ctx, ev.filter(pl.col("news") & ~pl.col("earn") & ~pl.col("delayed") & (pl.col("otime")<9*60+31)), "follow", "M4 on-time NYSE open, news, follow (control)", params={"set":"ontime_news"})
print(fl); print(fo); print("matched follow", R.matched_excess(fl,fo))
out["fl"]=fl; out["fo"]=fo
print(R.liq_table(dl))
print(dl.trades.with_columns(pl.col("g").abs().cut([1.5,2,3,5]).alias("b")).group_by("b").agg(pl.len(),(pl.col("gross").mean()*1e4)).sort("b"))
print(dl.trades.with_columns(pl.col("otime").cut([573,575,580]).alias("b")).group_by("b").agg(pl.len(),(pl.col("gross").mean()*1e4)).sort("b"))
print(dl.trades.group_by("side").agg(pl.len(),(pl.col("gross").mean()*1e4)))
with open(f"{SCR}/m4.pkl","wb") as fh:
    pickle.dump({k:v.trades for k,v in out.items()},fh)
print("done",time.time()-t)
