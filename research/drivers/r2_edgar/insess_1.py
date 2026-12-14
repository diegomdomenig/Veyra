import json, polars as pl
from veyra.research.intraday.alphas import r2_edgar as X
cx = X.Ctx()
i11 = cx.one_per_company(pl.read_parquet(X.OUT / "i11_events.parquet").filter(pl.col("member")))
i11 = i11.filter(pl.col("kind") == X.INSESSION).select("security_id", "ts", "side", "dv_rank",
    pl.lit("i11").alias("src"), pl.col("drop_z"), pl.col("first2y"), pl.col("second"), pl.lit(None, pl.String).alias("rung"), pl.lit(False).alias("serial"))
i12 = cx.one_per_company(pl.read_parquet(X.OUT / "i12_events.parquet"))
i12 = i12.filter(pl.col("kind") == X.INSESSION).select("security_id", "ts", "side", "dv_rank",
    pl.lit("i12").alias("src"), pl.lit(None, pl.Float64).alias("drop_z"), pl.lit(False).alias("first2y"), pl.lit(False).alias("second"), "rung", "serial")
ev = pl.concat([i11, i12])
pre = {}
base = X.run_to_close(ev, "pooled", "pooled", log_run=False)
for src in ("i11", "i12"):
    pass
rows = []
V = {"I11 all": (pl.col("src") == "i11"), "I11 drop2s": (pl.col("src") == "i11") & (pl.col("drop_z") < -2),
     "I11 first2y": (pl.col("src") == "i11") & pl.col("first2y"), "I11 second": (pl.col("src") == "i11") & pl.col("second"),
     "I12 orig": pl.col("rung") == "orig", "I12 orig_serial": (pl.col("rung") == "orig") & pl.col("serial"),
     "I12 switch": pl.col("rung") == "switch", "I12 escalate": pl.col("rung") == "escalate", "I12 exit": pl.col("rung") == "exit"}
for nm, m in V.items():
    r = X.subset(base, m, f"{nm} +1min->close", nm.split()[0] + " in session", {"variant": nm.split()[1]})
    row = X.report_row(r); row["byyear"] = X.by_year(r); row["liq"] = X.by_liq(r); rows.append(row); print(r)
# pre-event moves per source
for src in ("i11", "i12"):
    e = ev.filter(pl.col("src") == src)
    print(src, X.pre_minutes(e))
json.dump(rows, open(X.OUT / "insess_1.json", "w"), default=str, indent=1)
