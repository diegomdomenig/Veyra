import polars as pl, numpy as np
from veyra.research.intraday.alphas import r2_earnings as R
pl.Config.set_tbl_rows(60); pl.Config.set_tbl_cols(20); pl.Config.set_tbl_width_chars(200)
t = pl.read_parquet(R.ROOT / "path_table.parquet")
t = t.with_columns(pl.col("pmz").sign().cast(pl.Int8).alias("gside"), pl.col("h").sign().cast(pl.Int8).alias("hside"))
def st(df, side="side"):
    x = df.filter(pl.col("y_id").is_not_null(), pl.col(side) != 0).with_columns((pl.col(side) * pl.col("y_id") * 1e4).alias("g"))
    dm = x.group_by("session").agg(pl.col("g").mean())["g"]
    tt = dm.mean() / (dm.std() / np.sqrt(len(dm))) if len(dm) > 2 else np.nan
    return dict(n=x.height, gbp=round(x["g"].mean(), 1), t=round(tt, 2))
x = R.call_disagree(t)
print("I16 gap agrees with call", st(x.filter(pl.col("gside") == pl.col("side"))), "gap against call", st(x.filter(pl.col("gside") != pl.col("side"))))
print("I16 pmz null", x.filter(pl.col("pmz").is_null()).height)
print("I16 by timing", [ (k, st(x.filter(pl.col("timing")==k))) for k in ["amc","bmo"]])
for frac in [0.25, 0.5, 1.0]:
    for mc in [0.5, 1.0, 2.0]:
        for mv in [0.0, 0.002, 0.005]:
            y = R.call_disagree(t, frac, mc, mv)
            print(f"frac {frac} min_c {mc} vol {mv}", st(y), "out", st(y.filter(~pl.col("in_c"), ~pl.col("in_book"))))
x = x.with_columns(pl.when(pl.col("dv_rank") < 100).then(pl.lit("1-100")).when(pl.col("dv_rank") < 300).then(pl.lit("101-300")).when(pl.col("dv_rank") < 600).then(pl.lit("301-600")).otherwise(pl.lit("601+")).alias("liq"))
for g in ["1-100", "101-300", "301-600", "601+"]:
    print(g, st(x.filter(pl.col("liq") == g)))
print("h size dist in I16", x.select(pl.col("h").abs().quantile([0.25]) if False else pl.col("h").abs().median(), pl.col("c").abs().median(), pl.col("g_p").abs().median()))
# M30: C restricted to path availability
c = t.filter("in_c")
print("C with path", st(c.filter(pl.col("path") != "na"), "gside"), "C without", st(c.filter(pl.col("path") == "na"), "gside"))
print("C na reason", c.filter(pl.col("path")=="na").select(pl.col("h_px").is_null().mean(), pl.col("p_px").is_null().mean(), pl.col("h_a").is_null().mean()))
# C na: by h_n availability, by pm volume proxy p_n
for lo, hi in [(0, 3), (3, 10), (10, 30), (30, 100), (100, 1e9)]:
    print("C by p_n", lo, hi, st(c.filter(pl.col("p_n") >= lo, pl.col("p_n") < hi), "gside"))
