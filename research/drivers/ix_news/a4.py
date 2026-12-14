import polars as pl, sys
sys.path.insert(0, '.')
from common import *
from sets import opens_full, cand_sets
from veyra.research.intraday.alphas import news as N
E = pl.read_parquet(N.CACHE / "earn_events.parquet").with_columns(pl.lit(1).alias("dec_bucket"))
sg = pl.col("g").sign()
E = E.with_columns(
    pl.when((pl.col("eps_surprise_raw").sign()*sg > 0) & (pl.col("revenue_surprise_percent").sign()*sg > 0)).then(pl.lit("gap_agrees_both"))
    .when((pl.col("eps_surprise_raw").sign()*sg < 0) & (pl.col("revenue_surprise_percent").sign()*sg < 0)).then(pl.lit("gap_against_both"))
    .when(pl.col("eps_surprise_raw").is_null() | pl.col("revenue_surprise_percent").is_null()).then(pl.lit("missing"))
    .otherwise(pl.lit("mixed")).alias("agree"),
    (pl.col("hl_guide").cast(pl.Float64)*sg).cast(pl.String).fill_null("none").alias("guide_vs_gap"))
for nm in ("c2_earn_mid_fade", "c1_earn_big_vol"):
    for ex in ("close", "next_close"):
        df = joined(nm, ex, E)
        print("====", nm, ex, df.height)
        compact(df, "agree")
        compact(df, "guide_vs_gap")
        compact(df, pl.col("vs_open").cut([3, 6, 12]).cast(pl.String), label="vs_open")
        compact(df, N.liq_group(pl.col("liq_rank")), label="liq")
        compact(df, "timing")
        compact(df, sg.cast(pl.String), label="gap_sign")
        compact(df, pl.col("importance").cast(pl.String), label="importance")
        compact(df, (pl.col("g") - pl.col("g_on")).sign().mul(sg).cast(pl.String), label="first10m_with_gap")
nw, nn = jump_sets()
for ex in (6, "close"):
    df = joined("jnonews_z4.07", ex, nn)
    print("==== no-news jumps", ex)
    compact(df, pl.col("vs").cut([2, 5, 10]).cast(pl.String), label="vs")
    compact(df, pl.col("z").abs().cut([5, 7]).cast(pl.String), label="z")
    compact(df, N.liq_group(pl.col("liq_rank")), label="liq")
    compact(df, (pl.col("jump_bucket") // 12), label="hour")
    compact(df, pl.col("pre_ret").mul(pl.col("x").sign()).cut([-0.01, 0, 0.01]).cast(pl.String), label="pre_ret_aligned")
    compact(df, pl.col("spy_rv20").cut([0.1, 0.15]).cast(pl.String), label="rv")
