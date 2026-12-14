import polars as pl
from veyra.research import ph
from veyra.research.intraday import ph_news as N
from veyra.research.intraday.alphas import r2_edgar as X
from veyra.sec import eightk as EK
root = ph.cache_root(X.OUT, "ph"); root.mkdir(parents=True, exist_ok=True)
of = X.offering_events(N.PH_WARMUP, ph.PH_END); ph.guard(of); of.write_parquet(root / "offer_events.parquet")
print("offer", of.height, of.filter(pl.col("security") == "convertible").group_by(pl.col("ts").dt.year()).len().sort("ts"))
u = EK.units((N.PH_WARMUP.year, ph.PH_END.year))
ny = pl.col("published").dt.convert_time_zone("America/New_York").dt.date()
u = u.filter(ny >= N.PH_WARMUP)
keep = [X.typed_prefilter(t, i) for t, i in zip(u["text"].to_list(), u["items"].to_list(), strict=True)]
u = u.filter(pl.Series(keep, dtype=pl.Boolean)).with_columns(pl.lit("insession").alias("src"))
ph.guard(u); u.write_parquet(root / "typed_units_insession.parquet")
print("insession typed units", u.height, u["published"].dt.year().value_counts().sort("published"))
