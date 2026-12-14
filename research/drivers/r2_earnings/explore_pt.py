import polars as pl, numpy as np
from veyra.research.intraday.alphas import r2_earnings as R, auction as A
pl.Config.set_tbl_rows(60); pl.Config.set_tbl_cols(20); pl.Config.set_tbl_width_chars(200)
v = A.View()
arts = pl.read_parquet(R.ROOT / "analyst_articles.parquet")
ev = R.pt_events(v, arts)
ev = ev.with_columns(R.trailing_cut(ev, "innov", 0.9).alias("q90"), R.trailing_cut(ev, "innov", 0.1).alias("q10"),
                     R.trailing_cut(ev, "skill", 0.5).alias("skill_med"))
ev.write_parquet(R.ROOT / "pt_events.parquet")
e = ev.filter(pl.col("session").dt.year().is_between(2012, 2019))
print(e.height, e.select(pl.col("innov").is_not_null().mean(), pl.col("pmz").is_not_null().mean(), pl.col("y_id").is_not_null().mean()))
print(e.group_by(pl.col("session").dt.year()).agg(pl.len(), pl.col("innov").is_not_null().sum(), pl.col("q90").first(), pl.col("q10").first()).sort("session"))
def st(df, side="side"):
    x = df.filter(pl.col("y_id").is_not_null(), pl.col(side) != 0).with_columns((pl.col(side) * pl.col("y_id") * 1e4).alias("g"))
    dm = x.group_by("session").agg(pl.col("g").mean())["g"]
    tt = dm.mean() / (dm.std() / np.sqrt(len(dm))) if len(dm) > 2 else np.nan
    return f"n {x.height} ({x.height/2012:.2f}/d) g {x['g'].mean():.1f} t {tt:.2f}"
e = e.with_columns(pl.lit(1).cast(pl.Int8).alias("one"), pl.lit(-1).cast(pl.Int8).alias("neg"))
print("top decile innov long", st(e.filter(pl.col("innov") > pl.col("q90")), "one"))
print("bottom decile innov short", st(e.filter(pl.col("innov") < pl.col("q10")), "neg"))
ls = e.filter((pl.col("innov") > pl.col("q90")) | (pl.col("innov") < pl.col("q10"))).with_columns(pl.col("innov").sign().cast(pl.Int8).alias("side"))
print("decile spread book", st(ls))
print("pt up all long", st(e.filter(pl.col("pt_chg") > 0), "one"), "pt down short", st(e.filter(pl.col("pt_chg") < 0), "neg"))
# deciles of innov unconditional
e2 = e.filter(pl.col("innov").is_not_null()).with_columns((pl.col("innov").rank() / pl.len() * 10).floor().clip(0, 9).alias("dec"))
print(e2.group_by("dec").agg(pl.len(), (pl.col("y_id") * 1e4).mean().alias("y"), pl.col("innov").mean()).sort("dec"))
e2 = e.filter(pl.col("pt_chg").is_not_null()).with_columns((pl.col("pt_chg").rank() / pl.len() * 10).floor().clip(0, 9).alias("dec"))
print("pt_chg deciles", e2.group_by("dec").agg(pl.len(), (pl.col("y_id") * 1e4).mean().alias("y"), pl.col("pt_chg").mean()).sort("dec"))
sk = pl.col("skill") > pl.col("skill_med")
ga = pl.col("pmz").sign() == pl.col("innov").sign()
for lab, cond in [("skill", sk), ("gap", ga), ("skill+gap", sk & ga), ("low skill", ~sk)]:
    print(lab, st(ls.filter(cond)))
