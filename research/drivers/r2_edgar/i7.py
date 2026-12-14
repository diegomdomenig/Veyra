import json, numpy as np, polars as pl
from veyra.research.intraday.alphas import r2_edgar as X
cx = X.Ctx()
ev = pl.read_parquet(X.OUT / "i6_events_base.parquet")
ev = ev.with_columns((~pl.col("items").fill_null("").str.contains("9.01", literal=True)).alias("no_ex"))
sc = sum(pl.col(c).cast(pl.Int8) for c in ("after1730", "pre_break", "late_for_firm", "on_deadline", "bad_item", "no_ex"))
ev = cx.one_per_company(ev.with_columns(sc.alias("burial"), pl.lit(-1, pl.Int8).alias("side")).sort("burial", descending=True), key="cik")
print(ev["burial"].value_counts().sort("burial"))
rows = []
# score table: all events short, one run, then per-score subsets (diagnostic, one logged run)
allr = X.eval_overnight(cx, cx.to_signal(ev), "I7 all overnight 8-Ks short (score table base)", "I7 burial score", {"variant": "all"})
tl = allr.trades.with_columns(pl.col("session").cast(pl.Date))
key = ev.select(pl.col("session").cast(pl.Date), "col", "burial").unique(["session", "col"])
tl = tl.join(key, on=["session", "col"], how="left")
tab = tl.group_by("burial").agg(pl.len(), (pl.col("gross").mean() * 1e4).alias("gross_bp"), (pl.col("gross").std() * 1e4 / pl.len().sqrt()).alias("se")).sort("burial")
print(tab)
for th in (3, 4):
    e = ev.filter(pl.col("burial") >= th)
    r = X.eval_overnight(cx, cx.to_signal(e), f"I7 burial>={th} short MOO->MOC", "I7 burial score", {"variant": f">={th}", "no_ex": "no item 9.01 proxy"})
    row = X.report_row(r); row["byyear"] = X.by_year(r); row["liq"] = X.by_liq(r); row["net3"] = X.recost(r, X.CM3).summary["net_bps"]
    row["pre"] = X.pre_move(cx, e); rows.append(row); print(r, row["pre"])
json.dump({"rows": rows, "table": tab.to_dicts(), "all": X.report_row(allr)}, open(X.OUT / "i7.json", "w"), default=str, indent=1)
