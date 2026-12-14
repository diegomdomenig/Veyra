import sys, json, numpy as np, polars as pl
sys.stdout.reconfigure(encoding="utf-8")
from veyra.research.intraday import costs as C
from veyra.research.intraday.alphas import auction as A, r2_flows as R
OUT = "C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/r2_flows/"
v = A.View()
sess = R.is_sessions(v.dates)
t = pl.read_parquet(OUT + "m7_table.parquet").filter(pl.col("event").dt.year().is_between(2012, 2019))
u = t.filter(pl.col("ds").is_finite() & (pl.col("ds").abs() < 0.05) & pl.col("score").is_finite() & (pl.col("ds") != 0))
rows = []
def tails(df, q):
    r = df.with_columns((pl.col("score").rank().over("event") / pl.len().over("event")).alias("pr"))
    return r.filter((pl.col("pr") > 1 - q) | (pl.col("pr") <= q)).with_columns(pl.col("score").sign().cast(pl.Int8).alias("flow"))
def run(name, sub, d0c, d1c, entry, exit, sgn, cm=None, extra=None):
    tl = R.hold_log(v, sub[d0c].to_numpy() + (extra or (0, 0))[0], sub[d1c].to_numpy() + (extra or (0, 0))[1], sub["col"].to_numpy(), sgn * sub["flow"].to_numpy(), entry, exit, cm=cm)
    res = R.summarise(name, tl, sess, "M7", {"d0": d0c, "d1": d1c, "entry": entry, "exit": exit, "sgn": sgn, "auction_bps": (cm or C.CostModel()).auction_bps, "n": sub.height})
    r = R.table_row(res, name); r["by_year"] = R.by_year(res); rows.append(r); print(res)
    return res
for q in (0.1, 0.05):
    s = tails(u, q)
    print(q, s.height, s.group_by("flow").len())
    run(f"M7a_q{q}_front_run", s, "r_d", "r_e", "close", "close", 1)
    run(f"M7a_q{q}_front_run_ex_event", s, "r_d", "r_e", "close", "close", 1, extra=(0, -1))
    run(f"M7b_q{q}_moc_moo", s, "r_e", "r_e", "close", "open", -1, extra=(0, 1))
    run(f"M7b_q{q}_moc_moc", s, "r_e", "r_e", "close", "close", -1, extra=(0, 1))
    if q == 0.1:
        run(f"M7b_q{q}_moc_moo_3bp", s, "r_e", "r_e", "close", "open", -1, cm=C.CostModel(auction_bps=3), extra=(0, 1))
json.dump(rows, open(OUT + "m7_rows.json", "w"), default=str, indent=1)
