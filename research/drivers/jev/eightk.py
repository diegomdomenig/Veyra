"""How far do 8-K filings (EDGAR acceptance time) lead Benzinga articles? In-sample 2012-2019."""
import numpy as np
import polars as pl
from veyra import config
from veyra.news import jev
from veyra.sec import ciks as K

OUT = config.DATA_DIR / "research" / "intraday" / "jev_news"
pl.Config(tbl_rows=60, tbl_cols=14, tbl_width_chars=220, fmt_str_lengths=50)
a = jev.cached(False).filter(pl.col("published").dt.year().is_between(2012, 2019))
f = lambda c: pl.col(c).fill_null(0.0)  # noqa: E731
a = a.with_columns((f("direction_p_up") - f("direction_p_down")).alias("s_dir"),
                   pl.max_horizontal(f("direction_p_up"), f("direction_p_down")).alias("p_max"),
                   pl.col("published").dt.convert_time_zone("UTC").alias("pub"))
ids = a["security_id"].unique().to_list()
rows = [(sid, cik, lo, hi) for sid, lst in zip(ids, K.for_ids(ids)) for cik, lo, hi in lst]
m = pl.DataFrame(rows, schema=["security_id", "cik", "lo", "hi"], orient="row")
fl = pl.read_parquet(config.DATA_DIR / "clean/sec/filings.parquet").filter(
    pl.col("form").is_in(["8-K", "8-K/A"]) & pl.col("accepted").dt.year().is_between(2011, 2020))
k8 = (fl.join(m, on="cik").filter((pl.col("lo").is_null() | (pl.col("filed") >= pl.col("lo"))) & (pl.col("hi").is_null() | (pl.col("filed") <= pl.col("hi"))))
      .select("security_id", "accn", "form", "items", "accepted").unique(["security_id", "accn"]).sort("accepted"))
print("8-Ks on our securities 2011-2020:", k8.height, "| articles:", a.height)
k8.write_parquet(OUT / "eightk_map.parquet")
a = a.sort("pub")
prev = a.join_asof(k8.rename({"accepted": "acc_prev", "items": "items_prev", "accn": "accn_prev", "form": "form_prev"}),
                   left_on="pub", right_on="acc_prev", by="security_id", strategy="backward")
both = prev.join_asof(k8.rename({"accepted": "acc_next", "items": "items_next"}).select("security_id", "acc_next", "items_next"),
                      left_on="pub", right_on="acc_next", by="security_id", strategy="forward")
both = both.with_columns(((pl.col("pub") - pl.col("acc_prev")).dt.total_seconds() / 60).alias("lead_min"),
                         ((pl.col("acc_next") - pl.col("pub")).dt.total_seconds() / 60).alias("lag_min"))
both.select("id", "security_id", "pub", "category", "s_dir", "p_max", "direction_conf", "acc_prev", "items_prev", "lead_min", "acc_next", "items_next", "lag_min").write_parquet(OUT / "eightk_vs_bz.parquet")

def share(df, lab):
    n = df.height
    w = lambda c, lo, hi: df.filter(pl.col(c).is_between(lo, hi)).height / n * 100  # noqa: E731
    return {"set": lab, "n": n,
            "8K <=15m before %": w("lead_min", 0, 15), "8K 15-60m before %": w("lead_min", 15.0001, 60), "8K 1-6h before %": w("lead_min", 60.0001, 360),
            "8K 6-24h before %": w("lead_min", 360.0001, 1440), "8K within 60m after %": w("lag_min", 0, 60), "8K 1-24h after %": w("lag_min", 60.0001, 1440),
            "median lead if <=24h (min)": df.filter(pl.col("lead_min") <= 1440)["lead_min"].median()}

hi = both.filter(pl.col("direction_conf") >= 0.8)
tab = [share(both, "all articles"), share(hi, "conf>=.8")]
for c in ["earnings", "guidance", "analyst", "deal", "management", "capital", "legal", "product", "clinical", "price_commentary", "other"]:
    tab.append(share(hi.filter(pl.col("category") == c), f"conf>=.8 {c}"))
print(pl.DataFrame(tab).with_columns(pl.col(pl.Float64).round(1)))

# lead distribution for articles with an 8-K within the prior 24h
d = hi.filter(pl.col("lead_min") <= 1440)
qs = [0.1, 0.25, 0.5, 0.75, 0.9]
print("conf>=.8 with an 8-K in the prior 24h: lead quantiles (min)", [round(d["lead_min"].quantile(q), 1) for q in qs])
# by 8-K item of the preceding filing (within 6h)
d6 = hi.filter(pl.col("lead_min") <= 360).with_columns(pl.col("items_prev").str.split(",").alias("it")).explode("it").filter(pl.col("it") != "9.01")
print(d6.group_by("it").agg(pl.len().alias("n"), pl.col("lead_min").median().alias("median lead min"),
      (pl.col("lead_min") <= 5).mean().alias("share <=5m")).sort("n", descending=True).head(15))
# intraday (regular hours) articles only
ny = pl.col("pub").dt.convert_time_zone("America/New_York")
hm = ny.dt.hour().cast(pl.Int32) * 60 + ny.dt.minute().cast(pl.Int32)
rth = hi.filter(hm.is_between(575, 945))
print(pl.DataFrame([share(rth, "conf>=.8, 09:35-15:45 articles")]).with_columns(pl.col(pl.Float64).round(1)))
