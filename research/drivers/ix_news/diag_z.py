import numpy as np
from veyra.research import slots
slots.acquire_slot()
from veyra.research import panel as P
from veyra.research.intraday import bars as B
from veyra.research.intraday.alphas import news as N
p=P.cached()
b=B.load_year(2016); prev=B.load_year(2015)
jp=N.jump_panel(b,p,prev)
z=jp['z']; st=b.col>=0
zz=z[:, 2:71, :][:, :, st]
tr=np.asarray(b.trades)[:, 2:71, :][:, :, st]
f=np.isfinite(zz)
a=np.abs(zz[f])
print('std', a.std(), 'mad*1.4826', np.median(a)*1.4826, 'frac>3', (a>3).mean(), '>4.07', (a>4.07).mean(), '>6', (a>6).mean())
# by trade count
t=tr[f]
for lo,hi in [(0,1),(1,20),(20,100),(100,1e9)]:
    m=(t>=lo)&(t<hi); print(lo,hi,m.mean(), (a[m]>3).mean(), np.median(a[m])*1.4826)
print('shape', np.round(np.nanmean(jp['shape'],0)[[0,1,2,3,6,12,30,40,60,70,76,77]],2))
