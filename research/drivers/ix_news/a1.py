import polars as pl, sys
sys.path.insert(0, '.')
from common import *
from veyra.research.intraday.alphas import news as N
nw, nn = jump_sets()
for ex in (6, "close", "close+5"):
    df = joined("jnews_z4.07", ex, nw)
    print("==== news jumps exit", ex, df.height)
    compact(df, catcol(), label="cat")
    compact(df, pl.col("cats_win").__and__(N.BIT["reactive"]).gt(0).alias("has_reactive"))
    compact(df, pl.col("gap_win").cut([1, 7, 30], labels=["<1d","1-7d","7-30d",">30d"]).cast(pl.String))
    compact(df, N.liq_group(pl.col("liq_rank")))
    compact(df, (pl.col("jump_bucket") // 12).alias("hour_from_open"))
    compact(df, pl.col("vs").cut([3, 10, 30]).cast(pl.String))
    compact(df, pl.col("z").abs().cut([5, 7, 10]).cast(pl.String))
    compact(df, pl.col("earn_day"))
    compact(df, (pl.col("bucket") - pl.col("jump_bucket")).alias("delay"))
    compact(df, pl.col("pre_ret").mul(pl.col("x").sign()).cut([-0.01, 0, 0.01, 0.03]).cast(pl.String).alias("pre_ret_aligned"))
    compact(df, pl.col("spy_rv20").cut([0.1, 0.15, 0.2]).cast(pl.String))
