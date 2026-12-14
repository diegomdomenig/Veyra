import pickle, numpy as np, polars as pl
from veyra.research.intraday.alphas import r2_sharpen as R, auction as AU
pl.Config(tbl_rows=60, tbl_cols=30, tbl_width_chars=250)
v = AU.View(); arrs = R.load_arrays(); sess = R.in_sessions(v)
refs = pickle.load(open("refs.pkl", "rb"))
# I3 overlaps
t = pl.read_parquet(R.ROOT / "i3_jc_close.parquet")
for cell in ("all", "confirmed"):
    s = t if cell == "all" else t.filter(pl.col("cell") == "confirmed")
    print("I3", cell, {n: R.overlap(s.with_columns(pl.col("side").cast(pl.Int8)), o) for n, o in refs.items()})
# I17 on the news-family earnings open book
eb = pl.read_parquet(R.NEWS_TRADES / "c6_earn_open_book__close.parquet").with_columns(pl.col("session").cast(pl.Date))
pos = {s: i for i, s in enumerate(v.ad.ids)}
eb = eb.with_columns(pl.Series("col", [pos.get(s, -1) for s in eb["security_id"]])).filter(pl.col("col") >= 0)
f = R.trade_features(v, arrs, eb)
earn = (np.asarray(v.ad.earn) > 0) & v.member
ne = earn.sum(1)[(v.dates >= np.datetime64("2012-01-01")) & (v.dates <= np.datetime64("2019-12-31"))]
q1, q2 = np.quantile(ne, [1/3, 2/3])
terc = pl.when(pl.col("n_earn") <= q1).then(pl.lit("1 quiet")).when(pl.col("n_earn") <= q2).then(pl.lit("2 mid")).otherwise(pl.lit("3 busy"))
print("earnings open book by earnings-count tercile"); print(R.group_t(f.with_columns(terc.alias("terc")), "terc"))
print("busy vs quiet", R.spread_test(f.filter((pl.col("n_earn") <= q1) | (pl.col("n_earn") > q2)), pl.col("n_earn") > q2))
print("peers>=2", R.spread_test(f, pl.col("n_earn_ind") >= 2), "macro", R.spread_test(f, pl.col("macro")), "friday", R.spread_test(f, pl.col("friday")))
