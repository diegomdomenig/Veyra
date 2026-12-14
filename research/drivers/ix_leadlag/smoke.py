import time, collections
import numpy as np
from veyra.research import slots
slots.acquire_slot()
from veyra.research import panel as P
from veyra.research.intraday import bars as B
from veyra.research.intraday.alphas import leadlag as L
t0=time.time(); p=P.cached(); print('panel', time.time()-t0)
b=B.load_year(2016)
t0=time.time(); c=L.context(b,p); print('ctx', time.time()-t0)
print(collections.Counter(c.etf_name[c.mem.any(0)]).most_common(30))
print('beta pct', np.percentile(c.beta[c.etf_col>=0],[5,25,50,75,95]))
z = c.res / (c.lvl[:,None,:]*c.shape[:,:,None])
m = c.mem[:,None,:] & c.fresh
for k in (0,1,5,30,60,77):
    zz=z[:,k][m[:,k]]; zz=zz[np.isfinite(zz)]
    print(k, 'rms z', np.sqrt(np.mean(zz**2)).round(3), 'shape', c.shape[100,k].round(3), np.mean(np.abs(zz)>3).round(4))
print('lvl median bp', np.nanmedian(c.lvl[c.mem])*1e4)
f=c.fwd(6); print('fwd6 rms bp', np.sqrt(np.nanmean(f[:, :, :1000][m[:, :, :1000]]**2))*1e4)
fc=c.fwd('close'); print('fwdclose mean bp', np.nanmean(fc[:, 5][c.mem[:,:]])*1e4, np.nanstd(fc[:,5][c.mem])*1e4)
