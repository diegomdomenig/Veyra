import sys, json, numpy as np, polars as pl
sys.stdout.reconfigure(encoding="utf-8")
from veyra.research.intraday import costs as C
from veyra.research.intraday.alphas import auction as A, r2_flows as R
OUT = "C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/r2_flows/"
v = A.View()
e = R.sp500_events(v)
e = e.filter(pl.col("pit") & pl.col("trade_day").dt.year().is_between(2012, 2019))
sess = R.is_sessions(v.dates)
mem = v.member
e = e.with_columns(pl.Series("mem", mem[e["r_td"].to_numpy(), e["col"].to_numpy()]))
print(e.group_by("action", "continues", "mem").len().sort("action"))
rows = []
results = {}
def run(name, sub, entry, exit, off0, off1, sgn, base="r_td", cm=None):
    d0 = sub[base].to_numpy() + off0
    d1 = sub[base].to_numpy() + off1 if isinstance(off1, int) else sub[off1].to_numpy()
    tl = R.hold_log(v, d0, d1, sub["col"].to_numpy(), sgn * sub["flow"].to_numpy(), entry, exit, cm=cm)
    res = R.summarise(name, tl, sess, "M9", {"entry": entry, "exit": exit, "off": [off0, str(off1)], "sgn": sgn, "n_ev": sub.height, "auction_bps": (cm or C.CostModel()).auction_bps})
    results[name] = res
    row = R.table_row(res, name); row["by_year"] = R.by_year(res); rows.append(row)
    print(res)
groups = {"add": e.filter(pl.col("action") == "add"),
          "del": e.filter((pl.col("action") == "delete") & pl.col("continues"))}
for g, sub in groups.items():
    # (b) against the flow from the trade-day MOC
    run(f"M9b_{g}_moc_moo", sub, "close", "open", 0, 1, -1)
    run(f"M9b_{g}_moc_moc", sub, "close", "close", 0, 1, -1)
    run(f"M9b_{g}_moc_moc5", sub, "close", "close", 0, 5, -1)
    run(f"M9b_{g}_moc_moo_3bp", sub, "close", "open", 0, 1, -1, cm=C.CostModel(auction_bps=3))
    # (c) with the flow, the morning after the announcement
    kn = sub.filter(pl.col("r_kn") >= 0)
    run(f"M9c_{g}_kn_moo_moc", kn, "open", "close", 0, 0, 1, base="r_kn")
    # anticipation: open of the known day to the trade-day close (informational)
    run(f"M9c_{g}_kn_moo_td_moc", kn, "open", "close", 0, "r_td", 1, base="r_kn")
    # run-up to the trade day, excluding the announcement morning: close kn -> close td-1
    kk = kn.filter(pl.col("r_td") - 1 > pl.col("r_kn"))
    

json.dump(rows, open(OUT + "m9_rows.json", "w"), default=str, indent=1)
