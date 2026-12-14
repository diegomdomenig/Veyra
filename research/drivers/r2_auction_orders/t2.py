import polars as pl
from datetime import date
from veyra.research.intraday.alphas import r2_auction_orders as R, _auction_data as AD
ad=AD.load(); ids=set(ad.ids)
df=R._bars_month(2015,6,ids)
x=df.filter(pl.col('ticker')=='AAPL', pl.col('session_date')==date(2015,6,1)).sort('ts')
print(x.filter(pl.col('mod')<600).select('ts','close','volume','vwap','mp'))
red=R.reduce_month(df)
print(red.filter(pl.col('o_1').is_null()).head(5).select('security_id','session_date','o_0','o_1','o_2','pm_n'))
print(red['pm_n'].describe())
