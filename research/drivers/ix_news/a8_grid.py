import polars as pl, sys
sys.path.insert(0, '.')
from common import *
from veyra.research.intraday.alphas import news as N
E = pl.read_parquet(N.CACHE / "earn_events.parquet").with_columns(pl.lit(1).alias("dec_bucket"))
df = joined("oearn_all", "close", E)
sg = pl.col("g").sign(); za = pl.col("zg").abs()
rev = ((pl.col("g") - pl.col("g_on")).sign() * sg < 0)
for big in (6, 8, 10):
    for vs in (4, 6, 8):
        for small in (3, 4, 5):
            d = df.with_columns(pl.when((za > big) & (pl.col("vs_open") > vs)).then(pl.col("gross"))
                                .when((za < small) & rev).then(-pl.col("gross")).otherwise(None).alias("pnl")).filter(pl.col("pnl").is_not_null())
            m, t, n = N.day_t(d, "pnl")
            y = yearly(d, "pnl")
            print(f"big>{big} vs>{vs} small<{small}: n {n} {m:.1f}bp t {t:.1f} yrs+ {sum(v>0 for v in y)} min_yr {min(y)}")
