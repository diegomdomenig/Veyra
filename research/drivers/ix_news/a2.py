import polars as pl, sys
sys.path.insert(0, '.')
from common import *
from veyra.research.intraday.alphas import news as N
E = pl.read_parquet(N.CACHE / "earn_events.parquet").with_columns(pl.lit(1).alias("dec_bucket"))
sg = pl.col("g").sign()
E = E.with_columns(
    (pl.col("eps_surprise_raw").sign() * sg).alias("a_eps"),
    (pl.col("revenue_surprise_percent").sign() * sg).alias("a_rev"),
    (pl.col("hl_guide").cast(pl.Float64) * sg).alias("a_guide"),
    (pl.coalesce(pl.col("hl_eps"), pl.col("eps_surprise_raw").sign()).cast(pl.Float64) * sg).alias("a_eps2"),
)
E = E.with_columns(
    pl.when((pl.col("a_eps") > 0) & (pl.col("a_rev") > 0)).then(pl.lit("both_agree"))
    .when((pl.col("a_eps") < 0) & (pl.col("a_rev") < 0)).then(pl.lit("both_disagree"))
    .when(pl.col("a_eps").is_null() | pl.col("a_rev").is_null()).then(pl.lit("missing"))
    .otherwise(pl.lit("mixed")).alias("agree"),
)
for ex in (6, 12, "close", "next_close", "close+5"):
    df = joined("oearn_all", ex, E)
    print("==== earnings, follow gap, exit", ex, df.height, "yearly", yearly(df))
    compact(df, "agree")
    compact(df, pl.col("a_guide").cast(pl.String).fill_null("none"), label="guide_agree")
    compact(df, pl.col("zg").abs().cut([1, 2, 4, 8]).cast(pl.String), label="|zg|")
    compact(df, pl.col("vs_open").cut([2, 5, 10, 20]).cast(pl.String), label="vs_open")
    compact(df, "timing")
    compact(df, N.liq_group(pl.col("liq_rank")), label="liq")
    compact(df, pl.col("g").sign().cast(pl.String), label="gap_sign")
    compact(df, (pl.col("g") - pl.col("g_on")).sign().mul(pl.col("g").sign()).cast(pl.String), label="first10m_agree")
