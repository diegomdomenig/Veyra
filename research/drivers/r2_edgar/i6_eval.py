import json, sys, numpy as np, polars as pl
from veyra.news import jev
from veyra.research.intraday.alphas import r2_edgar as X
from veyra.research.intraday.alphas import auction as AU
cx = X.Ctx()
ev = pl.read_parquet(X.OUT / "i6_events_base.parquet")
s = jev.cached(source="8k_overnight").select(pl.col("id").alias("accn"), "security_id", "direction_conf", "direction_p_up", "direction_p_down", "materiality", "category", "novelty", "sentiment")
meta = pl.read_parquet(X.OUT / "i6_units_meta.parquet").rename({"id": "accn"})
ev = ev.join(s, on=["accn", "security_id"], how="inner").join(meta, on=["accn", "security_id"], how="left")
ev = ev.with_columns(X.side_of(ev).alias("side"), (pl.col("bz_before") + pl.col("bz_after") == 0).alias("orphan"))
d, j = ev["d"].to_numpy(), ev["col"].to_numpy()
ev = ev.with_columns(pl.Series("gap_z", AU.premarket_gap(cx.v)[d, j]))
ev = ev.sort("dv_rank").unique(["accn", "cik"], keep="first")
ev.write_parquet(X.OUT / "i6_events.parquet")
print("scored events", ev.height, "years", ev["session"].dt.year().unique().sort().to_list())
base = (pl.col("direction_conf") >= 0.8) & (pl.col("side") != 0)
agree = (pl.col("gap_z") * pl.col("side")) >= 1
V = {"conf>=0.8": base, "conf>=0.6 (extra)": (pl.col("direction_conf") >= 0.6) & (pl.col("side") != 0),"orphan": base & pl.col("orphan"), "mat>=2": base & (pl.col("materiality") >= 2),
     "fresh": base & pl.col("fresh"), "gap agrees |z|>=1": base & agree,
     "orphan mat>=2": base & pl.col("orphan") & (pl.col("materiality") >= 2)}
rows = []
tag = sys.argv[1] if len(sys.argv) > 1 else ""
for nm, m in V.items():
    e = ev.filter(m)
    r = X.eval_overnight(cx, cx.to_signal(e), f"I6 {nm} MOO->MOC", "I6 overnight 8-Ks", {"variant": nm})
    row = X.report_row(r); row["byyear"] = X.by_year(r); row["liq"] = X.by_liq(r); row["net3"] = X.recost(r, X.CM3).summary["net_bps"]
    row["pre"] = X.pre_move(cx, e)
    row["long"] = float(r.trades.filter(pl.col("side") > 0)["gross"].mean() * 1e4); row["short"] = float(r.trades.filter(pl.col("side") < 0)["gross"].mean() * 1e4)
    if nm in ("conf>=0.8", "orphan", "mat>=2"):
        row["ext"] = X.ext_move(cx, e); print("ext", {k: round(v, 2) for k, v in row["ext"].items()})
    rows.append(row); print(r, {k: round(v, 1) for k, v in row["pre"].items()}, "long", round(row["long"], 1), "short", round(row["short"], 1))
json.dump(rows, open(X.OUT / f"i6{tag}.json", "w"), default=str, indent=1)
