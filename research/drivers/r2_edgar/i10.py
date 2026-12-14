import json, polars as pl
from veyra.research.intraday.alphas import r2_edgar as X
cx = X.Ctx()
u = pl.read_parquet(X.OUT / "nt_units.parquet")
s = X.jev_cached("nt").select("id", "security_id", "reason", "reason_conf", "direction_p_down", "direction_p_up")
ev = u.join(s, on=["id", "security_id"], how="left").rename({"published": "ts"}).with_columns(pl.lit(-1, pl.Int8).alias("side"))
ev = cx.one_per_company(cx.place(ev).filter(pl.col("member")))
ev.write_parquet(X.OUT / "i10_events.parquet")
print(ev.filter(pl.col("ts").dt.year().is_between(2012, 2019)).group_by("kind", "reason").agg(pl.len()).sort("kind", "reason"))
rows = []
variants = {"all": pl.lit(True), "accounting": pl.col("reason") == "accounting", "not_admin": pl.col("reason") != "administrative", "admin": pl.col("reason") == "administrative"}
on = ev.filter(pl.col("kind") == X.OVERNIGHT)
for nm, m in ({} if True else variants).items():
    e = on.filter(m)
    for k in (0, 5):
        r = X.eval_overnight(cx, cx.to_signal(e), f"I10 {nm} MOO->MOC+{k}", "I10 late filing overnight", {"variant": nm}, k=k)
        row = X.report_row(r); row["byyear"] = X.by_year(r); row["liq"] = X.by_liq(r); row["net3"] = X.recost(r, X.CM3).summary["net_bps"]
        if k == 0: row["pre"] = X.pre_move(cx, e.filter(pl.col("ts").dt.year().is_between(2012, 2019)))
        rows.append(row); print(r, row.get("pre"))
ins = ev.filter(pl.col("kind") == X.INSESSION).select("security_id", "ts", "side", "reason", "dv_rank")
for nm, m in (("all", pl.lit(True)),):
    r = X.run_to_close(ins.filter(m), f"I10 {nm} +1min->close", "I10 late filing in session", {"variant": nm})
    row = X.report_row(r); row["byyear"] = X.by_year(r); rows.append(row); print(r)
print(X.pre_minutes(ins))
json.dump(rows, open(X.OUT / "i10_in.json", "w"), default=str, indent=1)
