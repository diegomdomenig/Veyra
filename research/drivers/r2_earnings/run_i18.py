import json, sys, pickle
import polars as pl, numpy as np
from veyra.news import jev
from veyra.research.intraday.alphas import r2_earnings as R, auction as A
LOG = "--log" in sys.argv
v = A.View()
src = pl.read_parquet(R.ROOT / "driver_sources.parquet")
lab = jev.cached(False, R.DRIVER_SOURCE).select("id", "security_id", "driver", *[c for c in jev.cached(False, R.DRIVER_SOURCE).columns if c.startswith("driver_p_")])
src = src.join(lab, on=["id", "security_id"], how="left").with_columns(pl.col("driver").fill_null("nolabel"))
print(src.group_by("driver").len().sort("len"))
# soft typing (post hoc): typed when the typed classes' probability mass is at least 0.15
ps = src.with_columns(
    pl.when((pl.col("driver_p_industry_demand").fill_null(0) + pl.col("driver_p_costs").fill_null(0) >= 0.15) & (pl.col("driver_p_industry_demand").fill_null(0) + pl.col("driver_p_costs").fill_null(0) > pl.col("driver_p_share_shift").fill_null(0))).then(pl.lit("industry_demand"))
    .when(pl.col("driver_p_share_shift").fill_null(0) >= 0.15).then(pl.lit("share_shift")).otherwise(pl.col("driver")).alias("driver"))
print("soft", ps.group_by("driver").len().sort("len"))
pf = R.ROOT / "peers.pkl"
if pf.exists():
    peers = pickle.loads(pf.read_bytes())
else:
    peers = R.peer_lists(v); pf.write_bytes(pickle.dumps(peers))
rows, yrs, liq = [], {}, {}
def ev(name, df, prm):
    r1 = R.evaluate_set(v, df, name, "I18 typed read-through", prm, R.CM1, log=LOG)
    r3 = R.evaluate_set(v, df, name, "I18", prm, R.CM3, log=False)
    rows.append(R.row(r1, r3)); yrs[name] = r1.by_year["gross_bps"].to_list(); liq[name] = R.liq_table(r1)
    print(r1)
tr = R.readthrough_trades(v, src, peers)
tr.write_parquet(R.ROOT / "i18_trades.parquet")
print(tr.group_by("kind", "driver").len().sort("kind", "driver"))
ev("i18_untyped", tr.filter(pl.col("kind") == "untyped"), {"beta": 0.25, "max_follow": 0.5})
ev("i18_typed", tr.filter(pl.col("kind") == "typed"), {"beta": 0.25, "max_follow": 0.5})
for drv in ["industry_demand", "costs", "share_shift"]:
    x = tr.filter(pl.col("kind") == "typed", pl.col("driver") == drv)
    if x.height >= 20:
        ev(f"i18_typed_{drv}", x, {"driver": drv})
# untyped split by label: does the same-sign read-through differ by driver?
for drv in ["execution", "unclear", "one_off", "nolabel", "share_shift", "industry_demand"]:
    x = tr.filter(pl.col("kind") == "untyped", pl.col("driver") == drv)
    if x.height >= 20:
        r = R.evaluate_set(v, x, f"i18 untyped {drv}", "I18", {}, R.CM1, log=False)
        print("  untyped same-sign, driver", drv, r)
trs = R.readthrough_trades(v, ps, peers)
ev("i18_typed_soft", trs.filter(pl.col("kind") == "typed"), {"soft": 0.15, "post_hoc": True})
for drv in ["industry_demand", "share_shift"]:
    x = trs.filter(pl.col("kind") == "typed", pl.col("driver") == drv)
    if x.height >= 20:
        r = R.evaluate_set(v, x, f"i18 soft {drv}", "I18", {}, R.CM1, log=False); print("  soft", drv, r)
pl.DataFrame(rows).write_parquet(R.ROOT / "i18_rows.parquet")
json.dump({"yrs": yrs, "liq": liq}, open(R.ROOT / "i18_yrs_liq.json", "w"), default=float)
