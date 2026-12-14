import pickle, numpy as np, polars as pl
from pathlib import Path
from veyra.research.intraday.alphas import r2_sharpen as R, liq
CACHE = Path(r"C:\Users\diego\AppData\Local\Temp\claude\s\788439766341\scratchpad\ix_liq\cache")
SESS = liq.sessions(CACHE)
logs = pickle.load(open("m31_logs.pkl", "rb"))
def cl(x):  # trade-weighted mean, day-clustered se
    g = x.group_by("session").agg(pl.col("gross").sum().alias("s"), pl.len().alias("n"))
    s, n = g["s"].to_numpy(), g["n"].to_numpy().astype(float)
    m = s.sum() / n.sum(); u = s - m * n
    return m, np.sqrt((u**2).sum()) / n.sum(), len(n)
for k in logs:
    if "close, quote costs" not in k: continue
    s = logs[k]; b5 = R.trailing_book(s, SESS, 5)
    s = s.join(b5, on="session", how="left").with_columns(pl.col("session").dt.year().alias("y"))
    med = s.filter(pl.col("y") <= 2015)["book5"].median()
    for lab, h in (("fit", pl.col("y") <= 2015), ("confirm", pl.col("y") >= 2016)):
        x = s.filter(h)
        a = cl(x.filter(pl.col("book5") > med)); b = cl(x.filter(pl.col("book5") <= med))
        print(k[:44], lab, "hi", round(a[0]*1e4,1), a[2], "lo", round(b[0]*1e4,1), b[2], "diff t(day-cl)", round((a[0]-b[0])/np.hypot(a[1],b[1]),2))
    y = s.filter(pl.col("book5") > med).group_by("y").agg((pl.col("gross").mean()*1e4).round(1).alias("bp"), pl.len().alias("n")).sort("y")
    print("  kept by year", list(zip(y["y"].to_list(), y["bp"].to_list(), y["n"].to_list())))
