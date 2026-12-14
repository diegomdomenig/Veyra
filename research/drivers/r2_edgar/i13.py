import json, numpy as np, polars as pl
from veyra.research.intraday.alphas import r2_edgar as X
from veyra.research.intraday.alphas import auction as AU
cx = X.Ctx()
of = X.offering_events()
of.write_parquet(X.OUT / "offer_events.parquet")
ev = cx.place(of).filter(pl.col("member") & (pl.col("kind") == X.OVERNIGHT) & (pl.col("ts").dt.year() <= 2019))
print(ev.group_by("security", "atm").agg(pl.len()).sort("len", descending=True))
d, j = ev["d"].to_numpy(), ev["col"].to_numpy()
gz = AU.premarket_gap(cx.v)[d, j]
g = np.asarray(cx.v.ad.pm_gap, dtype=np.float64)[d, j]
ev = ev.with_columns(pl.Series("gap_z", gz), pl.Series("gap", g), pl.lit(1, pl.Int8).alias("side"))
# one per company-session; a company-session is "secondary" / "prelim" if any of its filings is
ev = ev.sort("dv_rank").group_by("cik", "d").agg(pl.all().first(), pl.col("secondary").any().alias("sec_any"), pl.col("prelim").any().alias("pre_any"))
ev.write_parquet(X.OUT / "i13_events.parquet")
com = ev.filter((pl.col("security") == "common") & ~pl.col("atm"))
print("common, not ATM:", com.height, "gap<=-2%:", (com["gap"] <= -0.02).sum(), "z<=-2:", (com["gap_z"] <= -2).sum(), "no pm price:", com["gap"].is_nan().sum())
rows = []
V = [("M20 gap<=-2%", com.filter(pl.col("gap") <= -0.02), (0,)),
     ("I13 z<=-2", com.filter(pl.col("gap_z") <= -2), (0, 3)),
     ("I13 all common", com, (0,)),
     ("I13 z<=-2 secondary", com.filter((pl.col("gap_z") <= -2) & pl.col("sec_any")), (0,)),
     ("I13 z<=-2 primary", com.filter((pl.col("gap_z") <= -2) & ~pl.col("sec_any")), (0,)),
     ("I13 ATM", ev.filter(pl.col("atm") & (pl.col("security") == "common")), (0,))]
for nm, e, ks in V:
    for k in ks:
        r = X.eval_overnight(cx, cx.to_signal(e), f"{nm} buy MOO->MOC+{k}", nm.split()[0] + " offering support", {"variant": nm}, k=k)
        row = X.report_row(r); row["byyear"] = X.by_year(r); row["liq"] = X.by_liq(r); row["net3"] = X.recost(r, X.CM3).summary["net_bps"]
        if k == 0: row["pre"] = X.pre_move(cx, e)
        rows.append(row); print(r, row.get("pre"))
json.dump(rows, open(X.OUT / "i13.json", "w"), default=str, indent=1)
