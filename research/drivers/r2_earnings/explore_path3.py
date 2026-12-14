import polars as pl, numpy as np
from veyra.research.intraday.alphas import r2_earnings as R
pl.Config.set_tbl_rows(60); pl.Config.set_tbl_cols(20); pl.Config.set_tbl_width_chars(200)
t = pl.read_parquet(R.ROOT / "path_table.parquet")
t = t.with_columns(pl.col("pmz").sign().cast(pl.Int8).alias("gside"), pl.col("h").sign().cast(pl.Int8).alias("hside"))
t = t.with_columns(pl.when(pl.col("dv_rank") < 100).then(pl.lit("1-100")).when(pl.col("dv_rank") < 300).then(pl.lit("101-300")).when(pl.col("dv_rank") < 600).then(pl.lit("301-600")).otherwise(pl.lit("601+")).alias("liq"))
def st(df, side="side"):
    x = df.filter(pl.col("y_id").is_not_null(), pl.col(side) != 0).with_columns((pl.col(side) * pl.col("y_id") * 1e4).alias("g"))
    dm = x.group_by("session").agg(pl.col("g").mean())["g"]
    tt = dm.mean() / (dm.std() / np.sqrt(len(dm))) if len(dm) > 2 else np.nan
    return f"n {x.height} g {x['g'].mean():.1f} t {tt:.2f}"
c = t.filter("in_c")
for g in ["1-100", "101-300", "301-600", "601+"]:
    cg = c.filter(pl.col("liq") == g)
    print(g, "tape<30", st(cg.filter(pl.col("p_n") < 30), "gside"), "| tape>=30", st(cg.filter(pl.col("p_n") >= 30), "gside"))
print(c.group_by("liq").agg((pl.col("p_n") >= 30).mean()).sort("liq"))
for y in range(2012, 2020):
    cy = c.filter(pl.col("session").dt.year() == y)
    print(y, "thin", st(cy.filter(pl.col("p_n") < 30), "gside"), "| active", st(cy.filter(pl.col("p_n") >= 30), "gside"))
# by |pmz| bins
for lo, hi in [(4, 6), (6, 8), (8, 1e9)]:
    cz = c.filter(pl.col("pmz").abs() >= lo, pl.col("pmz").abs() < hi)
    print("z", lo, hi, "thin", st(cz.filter(pl.col("p_n") < 30), "gside"), "| active", st(cz.filter(pl.col("p_n") >= 30), "gside"))
# all earnings events with 2<|pmz|<4 and active tape
for lo, hi in [(1, 2), (2, 3), (3, 4)]:
    cz = t.filter(pl.col("pmz").abs() >= lo, pl.col("pmz").abs() < hi)
    print("all earn z", lo, hi, "thin", st(cz.filter(pl.col("p_n") < 30), "gside"), "| active", st(cz.filter(pl.col("p_n") >= 30), "gside"), "| active100", st(cz.filter(pl.col("p_n") >= 100), "gside"))
print("C book overlap: in_book share", c.select(pl.col("in_book").mean()), "active", c.filter(pl.col("p_n")>=30).select(pl.col("in_book").mean()))
print("C active outside book", st(c.filter(pl.col("p_n")>=30, ~pl.col("in_book")), "gside"), "inside book", st(c.filter(pl.col("p_n")>=30, pl.col("in_book")), "gside"))
print("C thin outside book", st(c.filter(pl.col("p_n")<30, ~pl.col("in_book")), "gside"), "inside", st(c.filter(pl.col("p_n")<30, pl.col("in_book")), "gside"))
