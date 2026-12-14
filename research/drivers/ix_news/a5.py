import polars as pl, sys
sys.path.insert(0, '.')
from common import *
from veyra.research.intraday.alphas import news as N
E = pl.read_parquet(N.CACHE / "earn_events.parquet").with_columns(pl.lit(1).alias("dec_bucket"))
sg = pl.col("g").sign()
rev = ((pl.col("g") - pl.col("g_on")).sign() * sg < 0)
for ex in (12, "close", "next_close"):
    df = joined("oearn_all", ex, E).with_columns((-pl.col("gross")).alias("fade"))
    print("==== fade gap, exit", ex)
    compact(df.filter(rev), pl.col("zg").abs().cut([1, 2, 4, 8, 16]).cast(pl.String), col="fade", label="rev10 zg")
    compact(df.filter(~rev), pl.col("zg").abs().cut([1, 2, 4, 8, 16]).cast(pl.String), col="fade", label="cont10 zg")
    d = df.filter(rev & pl.col("zg").abs().is_between(2, 4))
    compact(d, N.liq_group(pl.col("liq_rank")), col="fade", label="c2b liq")
    compact(d, "timing", col="fade")
    compact(d, pl.col("vs_open").cut([3, 6]).cast(pl.String), col="fade", label="vs")
    # size of the 10-minute reversal relative to the gap
    compact(d, ((pl.col("g") - pl.col("g_on")) / pl.col("g_on")).cut([-1, -0.5]).cast(pl.String), col="fade", label="rev frac of gap")
