import polars as pl, sys
sys.path.insert(0, '.')
from common import *
from veyra.research.intraday.alphas import news as N
O = N.load("opens").with_columns(pl.lit(1).alias("dec_bucket"))
nev = N.load("news").filter(pl.col("kind") == "open").select("security_id", "session", "cats", "n_art", "gap_days", "min_tickers", "headline_only", "source", "tokens")
O = O.join(nev, on=["security_id", "session"], how="left")
zb = pl.col("zg").abs().cut([4, 8, 16]).cast(pl.String)
for nm in ("onews_z2", "ononews_z2"):
    for ex in (6, 12, "close", "next_close"):
        df = joined(nm, ex, O)
        print("====", nm, ex, df.height, yearly(df))
        compact(df, zb, label="zg")
        compact(df, pl.col("vs_open").cut([3, 6, 12]).cast(pl.String), label="vs_open")
        if nm == "onews_z2":
            compact(df, catcol("over_cats"), label="cat")
            compact(df, pl.col("source").cast(pl.String), label="source")
            compact(df, pl.col("gap_days").cut([1, 7, 30]).cast(pl.String), label="novelty")
            compact(df, pl.col("headline_only").cast(pl.String), label="headline_only")
            compact(df, pl.col("min_tickers").cut([1, 3]).cast(pl.String), label="ntick")
            compact(df.filter(pl.col("zg").abs() > 8), pl.col("vs_open").cut([3, 6, 12]).cast(pl.String), label="zg8+ vs")
            compact(df.filter(pl.col("zg").abs() > 8), catcol("over_cats"), label="zg8+ cat")
        compact(df, N.liq_group(pl.col("liq_rank")), label="liq")
