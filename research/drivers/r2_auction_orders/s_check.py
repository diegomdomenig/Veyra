import numpy as np, polars as pl
from datetime import date
from veyra.research.intraday.alphas import r2_auction_orders as R
from veyra.intraday import trades as TR
pl.Config.set_tbl_cols(20)
ctx=R.Ctx()
f=R.loc_fills(ctx,2.0)
rng=np.random.default_rng(1)
for i in rng.choice(f['d'].size,4,replace=False):
    d,j=f['d'][i],f['j'][i]
    sid=ctx.ad.ids[j]; day=ctx.dates[d].astype(object)
    print(sid, day, 'lx',ctx.lx[d,j],'cut',ctx.cut[d,j],'side',f['side'][i],'p0',f['p0'][i],'s',f['s'][i],'lim',f['limit'][i],'ca',ctx.ca[d,j],'close',ctx.close[d,j],'z',f['z'][i])
    print('  next oa',ctx.oa[d+1,j],'r_on next',ctx.v.r_on[d+1,j], 'check', ctx.oa[d+1,j]/ctx.close[d,j]-1)
    b=R._bars_month(day.year,day.month,{sid})
    x=b.filter(pl.col('security_id')==sid,pl.col('session_date')==day,pl.col('mod').is_between(int(ctx.cut[d,j])-4,int(ctx.cut[d,j])+1)).sort('ts').select('ts','close','volume')
    print(x)
    t=TR.scan([day.year]).filter(pl.col('security_id')==sid,pl.col('session_date')==day).select('close_auction_price','close_auction_time','close_auction_source','last_regular','listing_exchange').collect()
    print(t)
