import json
import polars as pl, numpy as np
from veyra.research.intraday.alphas import r2_earnings as R, auction as A
pl.Config.set_tbl_rows(80); pl.Config.set_tbl_cols(30); pl.Config.set_tbl_width_chars(250)
import sys
LOG = "--log" in sys.argv
v = A.View()
t = pl.read_parquet(R.ROOT / "path_table.parquet")
sets = R.earnings_sets(t)
rows, yrs, liq = [], {}, {}
# reference: candidate C (already logged by the auction family)
ref = A.run_candidate(v, "earnings_gap_z4")
ref3 = A.evaluate(v, A.cand_earnings_gap(v, 4.0)[0][1], "id", "C ref 3bp", log=False, cm=R.CM3)
rows.append(R.row(ref, ref3)); yrs["C (ref)"] = ref.by_year["gross_bps"].to_list(); liq["C (ref)"] = R.liq_table(ref)
for name, (df, prm) in sets.items():
    r1 = R.evaluate_set(v, df, name, "I16+M30 earnings path", prm, R.CM1, log=LOG)
    r3 = R.evaluate_set(v, df, name + " 3bp", "I16+M30 earnings path", prm, R.CM3, log=False)
    rows.append(R.row(r1, r3)); yrs[name] = r1.by_year["gross_bps"].to_list(); liq[name] = R.liq_table(r1)
    # overlap with C and the book
    rows[-1]["in_C"] = float(df["in_c"].mean()) if df.height else np.nan
    rows[-1]["in_book"] = float(df["in_book"].mean()) if df.height else np.nan
# I16 neighbourhood grid (trials)
grid = []
for frac in [0.25, 0.5, 1.0]:
    for mc in [0.5, 1.0, 2.0]:
        for mv in [0.0, 0.002, 0.005]:
            if (frac, mc, mv) == (0.5, 1.0, 0.002):
                continue
            df = R.call_disagree(t, frac, mc, mv)
            r = R.evaluate_set(v, df, f"i16_grid_{frac}_{mc}_{mv}", "I16 grid", {"frac": frac, "min_c": mc, "min_vol": mv}, log=LOG)
            grid.append({"frac": frac, "min_c": mc, "min_vol": mv, "n": r.summary["n_trades"], "gross": r.summary["gross_bps"], "t": r.summary["t_gross"], "yrs": A.years_positive(r)})
df = pl.DataFrame(rows)
print(df)
print(pl.DataFrame({k: v + [None] * (8 - len(v)) for k, v in yrs.items()}).transpose(include_header=True))
print(pl.DataFrame([{"name": k, **v} for k, v in liq.items()]))
g = pl.DataFrame(grid); print(g); print(g.select(pl.col("gross").min().alias("gmin"), pl.col("gross").max().alias("gmax"), pl.col("t").min().alias("tmin"), pl.col("t").max().alias("tmax"), pl.col("yrs").min().alias("ymin")))
df.write_parquet(R.ROOT / "earnings_rows.parquet"); g.write_parquet(R.ROOT / "i16_grid.parquet")
json.dump({"yrs": yrs, "liq": liq}, open(R.ROOT / "earnings_yrs_liq.json", "w"), default=float)
