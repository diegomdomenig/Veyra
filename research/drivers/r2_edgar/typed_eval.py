import json, polars as pl
from veyra import config
from veyra.research.intraday.alphas import r2_edgar as X
from veyra.sec import r2_overnight as R
cx = X.Ctx()
ty = X.jev_cached("typed").select(pl.col("id").alias("accn"), "security_id", "published", "event", "event_conf", "deal_size")
ciks = pl.concat([R.targets().select("accn", "cik"), pl.read_parquet(config.DATA_DIR / "research" / "news_jev" / "eightk_targets.parquet").select("accn", "cik")]).unique("accn")
ev = ty.join(ciks, on="accn", how="left").rename({"published": "ts"})
ev = cx.place(ev).filter(pl.col("member") & (pl.col("kind") != X.NONE) & (pl.col("ts").dt.year() <= 2019))
ev = ev.with_columns(pl.lit(-1, pl.Int8).alias("side"))
ev.write_parquet(X.OUT / "typed_events.parquet")
print(ev.group_by("event", "kind").agg(pl.len(), (pl.col("event_conf") >= 0.6).sum().alias("conf")).sort("event", "kind"))
conf = pl.col("event_conf") >= 0.6
i8 = pl.col("event").is_in(list(X.I8_CLASSES)) & conf
i15 = (pl.col("event") == "stock_acquisition") & (pl.col("deal_size") == "large") & conf
rows = []
def on(m): return cx.one_per_company(ev.filter(m & (pl.col("kind") == X.OVERNIGHT)))
for nm, m, ks, idea in (("I8 pooled", i8, (0,), "I8 typed 8-K events"), ("I15 large stock deal", i15, (0, 2), "I15 stock-deal acquirer")):
    e = on(m)
    for k in ks:
        r = X.eval_overnight(cx, cx.to_signal(e), f"{nm} short MOO->MOC+{k}", idea, {"variant": nm}, k=k)
        row = X.report_row(r); row["byyear"] = X.by_year(r); row["liq"] = X.by_liq(r); row["net3"] = X.recost(r, X.CM3).summary["net_bps"]
        if k == 0: row["pre"] = X.pre_move(cx, e)
        rows.append(row); print(r, row.get("pre"))
# per-class overnight (diagnostic, not logged)
for c in X.I8_CLASSES:
    e = on((pl.col("event") == c) & conf)
    if e.height >= 5:
        r = X.eval_overnight(cx, cx.to_signal(e), f"I8 {c}", "diag", log_run=False); print(c, r.summary["n_trades"], round(r.summary["gross_bps"], 1), round(r.summary["t_gross"], 2))
ins = ev.filter(pl.col("kind") == X.INSESSION)
ins = cx.one_per_company(ins).with_columns(pl.when(i8).then(pl.lit("i8")).when(i15).then(pl.lit("i15")).otherwise(None).alias("cls")).filter(pl.col("cls").is_not_null())
print("in-session", ins.group_by("cls").agg(pl.len()))
base = X.run_to_close(ins.select("security_id", "ts", "side", "dv_rank", "cls", "event"), "typed pooled", "typed", log_run=False)
for c, nm, idea in (("i8", "I8 pooled", "I8 typed 8-K events"), ("i15", "I15 large stock deal", "I15 stock-deal acquirer")):
    r = X.subset(base, pl.col("cls") == c, f"{nm} short +1min->close", idea, {"variant": nm})
    row = X.report_row(r); row["byyear"] = X.by_year(r); rows.append(row); print(r)
print("pre (pooled in-session typed)", base.pre)
json.dump(rows, open(X.OUT / "typed.json", "w"), default=str, indent=1)
