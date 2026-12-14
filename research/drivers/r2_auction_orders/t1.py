import time, polars as pl
from veyra.research.intraday.alphas import r2_auction_orders as R, _auction_data as AD
ad=AD.load(); ids=set(ad.ids)
t=time.time(); df=R._bars_month(2015,6,ids); print(df.shape, time.time()-t, df.estimated_size()/1e6)
t=time.time(); red=R.reduce_month(df); print(red.shape, time.time()-t)
print(red.filter(pl.col('security_id')=='SPY').head(2))
print(red.select(pl.all().null_count()).transpose(include_header=True).filter(pl.col('column_0')>0).head(70))
