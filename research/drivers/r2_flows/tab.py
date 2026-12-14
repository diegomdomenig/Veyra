import sys, json, glob, polars as pl
sys.stdout.reconfigure(encoding="utf-8")
OUT = "C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/r2_flows/"
rows = []
for f in sorted(glob.glob(OUT + "*_rows.json")):
    for r in json.load(open(f)):
        rows.append(r)
for r in rows:
    by = r.get("by_year") or {}
    yb = " ".join(f"{by.get(str(y), by.get(y, '')) if by.get(str(y), by.get(y)) is not None else '-'}" for y in range(2012, 2020))
    print(f"| {r['candidate']} | {r['days_per_year']:.1f} | {r['trades_per_event_day']:.1f} | {r['gross_bps']:.1f} ({r['t']:.1f}) | {r['cost_bps']:.1f} | {r['net_bps']:.1f} | {r['hit']:.2f} | {r['sh_g']:.2f} / {r['sh_n']:.2f} | {r['yrs_pos']}/{r['yrs']} | {r['top5']:.2f} | {r['capped']:.2f} | {yb} |")
runs = pl.read_parquet("data/research/intraday/runs.parquet").filter(pl.col("family") == "r2_flows")
print(runs.height, runs.group_by("idea").len().sort("idea"))
