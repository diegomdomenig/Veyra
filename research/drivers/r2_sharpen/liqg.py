import pickle, polars as pl
from veyra.research.intraday.alphas import r2_sharpen as R, auction as AU
pl.Config(tbl_rows=60, tbl_cols=30, tbl_width_chars=250)
v = AU.View()
d = pickle.load(open("m31_logs.pkl", "rb"))
for k in ("C1 Jev no-news (a2) + no 8-K, close, quote costs", "C2 Jev no-news (a2) + no 8-K, close, quote costs"):
    t = d[k]
    if "dv_rank" not in t.columns: t = R.attach(t.with_columns(pl.col("session").cast(pl.Date)), v, {"dv_rank": v.dv_rank})
    print(k); print(R.group_t(t.with_columns(R.liq_label().alias("liq")), "liq"))
i3 = pl.read_parquet(R.ROOT / "i3_jc_close.parquet").filter(pl.col("cell") == "confirmed")
print("I3 confirmed"); print(R.group_t(i3.with_columns(R.liq_label().alias("liq")), "liq"))
i1 = pickle.load(open("i1_logs.pkl", "rb"))["I1 z3 MOO-MOC"]
t = i1[-1] if isinstance(i1, tuple) else i1
print(type(i1), len(i1) if isinstance(i1, tuple) else "", [type(x) for x in i1] if isinstance(i1, tuple) else "")
