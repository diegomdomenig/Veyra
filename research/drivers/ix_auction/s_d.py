import sys; sys.path.insert(0, r"C:\Users\diego\AppData\Local\Temp\claude\s\788439766341\scratchpad\ix_auction")
from common import *
import polars as pl
from veyra.research.intraday import events as E
L = A._lag
v = A.View()
a = v.ad
mem = v.member
memp = L(mem.astype(float)) > 0
# SPY night effect: one trade a day
a0, a1 = np.datetime64("2012-01-03"), np.datetime64("2019-12-31")
w = (v.dates >= a0) & (v.dates <= a1)
for leg, x, sgn in (("on", v.spy_on, 1), ("id", v.spy_id, -1)):
    ok = w & np.isfinite(x)
    tl = pl.DataFrame({"session": v.dates[ok], "gross": sgn * x[ok], "cost": np.full(ok.sum(), 2e-4)}).with_columns(
        (pl.col("gross") - pl.col("cost")).alias("net"), pl.lit(False).alias("capped"))
    r = E.summarise(f"SPY {'long' if sgn>0 else 'short'} {leg}", A.AuctionSpec(hedge=None, leg=leg), tl, v.dates[w], 0)
    E.log_run(r, "auction", "night_effect", {"leg": leg, "sign": sgn})
    print(row(r)); print("   ", yrs(r))
print(HDR)
beta = v.beta
for q in (0.1, 0.02):
    r1 = ev(v, A.tails(beta, memp, q, 1), "on", f"beta on long-high q{q:g} unhedged", "beta_split", {"q": q}, hedge=False, show_years=True)
    r2 = ev(v, A.tails(beta, mem, q, -1), "id", f"beta id short-high q{q:g} unhedged", "beta_split", {"q": q}, hedge=False, show_years=True)
    print(row(A.combine(v, [r1, r2], f"beta split on+id q{q:g}", "beta_split")))
# characteristics (balanced long-short, hedged)
lr = np.log1p(v.ret)
with np.errstate(all="ignore"):
    mom = L(A.ts_mean(lr, 231, 150), 22)    # ~ months 12..2
    rev = L(A.ts_mean(lr, 21, 15))           # last month
    ivol = v.sig_cc
    size = -v.dv_rank                          # larger = more liquid
for name, s in (("mom12_1", mom), ("rev21", rev), ("ivol63", ivol), ("liquidity", size)):
    for leg in ("on", "id"):
        sc = L(s) if (leg == "on" and name in ("rev21",)) else s   # rev21 for 'on' must end at d-2 (on trade decided at d-1 15:45)
        ok = memp if leg == "on" else mem
        ev(v, A.tails(sc, ok, 0.1, 1), leg, f"{name} {leg} q0.1", "characteristic_split", {"char": name, "q": 0.1}, show_years=True)
