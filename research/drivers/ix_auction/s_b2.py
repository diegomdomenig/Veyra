import sys; sys.path.insert(0, r"C:\Users\diego\AppData\Local\Temp\claude\s\788439766341\scratchpad\ix_auction")
from common import *
import polars as pl
v = A.View()
a = v.ad
z = A.premarket_gap(v)
news = np.asarray(a.nw_on) > 0
earn = np.asarray(a.earn) > 0
print(HDR)
res = {}
for cond, mask in (("earn", v.member & earn), ("news_noearn", v.member & news & ~earn)):
    for zz in (1, 2, 3, 4, 6, 8):
        sig = A.thresh(z, mask, zz, side=1)
        r = ev(v, sig, "id", f"follow pm-gap |z|>{zz} {cond}", "gap_follow_moo", {"z": zz, "cond": cond}, show_years=(zz in (2, 4)), liq=(zz in (2, 4)))
        res[(cond, zz)] = r
# split by side and by time window
for key in (("earn", 2), ("news_noearn", 2)):
    t = res[key].trades
    print(key, "by side:", t.group_by("side").agg(pl.len(), (pl.col("gross").mean()*1e4).alias("g")).sort("side").rows())
    print(key, "unhedged ret by side:", t.group_by("side").agg((pl.col("ret").mean()*1e4*pl.col("side").first()).alias("raw")).sort("side").rows())
