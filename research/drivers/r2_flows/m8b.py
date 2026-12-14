import sys, json, pickle, numpy as np, polars as pl
sys.stdout.reconfigure(encoding="utf-8")
from veyra.research.intraday.alphas import auction as A, r2_flows as R
OUT = "C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/r2_flows/"
v = A.View(); sess = R.is_sessions(v.dates)
d = pickle.load(open(OUT + "m8_res.pkl", "rb")); res = d["res"]
Nv = v.ad.N
ca_vol = np.asarray(v.ad.ca_vol, dtype=np.float64)
with np.errstate(invalid="ignore", divide="ignore"):
    lca = np.log(np.where(ca_vol > 0, ca_vol, np.nan))
rows = []; ev_rows = []
for kind in ("lowvol", "highbeta"):
    for lab in ("JAJO_ref_FMAN_eff", "FMAN_ref_MJSD_eff"):
        ref, eff, w, r2 = res[(kind, lab)]
        # schedule check: abnormal auction volume of predicted changes vs stayers on the effective day
        diffs = []
        for i in range(1, len(eff)):
            add = (w[i] > 0) & (w[i - 1] == 0); drop = (w[i] == 0) & (w[i - 1] > 0); stay = (w[i] > 0) & (w[i - 1] > 0)
            e = eff[i]
            ab = lca[e] - np.nanmedian(lca[e - 21:e], axis=0)
            ch = np.flatnonzero((add | drop)[:Nv]); st = np.flatnonzero(stay[:Nv])
            diffs.append(np.nanmean(ab[ch]) - np.nanmedian(ab[st]))
            if lab == "JAJO_ref_FMAN_eff":
                for j in ch:
                    ev_rows.append((kind, int(ref[i]), int(e), int(j), 1 if add[j] else -1, float(w[i, j] - w[i - 1, j])))
        diffs = np.array(diffs)
        print(f"{kind} {lab}: abnormal log auction volume, changes minus stayers: {np.nanmean(diffs):.3f} (t {np.nanmean(diffs)/np.nanstd(diffs)*np.sqrt(len(diffs)):.2f}, {len(diffs)} rebalances)")
ev = pl.DataFrame(ev_rows, schema=["kind", "r_ref", "r_eff", "col", "flow", "dw"], orient="row")
ev = ev.with_columns(pl.Series("date", v.dates[ev["r_eff"].to_numpy()])).filter(pl.col("date").dt.year().is_between(2012, 2019))
ev = ev.with_columns(pl.Series("mem", v.member[ev["r_eff"].to_numpy(), ev["col"].to_numpy()])).filter(pl.col("mem"))
print(ev.group_by("kind", "flow").len())
ev.write_parquet(OUT + "m8_events.parquet")
def run(name, sub, d0, d1, entry, exit, sgn, extra=(0, 0), params=None):
    tl = R.hold_log(v, sub[d0].to_numpy() + extra[0], sub[d1].to_numpy() + extra[1], sub["col"].to_numpy(), sgn * sub["flow"].to_numpy(), entry, exit)
    r_ = R.summarise(name, tl, sess, "M8", params or {})
    row = R.table_row(r_, name); row["by_year"] = R.by_year(r_); rows.append(row); print(r_)
for kind in ("lowvol", "highbeta"):
    s = ev.filter(pl.col("kind") == kind)
    run(f"M8b_{kind}_moc_moo", s, "r_eff", "r_eff", "close", "open", -1, (0, 1), {"kind": kind, "leg": "b"})
    run(f"M8b_{kind}_moc_moc", s, "r_eff", "r_eff", "close", "close", -1, (0, 1), {"kind": kind, "leg": "b"})
    run(f"M8c_{kind}_ref_to_effm1", s, "r_ref", "r_eff", "close", "close", 1, (0, -1), {"kind": kind, "leg": "c anticipation"})
    run(f"M8c_{kind}_eff_day_cc", s, "r_eff", "r_eff", "close", "close", 1, (-1, 0), {"kind": kind, "leg": "eff day close-close with flow"})
json.dump(rows, open(OUT + "m8_rows.json", "w"), default=str, indent=1)
