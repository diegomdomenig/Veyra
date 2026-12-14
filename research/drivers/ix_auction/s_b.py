import sys; sys.path.insert(0, r"C:\Users\diego\AppData\Local\Temp\claude\s\788439766341\scratchpad\ix_auction")
from common import *
v = A.View()
a = v.ad
z = A.premarket_gap(v)
news = np.asarray(a.nw_on) > 0
earn = np.asarray(a.earn) > 0
quiet = ~news & ~earn
pmv = np.asarray(a.pm_vol)
print("share with pm gap among members:", np.isfinite(z)[v.member].mean())
print(HDR)
for cond, mask in (("all", v.member), ("nonews", v.member & quiet), ("news_noearn", v.member & news & ~earn), ("earn", v.member & earn)):
    for zz in (2, 3, 4, 6):
        sig = A.thresh(z, mask, zz, side=-1)
        r = ev(v, sig, "id", f"fade pm-gap |z|>{zz} {cond}", "gap_fade_moo", {"z": zz, "cond": cond}, show_years=(zz == 3))
