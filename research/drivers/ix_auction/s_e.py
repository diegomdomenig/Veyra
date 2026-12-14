import sys; sys.path.insert(0, r"C:\Users\diego\AppData\Local\Temp\claude\s\788439766341\scratchpad\ix_auction")
from common import *
L = A._lag
v = A.View()
a = v.ad
f = lambda x: np.asarray(x, dtype=np.float64)
mem = v.member
memp = L(mem.astype(float)) > 0
with np.errstate(all="ignore"):
    ca, lr_, vw = f(a.ca), f(a.last_reg), f(a.vwap_l30)
    dev_last = (ca / lr_ - 1) / v.sig_cc
    dev_vwap = (ca / vw - 1) / v.sig_cc
    sh = f(a.ca_share)
    abn_share = np.log(sh) - L(A.ts_mean(np.log(sh), 21, 10))
    print("median ca_share", np.nanmedian(sh[mem]), "frac |ca/last-1|>0", np.nanmean(np.abs(ca/lr_-1)[mem] > 1e-9))
print(HDR)
for name, s in (("dev_last", dev_last), ("dev_vwap", dev_vwap), ("abn_share", abn_share)):
    sc = L(s)  # known after d-1's close
    for q in (0.02, 0.10):
        ev(v, A.tails(sc, memp, q, -1), "on", f"INFO-ONLY on<-{name} reverse q{q:g}", "close_imbalance_info", {"signal": name, "q": q, "tradable": False}, show_years=(q == 0.02))
        ev(v, A.tails(sc, mem, q, -1), "id", f"id(next day)<-{name} reverse q{q:g}", "close_imbalance_nextday", {"signal": name, "q": q}, show_years=(q == 0.02))
# abnormal share interacted with direction: high share & up-dev
