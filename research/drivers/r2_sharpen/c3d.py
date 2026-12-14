import pickle, numpy as np, polars as pl
from pathlib import Path
from veyra.research.intraday import events as E, costs as C
from veyra.research.intraday.alphas import r2_sharpen as R, auction as AU, liq
pl.Config(tbl_rows=60, tbl_cols=30, tbl_width_chars=250)
CACHE = Path(r"C:\Users\diego\AppData\Local\Temp\claude\s\788439766341\scratchpad\ix_liq\cache")
SESS = liq.sessions(CACHE)
v = AU.View()
e2e = pickle.load(open(R.ROOT / "i4_e2e.pkl", "rb"))
print(list(e2e))
refs = pickle.load(open("refs.pkl", "rb"))
spec = E.Spec(exit="close", cost=C.CostModel(spread_model="quote"))
for k in e2e:
    if not k.startswith("C3"): continue
    t = e2e[k][2].with_columns(pl.col("session").cast(pl.Date))
    print(k); print(e2e[k][1])
    t = R.attach(t, v, {"dv_rank": v.dv_rank})
    print(R.group_t(t.with_columns(R.liq_label().alias("liq")), "liq"))
    print({n: R.overlap(t.with_columns(pl.col("side").cast(pl.Int8)), o) for n, o in refs.items()})
