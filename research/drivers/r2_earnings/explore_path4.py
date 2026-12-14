import polars as pl, numpy as np
from veyra.research.intraday.alphas import r2_earnings as R
t = pl.read_parquet(R.ROOT / "path_table.parquet")
t = t.with_columns(pl.col("pmz").sign().cast(pl.Int8).alias("gside"))
def st(df, side="side"):
    x = df.filter(pl.col("y_id").is_not_null(), pl.col(side) != 0).with_columns((pl.col(side) * pl.col("y_id") * 1e4).alias("g"))
    dm = x.group_by("session").agg(pl.col("g").mean())["g"]
    tt = dm.mean() / (dm.std() / np.sqrt(len(dm))) if len(dm) > 2 else np.nan
    return f"n {x.height} g {x['g'].mean():.1f} t {tt:.2f}"
x = R.call_disagree(t)
act = R.tape_active(t, 30)
print("I16 active tape", st(x.filter(act)), "thin", st(x.filter(~act)))
for lo in [1, 2, 3]:
    y = t.filter(pl.col("later").abs() >= lo).with_columns(pl.col("later").sign().cast(pl.Int8).alias("side"))
    print("later follow >=", lo, st(y), "| agrees gap", st(y.filter(pl.col("side") == pl.col("gside"))), "| against gap", st(y.filter(pl.col("side") != pl.col("gside"))), "| outside C", st(y.filter(~pl.col("in_c"))))
# C-tape and I16 overlap
ct = t.filter("in_c", act)
print("I16 in C-tape", x.join(ct.select("session", "security_id"), on=["session", "security_id"], how="semi").height, "of", x.height)
