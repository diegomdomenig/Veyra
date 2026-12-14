import pickle, polars as pl
from veyra.research.intraday.alphas import r2_sharpen as R
pl.Config(tbl_rows=60, tbl_cols=30, tbl_width_chars=250, fmt_str_lengths=60)
def by(t, name):
    t = t.with_columns(pl.col("session").cast(pl.Date).dt.year().alias("y"))
    gcol = "gross"
    x = t.group_by("y").agg((pl.col(gcol).mean() * 1e4).round(1).alias("g")).sort("y")
    print(name[:70], dict(zip(x["y"].to_list(), x["g"].to_list())))
for f in ("i1_logs.pkl", "m6_logs.pkl", "m31_logs.pkl"):
    d = pickle.load(open(f, "rb"))
    for k, v in d.items():
        t = (v[-1] if isinstance(v, tuple) else getattr(v, "trades", v))
        if isinstance(t, pl.DataFrame) and "gross" in t.columns: by(t, f + ": " + k)
        else: print(f, k, type(v))
i3 = pl.read_parquet(R.ROOT / "i3_jc_close.parquet"); print(i3.columns)
