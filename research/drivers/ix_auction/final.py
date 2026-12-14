import sys; sys.path.insert(0, r"C:\Users\diego\AppData\Local\Temp\claude\s\788439766341\scratchpad\ix_auction")
from common import *
import polars as pl
v = A.View()
print(HDR)
for k in A.CANDIDATES:
    r = A.run_candidate(v, k)
    print(row(r)); print("    years:", yrs(r))
    print("    liq:", [(g, n, round(x, 1)) for g, n, x, _ in A.by_liquidity(r).rows()])
    t = r.trades
    print("    uncapped gross %.2f n %d" % (t.filter(~pl.col("capped"))["gross"].mean() * 1e4, t.filter(~pl.col("capped")).height))
