import sys; sys.path.insert(0, r"C:\Users\diego\AppData\Local\Temp\claude\s\788439766341\scratchpad\ix_auction")
from common import *
L = A._lag
v = A.View()
a = v.ad
f = lambda x: np.asarray(x, dtype=np.float64)
mem = v.member
memp = L(mem.astype(float)) > 0
with np.errstate(all="ignore"):
    t_on = A.trailing(v, "on", 252)
    lr = np.log1p(v.ret)
    mom = L(A.ts_mean(lr, 231, 150), 22)
    rofi = L(f(a.rofi_1530))
    bvc = L(f(a.bvc_l15) / f(a.vol1545))
    l15 = L((f(a.c1545) / f(a.c1530) - 1) / v.sig_cc)
    dev_last = L((f(a.ca) / f(a.last_reg) - 1) / v.sig_cc)
    ivol = v.sig_cc
# overlap
def xc(x, y, ok):
    px, py = A.pct_rank(x, ok), A.pct_rank(y, ok)
    m = np.isfinite(px) & np.isfinite(py)
    return np.corrcoef(px[m], py[m])[0, 1]
win = (v.dates >= np.datetime64("2012-01-03"))
for nm, y in (("mom", mom), ("ivol", ivol), ("rofi", rofi), ("dev_last", dev_last)):
    print("rank corr t_on vs", nm, round(xc(t_on[win], y[win], mem[win]), 3))
print(HDR)
on_c = A.composite([(t_on, 1), (rofi, 1), (mom, 1), (bvc, -1), (l15, -1)], memp, 3)
id_c = A.composite([(t_on, -1), (dev_last, -1), (ivol, -1)], mem, 2)
for q in (0.01, 0.02, 0.05, 0.10):
    r1 = ev(v, A.tails(on_c, memp, q), "on", f"ON composite q{q:g}", "composite_on", {"parts": "t_on252,rofi,mom,-bvc,-l15", "q": q}, show_years=True, liq=(q == 0.02))
    r2 = ev(v, A.tails(id_c, mem, q), "id", f"ID composite q{q:g}", "composite_id", {"parts": "-t_on252,-dev_last,-ivol", "q": q}, show_years=True, liq=(q == 0.02))
    print(row(A.combine(v, [r1, r2], f"ON+ID composite q{q:g}", "composite_both", {"q": q})))
