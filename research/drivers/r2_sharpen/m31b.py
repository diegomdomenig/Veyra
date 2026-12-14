import pickle, numpy as np, polars as pl
from pathlib import Path
from veyra.research.intraday.alphas import r2_sharpen as R, liq
CACHE = Path(r"C:\Users\diego\AppData\Local\Temp\claude\s\788439766341\scratchpad\ix_liq\cache")
SESS = liq.sessions(CACHE)
logs = pickle.load(open("m31_logs.pkl", "rb"))
for k in ("C1 (liq) close, quote costs", "C2 (liq) close, quote costs", "C1 Jev no-news (a2) + no 8-K, close, quote costs", "C2 Jev no-news (a2) + no 8-K, close, quote costs"):
    s = logs[k]
    b5 = R.trailing_book(s, SESS, 5)
    d = s.group_by("session").agg(pl.col("gross").mean().alias("gm")).join(b5, on="session").with_columns(pl.col("session").dt.year().alias("y"))
    med = s.join(b5, on="session").filter(pl.col("session").dt.year() <= 2015)["book5"].median()
    for lab, h in (("fit", pl.col("y") <= 2015), ("confirm", pl.col("y") >= 2016)):
        x = d.filter(h)
        a = x.filter(pl.col("book5") > med)["gm"].to_numpy(); b = x.filter(pl.col("book5") <= med)["gm"].to_numpy()
        t = (a.mean() - b.mean()) / np.sqrt(a.var(ddof=1) / a.size + b.var(ddof=1) / b.size)
        print(k[:40], lab, "days", a.size, b.size, "day-mean bp", round(a.mean()*1e4, 1), round(b.mean()*1e4, 1), "day-level t", round(t, 2))
