import polars as pl, sys
sys.path.insert(0, '.')
from common import jump_sets
from sets import opens_full
from veyra.research.intraday.alphas import news as N
pl.Config.set_tbl_rows(100); pl.Config.set_tbl_cols(20); pl.Config.set_tbl_width_chars(250)
NV = N.load("news")
print("all news events", NV.height)
print(NV.group_by("year").agg(pl.len().alias("events"), (pl.col("kind") == "open").sum().alias("open_events"),
      pl.col("n_art").sum().alias("articles"), (pl.col("tokens").sum() / 1e6).alias("Mtok"),
      (pl.col("tokens").sum() / pl.col("n_art").sum()).alias("tok_per_art"),
      pl.col("source").mean().alias("src_share"), pl.col("headline_only").mean().alias("hl_only")).sort("year"))
O = opens_full()
earn = pl.col("timing").is_not_null()
sub = {
    "earnings_open": O.filter(earn & pl.col("n_art").is_not_null()),
    "news_gap_z2_nonearn": O.filter(~earn & pl.col("n_art").is_not_null() & (pl.col("zg").abs() > 2)),
    "open_news_all": O.filter(pl.col("n_art").is_not_null()),
}
nw, nn = jump_sets()
jn = nw.join(NV.select("security_id", "session", pl.col("dec_bucket").cast(pl.Int64), "n_art", "tokens"), on=["security_id", "session", "dec_bucket"], how="left")
for k, v in sub.items():
    print(k, v.group_by("year").agg(pl.len(), pl.col("n_art").sum().alias("arts"), (pl.col("tokens").sum()/1e6).alias("Mtok")).sort("year").to_dict(as_series=False))
print("intraday news jumps", jn.group_by("year").agg(pl.len(), pl.col("n_art").sum().alias("arts"), (pl.col("tokens").sum()/1e6).alias("Mtok")).sort("year").to_dict(as_series=False))
# category mix of open events
print(NV.with_columns(pl.col("cats").map_elements(N.cat_of, return_dtype=pl.String).alias("cat")).group_by("cat").agg(pl.len()).sort("len", descending=True))
