import numpy as np, polars as pl
from datetime import date
from veyra.research import ph
from veyra.research.intraday import ph_news as N
from veyra.research.intraday.alphas import r2_sharpen as RS
for w in ("is", "ph"):
    v = N.view(w, allow_ph=True); arrs = N.n3_arrays(v, w); a0, a1 = ph.window(w)
    lo = date(2011, 12, 1) if w == "is" else N.PH_WARMUP
    a = RS.overnight_articles(v.dates, v.ad.early.astype(bool), a=RS.jev_scores(lo, a1))
    nd = RS.name_days(a.filter(pl.col("session").is_between(a0, a1)))
    sig0 = RS.nd_signal(v, nd); gz = RS.premarket_z(v, arrs, "cc")
    late = np.nan_to_num(np.asarray(arrs["late_vol"], dtype=np.float64))
    yrs = v.dates.astype("datetime64[Y]").astype(int) + 1970
    for y in sorted(set(yrs[(v.dates >= np.datetime64(a0)) & (v.dates <= np.datetime64(a1))])):
        m = yrs == y
        s = sig0[m]; g = gz[m]; l = late[m]
        with np.errstate(invalid="ignore"):
            print(w, y, "name-days", int((s != 0).sum()), "agree z>=2", int(((s * g >= 2)).sum()), "and late_vol", int(((s * g >= 2) & (l >= 2000)).sum()), "member", int(((s * g >= 2) & (l >= 2000) & v.member[m]).sum()))
