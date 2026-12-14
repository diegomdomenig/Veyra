import numpy as np, warnings
warnings.simplefilter("ignore")
from veyra.research.intraday.alphas import auction as A
v = A.View()
a = v.ad
yrs = v.dates.astype("datetime64[Y]").astype(int) + 1970
m = v.member
for y in range(2010, 2020):
    r = (yrs == y)
    mm = m[r]
    oa_ok = np.asarray(a.oa_ok)[r][mm].mean()
    pm = np.isfinite(np.asarray(a.pm_gap)[r][mm]).mean()
    c45 = np.isfinite(np.asarray(a.c1545)[r][mm]).mean()
    nw = (np.asarray(a.nw_on)[r][mm] > 0).mean(); nd = (np.asarray(a.nw_day)[r][mm] > 0).mean()
    ea = (np.asarray(a.earn)[r][mm] > 0).mean()
    ron = np.nanmean(v.r_on[r][mm]) * 1e4; rid = np.nanmean(v.r_id[r][mm]) * 1e4
    g, o = np.asarray(a.pm_gap)[r], v.r_on[r]
    ok = mm & np.isfinite(g) & np.isfinite(o)
    c = np.corrcoef(g[ok], o[ok])[0, 1]
    print(y, f"oa_ok {oa_ok:.3f} pm {pm:.3f} c1545 {c45:.3f} news_on {nw:.3f} news_day {nd:.3f} earn {ea:.4f} r_on {ron:.2f} r_id {rid:.2f} corr(pm,on) {c:.3f} spy_on {np.nanmean(v.spy_on[r])*1e4:.2f} spy_id {np.nanmean(v.spy_id[r])*1e4:.2f} nan spy {np.isnan(v.spy_on[r]).sum()}")
print("diff r_on_a vs r_on:", np.nanmean(np.abs(v.r_on - np.asarray(a.r_on))[m]) * 1e4)
print("beta median", np.nanmedian(v.beta[m]))
