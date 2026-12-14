import json
import polars as pl
from veyra.research.intraday.alphas import r2_earnings as R
out = []
def fmt(x, d=1):
    return "" if x is None or x != x else f"{x:.{d}f}"
for tag in ["earnings", "analyst", "i18"]:
    f = R.ROOT / f"{tag}_rows.parquet"
    if not f.exists():
        continue
    df = pl.read_parquet(f)
    yl = json.load(open(R.ROOT / f"{tag}_yrs_liq.json"))
    out.append(f"\n### {tag}\n")
    out.append("| set | trades/day | gross bp (t) | cost | net | net @3bp | hit | Sharpe g / n | yrs + | top-5% days | capped | in C | in book |")
    out.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for r in df.iter_rows(named=True):
        out.append(f"| {r['name']} | {fmt(r['per_day'],2)} | {fmt(r['gross'])} ({fmt(r['t'])}) | {fmt(r['cost'])} | {fmt(r['net'])} | {fmt(r.get('net3'))} | {fmt(r['hit'],3)} | {fmt(r['sh_g'],2)} / {fmt(r['sh_n'],2)} | {r['yrs_pos']}/8 | {fmt(r['top5'],2)} | {fmt(100*r['capped'],1)}% | {fmt(100*r['in_C'],0) + '%' if r.get('in_C') is not None and r.get('in_C')==r.get('in_C') else ''} | {fmt(100*r['in_book'],0) + '%' if r.get('in_book') is not None and r.get('in_book')==r.get('in_book') else ''} |")
    out.append("\n| set | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 |")
    out.append("|---|---|---|---|---|---|---|---|---|")
    for k, v in yl["yrs"].items():
        out.append(f"| {k} | " + " | ".join(fmt(x) for x in v) + " |")
    out.append("\n| set | top 100 | 101-300 | 301-600 | 601+ |")
    out.append("|---|---|---|---|---|")
    for k, v in yl["liq"].items():
        out.append(f"| {k} | " + " | ".join(fmt(v.get(g)) for g in ["1-100", "101-300", "301-600", "601+"]) + " |")
open(R.ROOT.parent.parent.parent.parent / "tmp_tables.md" if False else r"C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/r2_earnings/tables.md", "w", encoding="utf-8").write("\n".join(out))
print("\n".join(out))
