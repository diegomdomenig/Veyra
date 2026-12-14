"""Find the closing-imbalance publication minute per exchange from the minute-volume spike."""
import polars as pl

from veyra.research.intraday.alphas import _auction_data as AD
from veyra.research.intraday.alphas import r2_auction_orders as R

pl.Config.set_tbl_rows(200)
pl.Config.set_tbl_cols(20)
ad = AD.load()
md = R.load()
st = R.spike_table(md, ad)
st.write_parquet(R.ROOT / "spike_table.parquet")
m = st.with_columns(pl.col("session").dt.strftime("%Y-%m").alias("ym"))
agg = (m.group_by("exchange", "ym").agg(
    pl.col("spike_min").mode().first().alias("mode"),
    (pl.col("spike_min") == pl.col("spike_min").mode().first()).mean().alias("share"),
    pl.col("jump").median().alias("jump_med"),
    pl.col("maxret_min").mode().first().alias("ret_mode"),
    pl.col("n").median()).sort("exchange", "ym"))
agg = agg.with_columns((pl.col("mode") // 60 * 100 + pl.col("mode") % 60).alias("hhmm"),
                       (pl.col("ret_mode") // 60 * 100 + pl.col("ret_mode") % 60).alias("ret_hhmm"))
for ex in (10, 12):
    print(agg.filter(pl.col("exchange") == ex).select("ym", "hhmm", "share", "jump_med", "ret_hhmm", "n"))
# daily around 2019
d = st.filter(pl.col("session").is_between(pl.date(2019, 1, 1), pl.date(2019, 12, 31))).with_columns(
    (pl.col("spike_min") // 60 * 100 + pl.col("spike_min") % 60).alias("hhmm"))
for ex in (10, 12):
    x = d.filter(pl.col("exchange") == ex).sort("session")
    chg = x.with_columns((pl.col("hhmm") != pl.col("hhmm").shift(1)).alias("chg"))
    print(ex, chg.filter(pl.col("chg")).select("session", "hhmm", "jump").head(60))
