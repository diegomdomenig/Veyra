"""Study 2: opening moves with / without overnight news; earnings reaction sessions."""
import polars as pl
from veyra.research.intraday.alphas import news as N

O = N.load("opens")
earn = pl.read_parquet(N.CACHE / "earnings.parquet").filter(pl.col("timing") != "dmh")
O = O.join(earn.select("security_id", "session", "timing"), on=["security_id", "session"], how="left")
print(O.select(pl.col("zg").abs().quantile(q).alias(f"q{q}") for q in (.5, .9, .95, .99)))
print(O.group_by(pl.col("timing")).agg(pl.len(), pl.col("zg").abs().median()))
sets = {}
for thr in (2.0, 4.0):
    big = pl.col("zg").abs() > thr
    sets[f"onews_z{thr:g}"] = O.filter(big & (pl.col("over_news") > 0) & pl.col("timing").is_null()).with_columns(
        pl.lit(1).alias("dec_bucket"), pl.col("g").sign().cast(pl.Int8).alias("side"))
    sets[f"ononews_z{thr:g}"] = O.filter(big & (pl.col("over_news") == 0) & pl.col("timing").is_null()).with_columns(
        pl.lit(1).alias("dec_bucket"), (-pl.col("g").sign()).cast(pl.Int8).alias("side"))
sets["oearn_all"] = O.filter(pl.col("timing").is_not_null()).with_columns(
    pl.lit(1).alias("dec_bucket"), pl.col("g").sign().cast(pl.Int8).alias("side"))
for k, v in sets.items():
    print(k, v.height, v.height / 2012)
res = N.backtest(sets, exits=(6, 12, 18, "close", "next_close", "close+5"), idea="J8/J3 opening moves news/no-news/earnings",
                 params={"open": "prev close->09:40 abnormal, robust 60d scale", "entry": "09:40-09:45 vwap"})
rows = [N.summary_row(r) for r in res.values()]
pl.Config.set_tbl_rows(100); pl.Config.set_tbl_cols(20); pl.Config.set_tbl_width_chars(250)
print(pl.DataFrame(rows))
for k, r in res.items():
    print(k, [round(x, 1) for x in r.by_year["gross_bps"].to_list()])
