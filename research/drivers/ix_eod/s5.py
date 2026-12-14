import numpy as np
from veyra.research.intraday import bars as B
for y in (2013, 2015, 2018):
    b = B.load_year(y); h = b.etf["SPY"]
    g = lambda f, k: np.asarray(getattr(b, f)[:, k, h], float)
    c71=g("close",71); v=g("vwap",72); hi=g("high",72); lo=g("low",72); c=g("close",72)
    hlc=(hi+lo+c)/3
    out=(v<lo*(1-1e-6))|(v>hi*(1+1e-6))
    rod = c71/g("close",0)-1
    q=np.quantile(rod[~b.early],[.2,.8]); lo_d=(rod<q[0])&~b.early; hi_d=(rod>q[1])&~b.early
    print(y, "out share", out[~b.early].mean().round(3),
          "| (v-hlc) bp down days", np.nanmean(((v-hlc)/c)[lo_d])*1e4, "up days", np.nanmean(((v-hlc)/c)[hi_d])*1e4,
          "| inside-range only: down", np.nanmean(((v-hlc)/c)[lo_d&~out])*1e4, "up", np.nanmean(((v-hlc)/c)[hi_d&~out])*1e4)
