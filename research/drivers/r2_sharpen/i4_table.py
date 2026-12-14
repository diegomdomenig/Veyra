"""I4 + M31 on the liq event table (gross; costs are the table's bar-model costs)."""
import pickle, numpy as np, polars as pl
from pathlib import Path
from veyra.research.intraday.alphas import r2_sharpen as R, liq, _auction_data as AD
pl.Config(tbl_rows=80, tbl_cols=30, tbl_width_chars=250)
CACHE = Path(r"C:\Users\diego\AppData\Local\Temp\claude\s\788439766341\scratchpad\ix_liq\cache")
cols = ["session", "bucket", "security_id", "side", "rec", "cal", "ab3", "sd_d", "liq_rank", "ret1_z", "ret5_z",
        "pre_z", "news_before_any", "earn_now", "g_close", "c_close", "g_h12", "c_h12", "capped"]
side_tab = pl.read_parquet(CACHE / "side.parquet").select("session", "security_id", "r_on")
evs = []
for y in range(2012, 2020):
    e = pl.read_parquet(CACHE / f"moves_{y}.parquet", columns=cols).with_row_index("yrow").with_columns(pl.lit(y).alias("year"))
    s = -pl.col("side").cast(pl.Float64)
    e = e.join(side_tab, on=["session", "security_id"], how="left").with_columns(
        ((s * pl.col("r_on") + s * pl.col("pre_z") * pl.col("sd_d") + pl.col("ab3").abs()) / pl.col("sd_d")).alias("tot_s"),
        (pl.col("ret1_z") * s).alias("ret1_zs"), (pl.col("ret5_z") * s).alias("ret5_zs"))
    e = e.filter((pl.col("rec") | pl.col("cal")) & (pl.col("tot_s") >= 2) & (pl.col("ret1_zs") > 0) & (pl.col("ret5_zs") > 0) & ~pl.col("earn_now"))
    evs.append(e)
ev = pl.concat(evs).with_row_index("eid")
print("C1 pre-news candidates", ev.height)
ad = AD.load(); dates = ad.dates.astype("datetime64[D]"); early = ad.early.astype(bool)
ids = ev["security_id"].unique().to_list()
def placed(items):
    day = items["published"].dt.convert_time_zone("America/New_York").dt.date().to_numpy().astype("datetime64[D]")
    mod = items.select(R.ny_minute()).to_series().to_numpy()
    s, k = R.place_bucket(day, mod, dates, early)
    items = items.with_columns(pl.Series("si", s), pl.Series("abucket", k)).filter(pl.col("si") >= 0)
    return items.with_columns(pl.Series("session", dates[items["si"].to_numpy()]).cast(pl.Date))
art = placed(R.article_flags(ids))
k8 = placed(R.eightk_items(ids))
print("articles", art.height, "8-Ks", k8.height)
key = ev.select("eid", "session", "security_id", "bucket")
j = key.join(art.select("session", "security_id", "abucket", "informative", "informative_wide", "material"), on=["session", "security_id"], how="inner")
bef = j.filter(pl.col("abucket") < pl.col("bucket")).group_by("eid").agg(pl.len().alias("n_bef"), pl.col("informative").sum().alias("inf_bef"), pl.col("informative_wide").sum().alias("infw_bef"))
aft = j.filter((pl.col("abucket") >= pl.col("bucket")) & pl.col("material")).group_by("eid").agg(pl.col("abucket").min().alias("stop_k"))
j8 = key.join(k8.select("session", "security_id", "abucket"), on=["session", "security_id"], how="inner")
b8 = j8.filter(pl.col("abucket") < pl.col("bucket")).group_by("eid").agg(pl.len().alias("k8_bef"))
ev = ev.join(bef, on="eid", how="left").join(aft, on="eid", how="left").join(b8, on="eid", how="left").with_columns(
    pl.col("n_bef", "inf_bef", "infw_bef", "k8_bef").fill_null(0), pl.col("stop_k").fill_null(-1))
print("check news_before_any == n_bef:", (ev["news_before_any"] == ev["n_bef"]).mean())
ev.write_parquet(R.ROOT / "i4_c1_candidates.parquet")
