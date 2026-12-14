import json, polars as pl
from veyra.research.intraday.alphas import r2_edgar as X
cx = X.Ctx()
ev = cx.place(X.activist_events())
ev = ev.filter(pl.col("member"))
ev.write_parquet(X.OUT / "i12_events.parquet")
print(ev.filter(pl.col("ts").dt.year().is_between(2012, 2019)).group_by("rung", "kind").agg(pl.len(), pl.col("serial").sum()).sort("rung", "kind"))
ev = cx.one_per_company(ev)
on = ev.filter(pl.col("kind") == X.OVERNIGHT)
rows = []
variants = {"orig": pl.col("rung") == "orig", "orig_serial": (pl.col("rung") == "orig") & pl.col("serial"),
            "switch": pl.col("rung") == "switch", "escalate": pl.col("rung") == "escalate",
            "exit": pl.col("rung") == "exit"}
for nm, m in variants.items():
    e = on.filter(m)
    sig = cx.to_signal(e)
    for k in (0, 3):
        r = X.eval_overnight(cx, sig, f"I12 {nm} MOO->MOC+{k}", "I12 activist ladder overnight", {"variant": nm}, k=k)
        row = X.report_row(r); row["byyear"] = X.by_year(r); row["liq"] = X.by_liq(r)
        row["net3"] = X.recost(r, X.CM3).summary["net_bps"]
        if k == 0:
            row["pre"] = X.pre_move(cx, e.filter(pl.col("ts").dt.year().is_between(2012, 2019)))
        rows.append(row); print(r, row.get("pre"))
json.dump(rows, open(X.OUT / "i12_on.json", "w"), default=str, indent=1)
