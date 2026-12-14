import json, sys
import polars as pl, numpy as np
from veyra.research.intraday.alphas import r2_earnings as R, auction as A
pl.Config.set_tbl_rows(80); pl.Config.set_tbl_cols(30); pl.Config.set_tbl_width_chars(250)
LOG = "--log" in sys.argv
v = A.View()
arts = pl.read_parquet(R.ROOT / "analyst_articles.parquet")
ev = R.build_pt(v, arts)
rows, yrs, liq = [], {}, {}
def add(res, res3, extra=None):
    rows.append({**R.row(res, res3), **(extra or {})}); yrs[res.name] = res.by_year["gross_bps"].to_list(); liq[res.name] = R.liq_table(res)
for name, (df, prm) in R.pt_sets(ev).items():
    r1 = R.evaluate_set(v, df, name, "I20 price-target innovation", prm, R.CM1, log=LOG)
    r3 = R.evaluate_set(v, df, name + " 3bp", "I20", prm, R.CM3, log=False)
    add(r1, r3, {"short_share": float((df["side"] < 0).mean())})
    for s in (-1, 1):
        sub = df.filter(pl.col("side") == s)
        rs = R.evaluate_set(v, sub, f"{name} side {s}", "I20", prm, R.CM1, log=False)
        rows[-1][f"g_side{s}"] = rs.summary["gross_bps"]
# I19
Z = np.load(R.ROOT / "echo_panels.npz"); P = {k: Z[k] for k in Z.files}
P["dsf"] = A.day_so_far(v, "close")
with np.errstate(invalid="ignore"):
    P["z_cc"] = (v.ret - v.spy_cc[:, None]) / v.sig_cc
sigs = R.echo_signals(v, P)
pmz = A.premarket_gap(v)
earn = np.asarray(v.ad.earn) > 0
with np.errstate(invalid="ignore"):
    e3d = sigs["e3_down"][1]
    sigs["e3_down_gap"] = ("id", np.where(pmz <= -1, e3d, 0).astype(np.int8))
    e1d = sigs["e1_down"][1]
    sigs["e1_down_earn"] = ("on", np.where(A._lag(earn.astype(np.int8)) > 0, e1d, 0).astype(np.int8))
for k, (leg, s) in sigs.items():
    prm = {"z": 3, "min_mat": 2, "p_min": 0.5, "gap_z": 1, "calm_z": 2, "post_hoc": k in ("e3_down_gap", "e1_down_earn")}
    r1 = A.evaluate(v, s, leg, k, log=False, cm=R.CM1)
    if LOG:
        R.E.log_run(r1, R.FAMILY, "I19 analyst echo", {"leg": leg, **prm})
    r3 = A.evaluate(v, s, leg, k + " 3bp", log=False, cm=R.CM3)
    add(r1, r3)
df = pl.DataFrame(rows); print(df)
print(pl.DataFrame({k: (v_ + [None] * 8)[:8] for k, v_ in yrs.items()}).transpose(include_header=True))
print(pl.DataFrame([{"name": k, **v_} for k, v_ in liq.items()]))
df.write_parquet(R.ROOT / "analyst_rows.parquet")
json.dump({"yrs": yrs, "liq": liq}, open(R.ROOT / "analyst_yrs_liq.json", "w"), default=float)
