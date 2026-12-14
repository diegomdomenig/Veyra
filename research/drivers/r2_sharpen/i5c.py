import pickle, numpy as np, polars as pl
sets = pickle.load(open("i5_sets.pkl", "rb"))
print({k: (v.height, v.columns[:12]) for k, v in sets.items()})
def cl(x):
    g = x.group_by("session").agg(pl.col("gross").sum().alias("s"), pl.len().alias("n"))
    s, n = g["s"].to_numpy(), g["n"].to_numpy().astype(float)
    m = s.sum() / n.sum(); u = s - m * n
    return m, np.sqrt((u**2).sum()) / n.sum(), len(n)
s = sets["news"].filter(pl.col("jump_sh").is_finite()).with_columns(pl.col("session").dt.year().alias("y"))
mid = (pl.col("jump_sh") > -0.00821) & (pl.col("jump_sh") <= 0.285)
for lab, h in (("fit", pl.col("y") <= 2015), ("confirm", pl.col("y") >= 2016)):
    x = s.filter(h); a = cl(x.filter(mid)); b = cl(x.filter(~mid)); p = cl(x)
    print(lab, "mid", round(a[0]*1e4,1), "rest", round(b[0]*1e4,1), "parent", round(p[0]*1e4,1), "mid-rest t(day-cl)", round((a[0]-b[0])/np.hypot(a[1],b[1]),2))
s = sets["c3"].filter(pl.col("late_sh").is_finite()).with_columns(pl.col("session").dt.year().alias("y"))
