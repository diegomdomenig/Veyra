import pickle, numpy as np, polars as pl
from veyra.research.intraday.alphas import r2_sharpen as R, auction as AU
pl.Config(tbl_rows=60, tbl_cols=30, tbl_width_chars=250)
v = AU.View(); arrs = R.load_arrays(); sess = R.in_sessions(v)
gz = R.premarket_z(v, arrs, "on"); earn = np.asarray(v.ad.earn) > 0
with np.errstate(invalid="ignore"):
    s = np.where(v.member & (gz > 1.5) & ~earn, -1, 0).astype(np.int8)
tl = R.auction_trades(v, s, "close")
r = R.summarise("M6 control C: every pre-market pop >1.5 sigma (no earnings), short MOO-MOC", tl, sess, idea="M6 retail-attention MOO fade", params={"z": 1.5, "q": 1.0})
print(pl.DataFrame([R.row(r)]))
logs = pickle.load(open("m6_logs.pkl", "rb"))
a = logs["M6 attention top decile, gap>1.5 sigma, short MOO-MOC"]; b = logs["M6 control B: gap>1.5 sigma, top decile of tug-of-war alone"]
print("M6 vs control B", R.overlap(a, b))
print("M6 not in B:", R.spread_test(a.join(b.select("session", "security_id").with_columns(pl.lit(True).alias("inB")), on=["session", "security_id"], how="left").with_columns(pl.col("inB").fill_null(False)), pl.col("inB")))
