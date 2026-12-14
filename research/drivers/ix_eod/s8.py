from ana import *
base = load("close"); t = base.trades
big = t["spy_rod"].abs() >= 0.01
for nm, m in [("bigday", big), ("bigday_with_mkt", big & (t["spy_a"] > 0)), ("bigday_against_mkt", big & (t["spy_a"] < 0)), ("smallday", ~big)]:
    r = res(base, m, f"eod_{nm}", "eod_mim_cond"); print(row(r)); print("   ", years(r))
