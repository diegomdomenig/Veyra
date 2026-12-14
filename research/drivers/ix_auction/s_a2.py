import sys; sys.path.insert(0, r"C:\Users\diego\AppData\Local\Temp\claude\s\788439766341\scratchpad\ix_auction")
from common import *
v = A.View()
ok = v.member
print(HDR)
for scale in (False, True):
    sc = A.trailing(v, "on", 252, scale=scale)
    for q in (0.01, 0.02, 0.05, 0.10, 0.20):
        if q == 0.05 and not scale:
            continue
        r1 = ev(v, A.tails(sc, ok, q, 1), "on", f"on<-on w252 q{q:g} scale{int(scale)}", "persistence", {"src": "on", "w": 252, "q": q, "scale": scale}, show_years=True, liq=(q in (0.02,)))
        r2 = ev(v, A.tails(sc, ok, q, -1), "id", f"id<-on w252 q{q:g} scale{int(scale)} sgn-1", "persistence", {"src": "on", "w": 252, "q": q, "scale": scale, "sign": -1}, show_years=True, liq=(q in (0.02,)))
        rc = A.combine(v, [r1, r2], f"tug-of-war on+id w252 q{q:g} scale{int(scale)}", "tug_of_war")
        print(row(rc))
