"""Task 1: candidates that enter at the close with 15:45 information, re-run with a decision
strictly before the MOC cut-off (15:40 for NYSE listings before 2019-04-01). In-sample only.
New (cut-off-safe) runs are logged under family "bundle_cutoff"; the old-cut reruns are
reproductions (not logged)."""

import json
import sys
from datetime import UTC, date, datetime, time

import numpy as np
import polars as pl

sys.stdout.reconfigure(encoding="utf-8")
from veyra.research.intraday.alphas import auction as A  # noqa: E402
from veyra.research.intraday.alphas import r2_earnings as RE  # noqa: E402

OUT = "C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/bundle_auction/"
FAM = "bundle_cutoff"
LOG = "--log" in sys.argv
v = A.View()
rows, years, liq = [], {}, {}


def rec(label, res, cut):
    s = res.summary
    rows.append({"candidate": label, "cut": cut, "n": s["n_trades"], "per_day": s["trades_per_day"],
                 "gross": s["gross_bps"], "t": s["t_gross"], "hit": s["hit_rate"],
                 "cost": s["cost_bps"], "net": s["net_bps"], "sh_g": s["sharpe_gross"],
                 "sh_n": s["sharpe_net"], "yrs": A.years_positive(res),
                 "top5": s["top5pct_days_share"], "capped": s["capped_share"]})
    years[f"{label} [{cut}]"] = dict(zip(res.by_year["year"].to_list(),
                                         res.by_year["gross_bps"].to_list(), strict=True))
    lq = A.by_liquidity(res)
    liq[f"{label} [{cut}]"] = dict(zip(lq["liq"].to_list(), lq["gross_bps"].to_list(), strict=True))
    tl = res.trades
    liq[f"{label} [{cut}]"]["within_cap"] = float(tl.filter(~pl.col("capped"))["gross"].mean() * 1e4)
    print(f"{label} [{cut}]: {res}", flush=True)


# share of on-leg decisions affected
cut40 = v.cut1540
inis = (v.dates >= np.datetime64("2012-01-01")) & (v.dates <= np.datetime64("2019-12-31"))
mem = v.member & inis[:, None]
print("member-sessions 2012-2019 whose MOC decision moves to 15:40:",
      round(float(cut40[mem].mean()), 3), flush=True)

# --------------------------------------------------------------- auction composite (B, B')
for q, key in ((0.01, "composite_1pct"), (0.02, "composite_2pct")):
    for cut in ("1545", "safe"):
        legs = A.cand_composite(v, q, cut=cut)
        log = LOG and cut == "safe"
        res = [A.evaluate(v, s, leg, f"{key} {leg} cut={cut}", "auction composite, MOC cut-off",
                          {"q": q, "cut": cut}, log=log, family=FAM) for leg, s in legs]
        rec(f"{key} on leg", res[0], cut)
        rec(f"{key} id leg", res[1], cut)
        both = A.combine(v, res, f"{key} cut={cut}", "auction composite, MOC cut-off",
                         {"q": q, "cut": cut}, log=log, family=FAM)
        rec(key, both, cut)
        if q == 0.01:
            on = legs[0][1]
            if cut == "1545":
                on_old = on
            else:
                chg = (on != on_old) & inis[:, None]
                print("1%: on-leg (session, name) signals that change:", int(chg.sum()), "of",
                      int(((on != 0) & inis[:, None]).sum()), flush=True)

# composite parts alone (on leg, fade the 15-minute return / flow), 2% and 10% tails
memp = A._lag(v.member.astype(np.float64)) > 0
for cut in ("1545", "safe"):
    p = A._parts(v, cut)
    for part in ("l15", "bvc"):
        for q in (0.02, 0.10):
            sig = A.tails(p[part], memp, q, -1)
            res = A.evaluate(v, sig, "on", f"{part} fade {q:g} cut={cut}",
                             "auction 15-min part, MOC cut-off", {"part": part, "q": q, "cut": cut},
                             log=LOG and cut == "safe", family=FAM)
            rec(f"part {part} fade {q:g} (on)", res, cut)

# --------------------------------------------------------------- r2_earnings I19 E1
from veyra.news import jev  # noqa: E402


def jev_scores_is(lo: date, hi: date) -> pl.DataFrame:
    """``r2_earnings.jev_scores`` without materialising 2020+ rows (lazy, filtered on scan)."""
    files = sorted(jev.cache_dir(False, "benzinga").glob("part-*.parquet"))
    lf = pl.concat([pl.scan_parquet(f) for f in files], how="diagonal_relaxed")
    return (
        lf.filter(pl.col("published") < datetime(2020, 1, 2, tzinfo=UTC))
        .with_columns(pl.col("published").dt.convert_time_zone(RE.NY).dt.replace_time_zone(None)
                      .alias("ny"))
        .filter(pl.col("ny").dt.date().is_between(lo, hi))
        .select("id", "security_id", "ny", pl.col("direction_p_up").alias("p_up"),
                pl.col("direction_p_down").alias("p_down"), "materiality", "category", "chars")
        .collect()
    )  # fmt: skip


jv = jev_scores_is(date(2011, 12, 1), date(2019, 12, 31))
Z = np.load(RE.ROOT / "echo_panels.npz")
P = {k: Z[k] for k in Z.files}
earn = np.asarray(v.ad.earn) > 0
with np.errstate(invalid="ignore"):
    P["z_cc"] = (v.ret - v.spy_cc[:, None]) / v.sig_cc


def neg_pos(cut: str, z: float = 3.0, min_mat: int = 2, p_min: float = 0.5):
    """``r2_earnings.echo_panels``' neg_day / pos_day with the 15:45 decision or the safe one
    (articles from the decision time of d-1 to before that of d, and the return to it)."""
    out = {}
    for c in ("1545", "1540"):
        jd = RE.day_session(jv["ny"], v.dates, v.ad.early, time(15, int(c[2:])))
        j2 = jv.with_columns(pl.Series("d", jd))
        mat = pl.col("materiality") >= min_mat
        out[c] = (RE._grid(v, j2.filter(mat, pl.col("p_down") >= p_min)),
                  RE._grid(v, j2.filter(mat, pl.col("p_up") >= p_min)))
    if cut == "1545":
        neg, pos = out["1545"]
    else:
        neg = A.at_cut(v, out["1545"][0], out["1540"][0])
        pos = A.at_cut(v, out["1545"][1], out["1540"][1])
    dsf = A.day_so_far(v, "close", cut=cut)
    with np.errstate(invalid="ignore"):
        return neg & (dsf <= -z) & v.member, pos & (dsf >= z) & v.member, dsf


for cut in ("1545", "safe"):
    nd, pdy, dsf = neg_pos(cut)
    if cut == "1545":  # the rebuilt 15:45 panels must equal the cached ones
        print("neg_day equals cache:", np.array_equal(nd, P["neg_day"]),
              "pos_day equals cache:", np.array_equal(pdy, P["pos_day"]), flush=True)
    Q = {**P, "neg_day": nd, "pos_day": pdy, "dsf": dsf}
    sigs = RE.echo_signals(v, Q)
    e1d = sigs["e1_down"][1]
    sets = {"I19 E1 down (all)": e1d, "I19 E1 up (mirror)": sigs["e1_up"][1],
            "I19 E1 down, earnings day (row 5)":
                np.where(A._lag(earn.astype(np.int8)) > 0, e1d, 0).astype(np.int8)}
    for lab, s in sets.items():
        res = A.evaluate(v, s, "on", f"{lab} cut={cut}", "I19 E1, MOC cut-off", {"cut": cut},
                         log=LOG and cut == "safe", cm=RE.CM1, family=FAM)
        rec(lab, res, cut)
        if lab.endswith("(row 5)"):
            r3 = A.evaluate(v, s, "on", f"{lab} 3bp", log=False, cm=RE.CM3)
            rows[-1]["net3"] = r3.summary["net_bps"]

df = pl.DataFrame(rows)
pl.Config.set_tbl_rows(100)
pl.Config.set_tbl_cols(30)
pl.Config.set_tbl_width_chars(250)
print(df)
df.write_parquet(OUT + "cutoff_rows.parquet")
json.dump({"years": years, "liq": liq}, open(OUT + "cutoff_years_liq.json", "w"), indent=1,
          default=float)
