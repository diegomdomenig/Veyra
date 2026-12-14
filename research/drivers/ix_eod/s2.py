from ana import *
base = load("close")
t = base.trades
print(row(res(base, pl.Series([True]*t.height), "all", log=False)))
for sd in (1, -1):
    print(row(res(base, t["side"] == sd, f"side{sd}", "eod_scan_clean")))
binned(base, "az", [0.5, 1, 1.5, 2, 3, 5, 1e9], "eod_scan_clean")
binned(base, "rk", [0, .02, .1, .3, .7, .9, .98, 1.01], "eod_scan_clean")
q = lambda c: [-1e9] + [round(t[c].filter(t[c].is_finite()).quantile(x), 4) for x in (.2, .4, .6, .8)] + [1e9]
for c in ["roib_a", "rshare", "ofi_a", "ofi30_a", "z30_a", "spy_a", "svr", "svr_z", "dtc", "rvr", "vsurp", "vix", "sigma", "trf"]:
    print("---", c)
    binned(base, c, q(c), "eod_scan_clean")
print("--- news/earn")
for nm, m in [("news0", t["news"] == 0), ("news1+", t["news"] >= 1), ("news3+", t["news"] >= 3), ("earn", t["earn"]), ("noearn_nonews", (~t["earn"]) & (t["news"] == 0))]:
    print(row(res(base, m, nm, "eod_scan_clean")))
for l in range(4):
    print(row(res(base, t["liq"] == l, f"liq{l}", "eod_scan_clean")))
for c in ["tom", "opex", "opex_week", "quad", "russell", "msci", "nfp", "cpi", "gdp", "fomc", "macro"]:
    print(row(res(base, t[c], c, "eod_scan_clean")))
