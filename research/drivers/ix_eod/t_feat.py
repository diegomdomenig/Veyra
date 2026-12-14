import os, time
os.environ.setdefault("VEYRA_EVAL_SLOTS", "4")
from veyra.research import slots
slots.acquire_slot()
from veyra.research import panel as P
from veyra.research.intraday import bars as B
from veyra.research.intraday.alphas import eod
t0=time.time()
p = P.cached()
print("panel", time.time()-t0)
b = B.load_year(2018); prev = B.load_year(2017)
t0=time.time()
f = eod.eod_features(b, p, prev)
print("feat", time.time()-t0, f.shape)
print(f.describe())
print(f.null_count())
