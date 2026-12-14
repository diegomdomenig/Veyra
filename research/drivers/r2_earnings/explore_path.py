import polars as pl, numpy as np
from veyra.research.intraday.alphas import r2_earnings as R, auction as A
pl.Config.set_tbl_rows(60); pl.Config.set_tbl_cols(20); pl.Config.set_tbl_width_chars(200)
v = A.View()
t = R.path_table(v)
t = R.path_class(t)
t.write_parquet(R.ROOT / "path_table.parquet")
print(t.height, t.group_by("timing").len())
def st(df, side="side"):
    x = df.filter(pl.col("y_id").is_not_null()).with_columns((pl.col(side) * pl.col("y_id") * 1e4).alias("g"))
    dm = x.group_by("session").agg(pl.col("g").mean())["g"]
    tt = dm.mean() / (dm.std() / np.sqrt(len(dm))) if len(dm) > 2 else np.nan
    return dict(n=x.height, gbp=round(x["g"].mean(), 1), t=round(tt, 2))
t = t.with_columns(pl.col("pmz").sign().cast(pl.Int8).alias("gside"), pl.col("h").sign().cast(pl.Int8).alias("hside"))
print("C all", st(t.filter("in_c"), "gside"))
for k in ["confirmed", "middle", "rejected", "na"]:
    print("C", k, st(t.filter("in_c", pl.col("path") == k), "gside"), st(t.filter("in_c", pl.col("path") == k), "hside"))
print("coverage C path", t.filter("in_c").group_by("path", "timing").len().sort("path"))
for hz in [1, 2, 4]:
    for k in ["confirmed", "middle", "rejected"]:
        x = t.filter(pl.col("h").abs() >= hz, pl.col("path") == k)
        print("h>=", hz, k, st(x, "hside"), "outside C/book", st(x.filter(~pl.col("in_c"), ~pl.col("in_book")), "hside"))
# I16
for frac, mc in [(0.5, 1.0)]:
    x = R.call_disagree(t, frac, mc)
    print("I16", st(x), "outside", st(x.filter(~pl.col("in_c"), ~pl.col("in_book"))), "inC", st(x.filter("in_c")), x.filter("in_c").height)
    print(x.group_by(pl.col("session").dt.year()).agg(pl.len(), (pl.col("side")*pl.col("y_id")*1e4).mean()).sort("session"))
# call move continuation regardless
for mc in [1, 2, 3]:
    x = t.filter(pl.col("c").abs() >= mc, pl.col("cv_adv") >= 0.002).with_columns(pl.col("c").sign().cast(pl.Int8).alias("side"))
    print("call follow |c|>=", mc, st(x), "agree h", st(x.filter(pl.col("c").sign()==pl.col("h").sign())), "disagree", st(x.filter(pl.col("c").sign()!=pl.col("h").sign())))
# r (pre-market remainder) follow
for mc in [1, 2, 3]:
    x = t.filter(pl.col("r").abs() >= mc).with_columns(pl.col("r").sign().cast(pl.Int8).alias("side"))
    print("rest follow |r|>=", mc, st(x), "outside", st(x.filter(~pl.col("in_c"), ~pl.col("in_book"))))
