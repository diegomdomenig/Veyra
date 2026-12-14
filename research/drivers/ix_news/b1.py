import logging, time, sys
from datetime import date
logging.basicConfig(level=logging.INFO)
from veyra.research import slots
slots.acquire_slot()
from veyra.research import panel as P
from veyra.research.intraday.alphas import news as N
t=time.time()
p=P.cached()
y=int(sys.argv[1])
earn=N.earnings_releases(date(y-1,12,1), date(y,12,31))
print('earn', earn.height, earn['timing'].value_counts(), earn['time_src'].value_counts(), time.time()-t)
arts=N.load_articles(date(y-1,12,20), date(y,12,31))
print('arts', arts.height, time.time()-t)
out=N.build_year(y,p,arts,earn)
for k,v in out.items(): print(k, v.height); print(v.head(3))
print(time.time()-t)
import polars as pl
j=out['jumps']
print(j.select(pl.col('z').abs().gt(4.07).mean(), (pl.col('n_win')>0).mean(), (pl.col('nth')==0).mean()))
o=out['opens']; print(o.select(pl.col('zg').abs().gt(3).mean(), pl.col('zg').std(), (pl.col('over_news')>0).mean()))
