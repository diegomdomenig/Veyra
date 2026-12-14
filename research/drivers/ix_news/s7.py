import polars as pl, sys
sys.path.insert(0, '.')
from sets import *
from veyra.research.intraday.alphas import news as N
pl.Config.set_tbl_rows(100); pl.Config.set_tbl_cols(20); pl.Config.set_tbl_width_chars(250)
O = opens_full()
earn = pl.col("timing").is_not_null()
za = pl.col("zg").abs()
sg = pl.col("g").sign()
rev = ((pl.col("g") - pl.col("g_on")).sign() * sg < 0)
c2c = O.filter(earn & (za < 4) & rev).with_columns((-sg).cast(pl.Int8).alias("side"), pl.lit(1).alias("dec_bucket"))
c1 = cand_sets(O, 1)["c1_earn_big_vol"]
both = pl.concat([c1.select("session", "security_id", "dec_bucket", "side"), c2c.select("session", "security_id", "dec_bucket", "side")])
S = {"c2c_earn_small_fade_rev10": c2c, "c6_earn_open_book": both}
for k, v in S.items(): print(k, v.height, v.height / 2012)
res = N.backtest(S, exits=(12, "close", "next_close"), idea="J3 earnings open book (C1 + C2c)")
print(pl.DataFrame([N.summary_row(r) for r in res.values()]).drop("trials"))
for k, r in res.items():
    print(k, [round(x, 1) for x in r.by_year["gross_bps"].to_list()])
