import sys, json, numpy as np, polars as pl
sys.stdout.reconfigure(encoding="utf-8")
from veyra.research.intraday.alphas import auction as A, r2_flows as R
OUT = "C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/r2_flows/"
v = A.View(); sess = R.is_sessions(v.dates)
mcap = R.fund_slice(v)["mcap"]
ca_vol = np.asarray(v.ad.ca_vol, dtype=np.float64)
with np.errstate(invalid="ignore", divide="ignore"):
    lca = np.log(np.where(ca_vol > 0, ca_vol, np.nan))
rows = []
for brk, band in [(900, (750, 1080)), (1000, (850, 1200))]:
    m = R.russell_migrations(v, mcap, brk, band).filter(pl.col("recon").str.slice(0, 4).cast(int).is_between(2012, 2019))
    # verification: abnormal auction volume on the effective day, migrants minus other members ranked 600-1500
    diffs = []
    for rc, g in m.group_by("recon"):
        e = int(g["r_eff"][0])
        ab = lca[e] - np.nanmedian(lca[e - 21:e], axis=0)
        others = np.setdiff1d(np.flatnonzero(v.member[e]), g["col"].to_numpy())
        diffs.append((rc[0], np.nanmean(ab[g["col"].to_numpy()]) - np.nanmedian(ab[others]), g.height, (g["flow"] > 0).sum()))
    print(brk, band, diffs)
    m = m.with_columns(pl.Series("mem", v.member[m["r_eff"].to_numpy(), m["col"].to_numpy()])).filter(pl.col("mem"))
    for leg, (entry, exit, off, sg) in {"b_moc_moo": ("close", "open", (0, 1), -1), "b_moc_moc": ("close", "close", (0, 1), -1),
                                        "c_rank_to_effm1": ("close", "close", None, 1), "eff_day_cc_with_flow": ("close", "close", (-1, 0), 1)}.items():
        if off is None:
            d0, d1 = m["r_rank"].to_numpy(), m["r_eff"].to_numpy() - 1
        else:
            d0, d1 = m["r_eff"].to_numpy() + off[0], m["r_eff"].to_numpy() + off[1]
        tl = R.hold_log(v, d0, d1, m["col"].to_numpy(), sg * m["flow"].to_numpy(), entry, exit)
        res = R.summarise(f"M9R_brk{brk}_{leg}", tl, sess, "M9-russell", {"brk": brk, "band": band, "leg": leg})
        r = R.table_row(res); r["by_year"] = R.by_year(res); rows.append(r); print(res)
        print("    by flow:", tl.group_by("side").agg(pl.len(), (pl.col("gross").mean()*1e4)).sort("side").rows())
json.dump(rows, open(OUT + "m9r_rows.json", "w"), default=str, indent=1)
