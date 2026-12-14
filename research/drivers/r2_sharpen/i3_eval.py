import numpy as np, polars as pl, pickle
from veyra.research.intraday.alphas import r2_sharpen as R, auction as AU
pl.Config(tbl_rows=80, tbl_cols=30, tbl_width_chars=250)
v = AU.View(); sess = R.in_sessions(v)
t = pl.read_parquet(R.ROOT / "i3_jc_close.parquet").with_columns(R.i3_cell().alias("cell"))
dvr = v.dv_rank
pos = {s: i for i, s in enumerate(v.ad.ids)}
di = np.searchsorted(v.dates, t["session"].to_numpy().astype("datetime64[D]"))
j = np.array([pos.get(s, -1) for s in t["security_id"]])
t = t.with_columns(pl.Series("dv_rank", np.where(j >= 0, dvr[di, np.maximum(j, 0)], np.nan)))
print("m_z quantiles", t["m_z"].drop_nans().quantile(0.1), t["m_z"].drop_nans().median(), t["m_z"].drop_nans().quantile(0.9))
print("mean m_ret bp", round(t["m_ret"].drop_nans().mean() * 1e4, 1))
rows = []
spec = R.E.Spec(exit="close", entry="vwap", hedge="SPY", cost=R.C.CostModel(spread_model="quote"))
r = R.summarise("I3 J-C to the close (all)", t, sess, spec, idea="I3 fresh vs confirmed (J-C, +1 min 3-min VWAP to MOC)", params={"cell": "all"})
rows.append(R.row(r))
for cell in ("fresh", "confirmed", "contradicted", "other"):
    s = t.filter(pl.col("cell") == cell)
    r = R.summarise(f"I3 {cell}, to the close", s, sess, spec, idea="I3 fresh vs confirmed (J-C, +1 min 3-min VWAP to MOC)", params={"cell": cell})
    rows.append(R.row(r))
    h = s.with_columns(pl.col("g_h60").alias("gross"), pl.col("c_h60").alias("cost"), pl.col("n_h60").alias("net"))
    r = R.summarise(f"I3 {cell}, 60 min (bar costs)", h, sess, spec, idea="I3 fresh vs confirmed (J-C, 60-min hold)", params={"cell": cell, "exit": "h60"})
    rows.append(R.row(r))
print(pl.DataFrame(rows))
print(t.group_by("cell").agg(pl.len(), (pl.col("m_ret").mean()*1e4).round(1).alias("m_bp"), (pl.col("gross").mean()*1e4).round(1), (pl.col("g_h60").mean()*1e4).round(1)).sort("cell"))
print(R.group_t(t.with_columns(R.liq_label().alias("liq")), "liq"))
print(R.group_t(t, "side"))
t.write_parquet(R.ROOT / "i3_jc_close.parquet")
