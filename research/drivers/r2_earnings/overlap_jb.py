import polars as pl, numpy as np
from veyra.news import jev
from veyra.research.intraday.alphas import r2_earnings as R, auction as A
v = A.View()
j = jev.cached(False).select("id", "security_id", "published", "direction", "direction_conf", "category")
j = j.with_columns(pl.col("published").dt.convert_time_zone(R.NY).dt.replace_time_zone(None).alias("ny"))
j = j.filter(pl.col("ny").dt.year().is_between(2011, 2019), pl.col("direction_conf") >= 0.8, pl.col("category") != "earnings", pl.col("direction").is_in(["up", "down"]))
od = R.open_session(j["ny"], v.dates, v.ad.early)
j = j.with_columns(pl.Series("d", od)).filter(pl.col("d") >= 0)
dn = R._grid(v, j.filter(pl.col("direction") == "down"))
up = R._grid(v, j.filter(pl.col("direction") == "up"))
pmz = A.premarket_gap(v)
with np.errstate(invalid="ignore"):
    jb = (dn & (pmz <= -2)) | (up & (pmz >= 2))
Z = np.load(R.ROOT / "echo_panels.npz"); P = {k: Z[k] for k in Z.files}
P["dsf"] = A.day_so_far(v, "close")
with np.errstate(invalid="ignore"):
    P["z_cc"] = (v.ret - v.spy_cc[:, None]) / v.sig_cc
s = R.echo_signals(v, P)
with np.errstate(invalid="ignore"):
    e3g = (s["e3_down"][1] != 0) & (pmz <= -1)
    e3 = s["e3_down"][1] != 0
inwin = ((v.dates >= np.datetime64("2012-01-01")) & (v.dates <= np.datetime64("2019-12-31")))[:, None]
print("E3-gap cells", (e3g & inwin).sum(), "in J-B-like", (e3g & jb & inwin).sum(), "share", (e3g & jb & inwin).sum() / (e3g & inwin).sum())
print("E3 cells", (e3 & inwin).sum(), "share in J-B-like", (e3 & jb & inwin).sum() / (e3 & inwin).sum())
# E3-gap outside J-B-like
sig = np.where(e3g & ~jb, -1, 0).astype(np.int8)
r = A.evaluate(v, sig, "id", "e3_down_gap outside JB", log=False); print(r)
sig = np.where(e3g & jb, -1, 0).astype(np.int8)
r = A.evaluate(v, sig, "id", "e3_down_gap inside JB", log=False); print(r)
# I20 overlap with J-B-like
ev = pl.read_parquet(R.ROOT / "pt_events.parquet")
tails = R.pt_sets(ev)["i20_decile"][0]
sg = R.to_signal(v, tails)
print("I20 decile cells", (sg != 0).sum(), "in J-B-like", ((sg != 0) & jb).sum())
print("I20 decile cells overlapping E3", ((sg != 0) & e3).sum())
