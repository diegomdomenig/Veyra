from ana import *
base = load("close")
t = base.trades
for c in ["az","roib_a","ofi_a","ofi30_a","z30_a","spy_a","rshare","svr","svr_z","dtc","rvr","vsurp","news","vix","sigma","trf"]:
    s = t[c].cast(pl.Float64); s = s.filter(s.is_finite())
    print(c, [round(s.quantile(q),4) for q in (0, .1,.2, .4, .6, .8,.9, 1)])
