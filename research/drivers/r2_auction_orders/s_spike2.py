import numpy as np, polars as pl, warnings
from veyra.research.intraday.alphas import _auction_data as AD
from veyra.research.intraday.alphas import r2_auction_orders as R
pl.Config.set_tbl_rows(200)
ad=AD.load(); md=R.load()
member=np.asarray(ad.member)>0
rows=[]
for a in range(0, ad.T, 250):
    z=slice(a,min(a+250,ad.T))
    v=np.asarray(md.v[z],dtype=np.float64)[:,:,10:29]   # 15:40..15:58
    p=np.asarray(md.p[z],dtype=np.float64)[:,:,9:29]
    warnings.simplefilter("ignore")
    share=v/v.sum(2,keepdims=True)
    ar=np.abs(np.diff(np.log(p),axis=2))
    lx=np.asarray(md.lx[z])
    for ex in (10,12):
        m=member[z]&(lx==ex)
        sh=np.nanmean(np.where(m[...,None],share,np.nan),axis=1)
        mar=np.nanmean(np.where(m[...,None],ar,np.nan),axis=1)
        for i,d in enumerate(range(z.start,z.stop)):
            if ad.early[d] or not np.isfinite(sh[i]).any(): continue
            # minute 15:40+k at index k
            rows.append((ad.dates[d],ex,sh[i,5]/sh[i,4],sh[i,10]/sh[i,9],sh[i,15]/sh[i,14],mar[i,5]/mar[i,4],mar[i,10]/mar[i,9],mar[i,15]/mar[i,14]))
df=pl.DataFrame(rows,schema=["session","ex","j45","j50","j55","r45","r50","r55"],orient="row").with_columns(pl.col("session").cast(pl.Date))
df.write_parquet(R.ROOT/"spike_jumps.parquet")
m=df.with_columns(pl.col("session").dt.strftime("%Y-%m").alias("ym")).group_by("ex","ym").agg(pl.all().exclude("session").median()).sort("ex","ym")
print(m.filter(pl.col("ym")>="2016-06"))
