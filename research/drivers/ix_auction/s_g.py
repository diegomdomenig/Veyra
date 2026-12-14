import sys; sys.path.insert(0, r"C:\Users\diego\AppData\Local\Temp\claude\s\788439766341\scratchpad\ix_auction")
from common import *
from veyra.research import slots, panel as P
from veyra.research.intraday import events as E
slots.acquire_slot()
p = P.cached()
v = A.View()
print(HDR)
for cond, mode, z, ex in (("nonews", "fade", 3, "close"), ("nonews", "fade", 3, 12), ("nonews", "fade", 6, "close"),
                          ("earn", "follow", 3, "close"), ("earn", "follow", 6, "close"),
                          ("news", "follow", 3, "close"), ("news", "follow", 6, "close")):
    r = E.run(A.gap_signal(v, cond, z, mode), E.Spec(exit=ex), name=f"post-open gap {mode} {cond} |z|>{z} exit {ex}", p=p)
    E.log_run(r, "auction", "gap_post_open", {"cond": cond, "mode": mode, "z": z, "exit": ex})
    print(row(r)); print("    years:", yrs(r))
