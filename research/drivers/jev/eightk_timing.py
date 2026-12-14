"""Intraday 8-Ks: price move relative to EDGAR acceptance, signed by the Jev direction of the
first conf>=.8 Benzinga article on that company within 0-120 min after acceptance (a proxy for
scoring the filing itself). In-sample 2012-2019."""
import polars as pl
from veyra import config
from veyra.research import panel as P
from veyra.research.intraday import minute_events as ME
OUT = config.DATA_DIR / "research" / "intraday" / "jev_news"
k8 = pl.read_parquet(OUT / "eightk_map.parquet").filter(pl.col("accepted").dt.year().is_between(2012, 2019))
ny = pl.col("accepted").dt.convert_time_zone("America/New_York")
hm = ny.dt.hour().cast(pl.Int32) * 60 + ny.dt.minute().cast(pl.Int32)
k8 = k8.filter(hm.is_between(575, 900) & ny.dt.weekday().le(5))
print("8-Ks accepted 09:35-15:00 on universe names:", k8.height, "(", round(k8.height / 2012, 1), "a day )")
a = pl.read_parquet(OUT / "eightk_vs_bz.parquet").filter(pl.col("direction_conf") >= 0.8)
m = (k8.join(a.select("security_id", "pub", "s_dir", "category"), on="security_id")
     .filter(((pl.col("pub") - pl.col("accepted")).dt.total_minutes()).is_between(0, 120))
     .sort("pub").unique(["security_id", "accn"], keep="first")
     .with_columns(pl.col("s_dir").sign().cast(pl.Int8).alias("side"), pl.col("accepted").alias("ts"),
                   ((pl.col("pub") - pl.col("accepted")).dt.total_seconds() / 60).alias("bz_lag")))
m = m.filter(pl.col("side") != 0)
print("matched to a Jev conf>=.8 article within 2h:", m.height, "| Benzinga lag after 8-K, median min:", round(m["bz_lag"].median(), 1))
wins = {"-60 to -5 min": (-61, 56), "-5 to 0": (-6, 5), "0 to +2": (-1, 3), "+2 to +10": (2, 8), "+10 to +30": (10, 20), "+30 to +90": (30, 60), "+1 to +60 (trade)": (1, 59)}
res = ME.run_many(m, [ME.MSpec(delay=d, width=1, hold=h) for d, h in wins.values()], p=P.cached(), names=list(wins))
rows = []
for r in res:
    t = r.trades; g = t["gross"]
    rows.append({"window vs 8-K acceptance": r.name, "n": t.height, "bp": round(g.mean() * 1e4, 1), "t": round(g.mean() / (g.std() / t.height ** 0.5), 1),
                 "cost bp (if traded)": round(t["cost"].mean() * 1e4, 1)})
with pl.Config(tbl_rows=20, tbl_width_chars=160):
    print(pl.DataFrame(rows))
    print(m.group_by("category").len().sort("len", descending=True).head(8))
