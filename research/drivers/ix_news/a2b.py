import polars as pl, sys
sys.path.insert(0, '.')
from common import *
from veyra.research.intraday.alphas import news as N
E = pl.read_parquet(N.CACHE / "earn_events.parquet").with_columns(pl.lit(1).alias("dec_bucket"))
zb = pl.col("zg").abs().cut([2, 4, 8, 16]).cast(pl.String)
for ex in (6, 12, "close", "next_close"):
    df = joined("oearn_all", ex, E)
    print("==== exit", ex)
    for lab, f in [("zg8+", pl.col("zg").abs() > 8), ("zg2-4", pl.col("zg").abs().is_between(2, 4)), ("zg4-8", pl.col("zg").abs().is_between(4, 8))]:
        d = df.filter(f)
        print(lab, "yearly", yearly(d))
        compact(d, pl.col("vs_open").cut([3, 6, 12]).cast(pl.String), label="vs_open")
        compact(d, N.liq_group(pl.col("liq_rank")), label="liq")
        compact(d, "timing")
        compact(d, pl.col("spy_rv20").cut([0.1, 0.15]).cast(pl.String), label="rv")
    compact(df, zb, label="zg")
    compact(df.filter(pl.col("vs_open") > 10), zb, label="zg|vs>10")
