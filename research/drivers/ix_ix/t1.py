import time, numpy as np
from veyra.research import slots, panel
slots.acquire_slot()
p = panel.cached()
print(p.T, p.N, p.dates[0], p.dates[-1])
from veyra.research.alphas.ix import _ix_data as X
from veyra.research.intraday import bars as B
t=time.time()
b = B.load_year(2015, fields=("open","high","low","close","volume"))
st = X._year_stats(b, p)
print("secs", time.time()-t)
for k,v in st.items():
    print(f"{k:12s} nan={np.isnan(v).mean():.3f} med={np.nanmedian(v):.4g} p05={np.nanpercentile(v,5):.4g} p95={np.nanpercentile(v,95):.4g}")
