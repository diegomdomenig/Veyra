import json, polars as pl
from veyra.research.intraday.alphas import r2_edgar as X
cx = X.Ctx()
ev = pl.read_parquet(X.OUT / "i6_events.parquet")  # scored events with has_ex99 and Jev fields
ev = ev.with_columns((~pl.col("has_ex99").fill_null(False)).alias("no_ex"))
sc = sum(pl.col(c).cast(pl.Int8) for c in ("after1730", "pre_break", "late_for_firm", "on_deadline", "bad_item", "no_ex"))
ev = ev.with_columns(sc.alias("burial"))
down = (pl.col("side") == -1) & (pl.col("direction_conf") >= 0.8)
rows = []
V = {"score>=3 (real EX-99)": pl.col("burial") >= 3, "score>=3 and Jev down conf>=0.8": (pl.col("burial") >= 3) & down,
     "Jev down conf>=0.8 (control)": down}
for nm, m in V.items():
    e = ev.filter(m).with_columns(pl.lit(-1, pl.Int8).alias("side"))
    e = e.sort("dv_rank").unique(["cik", "d"], keep="first")
    r = X.eval_overnight(cx, cx.to_signal(e), f"I7 {nm} short MOO->MOC", "I7 burial score", {"variant": nm})
    row = X.report_row(r); row["byyear"] = X.by_year(r); row["liq"] = X.by_liq(r); row["net3"] = X.recost(r, X.CM3).summary["net_bps"]; row["pre"] = X.pre_move(cx, e)
    rows.append(row); print(r, {k: round(v, 1) for k, v in row["pre"].items()})
# down-call table by score (diagnostic)
e = ev.filter(down).with_columns(pl.lit(-1, pl.Int8).alias("side")).sort("dv_rank").unique(["cik", "d"], keep="first")
r = X.eval_overnight(cx, cx.to_signal(e), "diag", "diag", log_run=False)
key = e.select(pl.col("session").cast(pl.Date), "col", "burial")
t = r.trades.with_columns(pl.col("session").cast(pl.Date)).join(key, on=["session", "col"], how="left")
print(t.group_by("burial").agg(pl.len(), (pl.col("gross").mean() * 1e4).round(1)).sort("burial"))
json.dump(rows, open(X.OUT / "i7b.json", "w"), default=str, indent=1)
