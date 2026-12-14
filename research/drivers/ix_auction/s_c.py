import sys; sys.path.insert(0, r"C:\Users\diego\AppData\Local\Temp\claude\s\788439766341\scratchpad\ix_auction")
from common import *
L = A._lag
v = A.View()
a = v.ad
mem_prev = L(v.member.astype(float)) > 0
f = lambda x: np.asarray(x, dtype=np.float64)
with np.errstate(all="ignore"):
    vol = f(a.vol1545)
    scores = {
        "day_so_far_open": A.day_so_far(v, "open"),
        "day_so_far_close": A.day_so_far(v, "close"),
        "abn_volume": A.abn_volume(v),
        "ofi_1530": f(a.ofi_1530) / f(a.vol_1530),
        "rofi_1530": f(a.rofi_1530),
        "bvc_l15": f(a.bvc_l15) / vol,
        "last15_ret": (f(a.c1545) / f(a.c1530) - 1) / v.sig_cc,
        "abs_day": np.abs(A.day_so_far(v, "close")),
    }
print(HDR)
for k, s in scores.items():
    sc = L(s)  # info of session d-1 -> overnight trade ending at d
    for q in (0.02, 0.10):
        ev(v, A.tails(sc, mem_prev, q, 1), "on", f"on<-{k} q{q:g}", "close_to_open", {"signal": k, "q": q}, show_years=(q == 0.02))
# sparse events: news today, earnings tonight (long only vs SPY)
nwd = L(f(a.nw_day) > 0)
ev(v, np.where(nwd & mem_prev, 1, 0).astype(np.int8), "on", "on long news-today", "close_to_open", {"signal": "nw_day"}, show_years=True)
ern = f(a.earn) > 0
ev(v, np.where(ern & mem_prev, 1, 0).astype(np.int8), "on", "on long earnings-tonight", "close_to_open", {"signal": "earn"}, show_years=True)
