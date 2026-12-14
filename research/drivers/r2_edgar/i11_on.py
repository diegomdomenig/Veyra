import json, polars as pl
from veyra.research.intraday.alphas import r2_edgar as X
cx = X.Ctx()
ev = pl.read_parquet(X.OUT / "i11_events.parquet")
ev = cx.one_per_company(ev.filter(pl.col("member")))
on = ev.filter(pl.col("kind") == X.OVERNIGHT)
rows = []
variants = {"all": pl.lit(True), "drop2s": pl.col("drop_z") < -2, "first2y": pl.col("first2y")}
for nm, m in variants.items():
    e = on.filter(m)
    sig = cx.to_signal(e)
    for k in (1, 3):
        r = X.eval_overnight(cx, sig, f"I11 {nm} MOO->MOC+{k}", "I11 insider buys overnight", {"variant": nm}, k=k)
        row = X.report_row(r); row["byyear"] = X.by_year(r); row["liq"] = X.by_liq(r)
        row["net3"] = X.recost(r, X.CM3).summary["net_bps"]
        if False:
            row["pre"] = X.pre_move(cx, e.filter(pl.col("ts").dt.year().is_between(2012, 2019)))
        rows.append(row); print(r)
json.dump(rows, open(X.OUT / "i11_on_k.json", "w"), default=str, indent=1)
for r in rows: print(r["name"], r.get("pre"), r["byyear"])
