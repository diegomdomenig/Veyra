"""Study 1: intraday news jumps (follow) vs no-news jumps (fade)."""
import polars as pl
from veyra.research.intraday.alphas import news as N

J = N.load("jumps")
pre_art = (pl.col("first_art_bucket") >= 0) & (pl.col("first_art_bucket") <= pl.col("jump_bucket"))
news_win = pl.col("n_win") > 0
sets = {}
for thr in (4.07, 6.0):
    big = pl.col("z").abs() > thr
    nw = (J.filter(big & news_win)
          .with_columns(pl.max_horizontal(pl.col("jump_bucket").cast(pl.Int64),
                                          pl.col("first_art_bucket") + 1).alias("dec_bucket"))
          .filter(pl.col("dec_bucket") <= 70)
          .sort("session", "security_id", "jump_bucket")
          .unique(["session", "security_id"], keep="first", maintain_order=True)
          .with_columns(pl.col("x").sign().cast(pl.Int8).alias("side")))
    sets[f"jnews_z{thr:g}"] = nw
    nn = (J.filter(big & (pl.col("prior_news") == 0) & ~pre_art & (pl.col("nth") == 0))
          .with_columns(pl.col("jump_bucket").cast(pl.Int64).alias("dec_bucket"),
                        (-pl.col("x").sign()).cast(pl.Int8).alias("side")))
    sets[f"jnonews_z{thr:g}"] = nn
for k, v in sets.items():
    print(k, v.height, v.height / 2012)
res = N.backtest(sets, exits=(6, "close", "next_close", "close+5"), idea="J2 jumps news/no-news",
                 params={"lm": "bipower5,shape60,beta20", "window": "kj-2..kj+1", "latency": 1})
rows = [N.summary_row(r) for r in res.values()]
pl.Config.set_tbl_rows(100); pl.Config.set_tbl_cols(20); pl.Config.set_tbl_width_chars(250)
print(pl.DataFrame(rows))
for k, r in res.items():
    print(k, r.by_year.select("year", "gross_bps").to_dict(as_series=False)["gross_bps"])
