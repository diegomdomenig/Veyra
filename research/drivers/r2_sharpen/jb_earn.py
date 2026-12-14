import pickle, numpy as np, polars as pl
from veyra.research.intraday.alphas import r2_sharpen as R, auction as AU
v = AU.View(); refs = pickle.load(open("refs.pkl", "rb"))
jb = refs["J-B"]
pos = {s: i for i, s in enumerate(v.ad.ids)}
d = np.searchsorted(v.dates, jb["session"].to_numpy().astype("datetime64[D]"))
j = np.array([pos.get(s, -1) for s in jb["security_id"]])
earn = np.asarray(v.ad.earn) > 0
e = np.where(j >= 0, earn[d, np.maximum(j, 0)], False)
jb = jb.with_columns(pl.Series("earn_day", e), pl.lit(0.0).alias("cost"), pl.col("gross").alias("net"))
print(R.group_t(jb, "earn_day"))
print(R.group_t(jb.with_columns(pl.col("session").dt.year().alias("y")).filter(~pl.col("earn_day")), "y"))
