import sys, json, numpy as np, polars as pl
sys.stdout.reconfigure(encoding="utf-8")
from veyra.research.intraday import costs as C
from veyra.research.intraday.alphas import auction as A, r2_flows as R
OUT = "C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/r2_flows/"
v = A.View(); sess = R.is_sessions(v.dates)
x = pl.read_parquet(OUT + "m15_exposure.parquet")
pos = {s: i for i, s in enumerate(v.ad.ids)}
x = x.with_columns(pl.col("security_id").replace_strict(pos, default=-1, return_dtype=pl.Int64).alias("col"),
                   pl.Series("r", R.rows_of(v.dates, x["session"].to_numpy()))).filter(pl.col("col") >= 0)
adv = R.adv(v)
x = x.with_columns(pl.Series("adv", adv[x["r"].to_numpy(), x["col"].to_numpy()]), pl.Series("mem", v.member[x["r"].to_numpy(), x["col"].to_numpy()]))
x = x.filter(pl.col("mem") & pl.col("adv").is_finite()).with_columns((pl.col("top_value") / pl.col("adv")).alias("expo"))
cal = R.calendar(v.dates)
x = x.join(cal.select("session", "quarter_end"), on="session")
x = x.with_columns((pl.col("expo").rank().over("session", "var") / pl.len().over("session", "var")).alias("pr"))
rows = []
def run(name, sub, sgn, entry, exit, off, params, cm=None):
    tl = R.hold_log(v, sub["r"].to_numpy() + off[0], sub["r"].to_numpy() + off[1], sub["col"].to_numpy(), np.full(sub.height, sgn), entry, exit, cm=cm)
    res = R.summarise(name, tl, sess, "M15", params)
    row = R.table_row(res, name); row["by_year"] = R.by_year(res); rows.append(row); print(res); return res
for var in ("k5_mpNone", "k5_mp200"):
    for q_end in (True, False):
        s = x.filter((pl.col("var") == var) & (pl.col("quarter_end") == q_end) & (pl.col("pr") > 0.9))
        lab = "qend" if q_end else "placebo_other_month_ends"
        run(f"M15_{var}_{lab}_short_moc_moo", s, -1, "close", "open", (0, 1), {"var": var, "days": lab, "leg": "short MOC->MOO"})
        run(f"M15_{var}_{lab}_long_moc_m1_to_moc", s, 1, "close", "close", (-1, 0), {"var": var, "days": lab, "leg": "info: long MOC d-1 -> MOC d (marking up)"})
s = x.filter((pl.col("var") == "k5_mpNone") & pl.col("quarter_end") & (pl.col("pr") > 0.9))
run("M15_k5_mpNone_qend_short_moc_moo_3bp", s, -1, "close", "open", (0, 1), {"auction_bps": 3}, cm=C.CostModel(auction_bps=3))
# bottom decile as a control on quarter ends
s = x.filter((pl.col("var") == "k5_mpNone") & pl.col("quarter_end") & (pl.col("pr") <= 0.1))
run("M15_k5_mpNone_qend_bottom10_short_moc_moo", s, -1, "close", "open", (0, 1), {"control": "bottom decile"})
json.dump(rows, open(OUT + "m15_rows.json", "w"), default=str, indent=1)
