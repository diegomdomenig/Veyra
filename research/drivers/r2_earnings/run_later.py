import json
import polars as pl
from veyra.research.intraday.alphas import r2_earnings as R, auction as A
v = A.View()
t = pl.read_parquet(R.ROOT / "path_table.parquet")
sets = R.earnings_sets(t)
rows = pl.read_parquet(R.ROOT / "earnings_rows.parquet").to_dicts()
yl = json.load(open(R.ROOT / "earnings_yrs_liq.json"))
for name in ("m30_later1", "m30_later2"):
    df, prm = sets[name]
    r1 = R.evaluate_set(v, df, name, "M30 earnings path (post hoc)", prm, R.CM1, log=True)
    r3 = R.evaluate_set(v, df, name, "M30", prm, R.CM3, log=False)
    row = R.row(r1, r3); row["in_C"] = float(df["in_c"].mean()); row["in_book"] = float(df["in_book"].mean())
    rows.append(row); yl["yrs"][name] = r1.by_year["gross_bps"].to_list(); yl["liq"][name] = R.liq_table(r1)
    print(row, yl["yrs"][name], yl["liq"][name])
    o = df.filter(~pl.col("in_c"), ~pl.col("in_book"))
    ro = R.evaluate_set(v, o, name + " outside", "M30", prm, R.CM1, log=False)
    print("outside legs", ro)
pl.DataFrame(rows).write_parquet(R.ROOT / "earnings_rows.parquet")
json.dump(yl, open(R.ROOT / "earnings_yrs_liq.json", "w"), default=float)
