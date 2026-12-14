import pickle, polars as pl
from veyra.research.intraday.alphas import r2_sharpen as R, auction as AU
pl.Config(tbl_rows=60, tbl_cols=30, tbl_width_chars=250)
v = AU.View()
d = pickle.load(open(R.ROOT / "i5_e2e.pkl", "rb"))
refs = pickle.load(open("refs.pkl", "rb"))
t = R.attach(d["i5"][2].with_columns(pl.col("session").cast(pl.Date)), v, {"dv_rank": v.dv_rank})
print(R.group_t(t.with_columns(R.liq_label().alias("liq")), "liq"))
print({n: R.overlap(t.with_columns(pl.col("side").cast(pl.Int8)), o) for n, o in refs.items()})
print(t.group_by("side").agg(pl.len(), (pl.col("gross").mean()*1e4).round(1)))
