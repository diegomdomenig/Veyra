import sys; sys.path.insert(0, r"C:\Users\diego\AppData\Local\Temp\claude\s\788439766341\scratchpad\ix_auction")
from common import *
L = A._lag
v = A.View()
mem = v.member; memp = L(mem.astype(float)) > 0
with np.errstate(all="ignore"):
    ok = np.isfinite(v.r_on) & np.isfinite(v.r_id)
    nr = np.where(ok, ((v.r_on > 0) & (v.r_id < 0)).astype(float) - ((v.r_on < 0) & (v.r_id > 0)).astype(float), np.nan)
    s = L(A.ts_mean(nr, 21, 15))
print(HDR)
ev(v, A.tails(L(s), memp, 0.05), "on", "Akbas NR-PR 21d on q0.05", "akbas_reversal", {"q": 0.05}, show_years=True)
ev(v, A.tails(s, mem, 0.05), "id", "Akbas NR-PR 21d id q0.05", "akbas_reversal", {"q": 0.05}, show_years=True)
ev(v, A.tails(L(s), memp, 0.05), "cc", "Akbas NR-PR 21d cc q0.05", "akbas_reversal", {"q": 0.05}, show_years=True)
