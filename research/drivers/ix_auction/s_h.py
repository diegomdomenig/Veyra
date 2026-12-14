import sys; sys.path.insert(0, r"C:\Users\diego\AppData\Local\Temp\claude\s\788439766341\scratchpad\ix_auction")
from common import *
import polars as pl
L = A._lag
v = A.View()
a = v.ad
f = lambda x: np.asarray(x, dtype=np.float64)
mem = v.member; memp = L(mem.astype(float)) > 0
def detail(r, label):
    t = r.trades
    unc = t.filter(~pl.col("capped"))
    print(f"  [{label}] uncapped: n={unc.height} gross {unc['gross'].mean()*1e4:.2f} bp; capped gross {t.filter(pl.col('capped'))['gross'].mean()*1e4:.2f}")
    print(f"  [{label}] by side:", t.group_by("side").agg(pl.len(), (pl.col("gross").mean()*1e4).round(2)).sort("side").rows())
    print(f"  [{label}] liq:", [(g, n, round(x, 2)) for g, n, x, _ in A.by_liquidity(r).rows()])
    d = t["session"].dt.weekday()
    print(f"  [{label}] by weekday:", t.with_columns(d.alias("wd")).group_by("wd").agg((pl.col("gross").mean()*1e4).round(2)).sort("wd").rows())
print(HDR)
t_on = A.trailing(v, "on", 252)
# 1) window sensitivity
for w in (126, 504):
    s = A.trailing(v, "on", w)
    r1 = ev(v, A.tails(s, memp, 0.02), "on", f"on<-on w{w} q0.02", "persistence", {"src": "on", "w": w, "q": 0.02})
    r2 = ev(v, A.tails(s, mem, 0.02, -1), "id", f"id<-on w{w} q0.02 sgn-1", "persistence", {"src": "on", "w": w, "q": 0.02, "sign": -1})
    print(row(A.combine(v, [r1, r2], f"tug-of-war w{w} q0.02", "tug_of_war")))
# 2) daily-open returns instead of auction print (robustness of the open definition)
r_on_d, r_id_d = f(a.r_on), f(a.r_id)
s_d = L(A.ts_mean(r_on_d, 252, 126))
v2 = A.View(a); v2.r_on, v2.r_id = r_on_d, r_id_d
r1 = ev(v2, A.tails(s_d, memp, 0.02), "on", "DAILY-OPEN on<-on w252 q0.02", "persistence_dailyopen", {"q": 0.02})
r2 = ev(v2, A.tails(s_d, mem, 0.02, -1), "id", "DAILY-OPEN id<-on w252 q0.02 sgn-1", "persistence_dailyopen", {"q": 0.02})
print(row(A.combine(v2, [r1, r2], "DAILY-OPEN tug-of-war q0.02", "tug_of_war_dailyopen")))
# 3) only where the print and the daily open agree within 5 bp
agree = np.abs(f(a.oa) / f(a.open) - 1) < 5e-4
r1 = ev(v, A.tails(t_on, memp, 0.02) * agree, "on", "on<-on w252 q0.02 [oa~open]", "persistence_check", {"q": 0.02, "subset": "oa_eq_open"})
r2 = ev(v, A.tails(t_on, mem, 0.02, -1) * agree, "id", "id<-on w252 q0.02 [oa~open]", "persistence_check", {"q": 0.02, "subset": "oa_eq_open"})
# 4) details of the main candidates
q = 0.01
r1 = A.evaluate(v, A.tails(t_on, memp, q), "on", "x", log=False); detail(r1, "tug on 1%")
r2 = A.evaluate(v, A.tails(t_on, mem, q, -1), "id", "x", log=False); detail(r2, "tug id 1%")
z = A.premarket_gap(v)
earn = f(a.earn) > 0
r3 = A.evaluate(v, A.thresh(z, mem & earn, 4), "id", "x", log=False); detail(r3, "earn follow z4")
dev_last = L((f(a.ca) / f(a.last_reg) - 1) / v.sig_cc)
r4 = ev(v, A.tails(dev_last, mem, 0.01, -1), "id", "id(next day)<-dev_last reverse q0.01", "close_imbalance_nextday", {"signal": "dev_last", "q": 0.01}, show_years=True)
detail(r4, "dev_last 1%")
r4b = A.evaluate(v, A.tails(dev_last, mem, 0.02, -1), "id", "x", log=False); detail(r4b, "dev_last 2%")
# auction dollar volume of traded names
for lab, r in (("tug on", r1), ("earn", r3)):
    t = r.trades
    d = np.searchsorted(v.dates, t["session"].to_numpy().astype("datetime64[D]")); j = t["col"].to_numpy()
    print(lab, "median open-auction $vol", np.nanmedian(f(a.oa_vol)[d, j] * v.oa[d, j]), "median close-auction $vol", np.nanmedian(f(a.ca_vol)[d, j] * v.close[d, j]))
