import sys; sys.path.insert(0, r"C:\Users\diego\AppData\Local\Temp\claude\s\788439766341\scratchpad\ix_auction")
from common import *
v = A.View()
ok = v.member
print(HDR)
for src, leg, sgn in (("on", "on", 1), ("id", "id", 1), ("on", "id", -1), ("id", "on", -1)):
    for w in (5, 21, 252):
        sc = A.trailing_on_safe(v, src, w) if leg == "on" else A.trailing(v, src, w)
        sig = A.tails(sc, ok, 0.05, side=sgn)
        ev(v, sig, leg, f"{leg}<-{src} w{w} q5% sgn{sgn:+d}", "persistence", {"src": src, "w": w, "q": 0.05, "sign": sgn}, show_years=True)
