"""After i4_e2e: log the I5/M5 bins as trials, run the surviving I5 class end to end, gate the e2e C1/C2 logs (M31)."""
import logging, pickle, numpy as np, polars as pl
from pathlib import Path
from veyra.research import panel as P, slots
from veyra.research.intraday import events as E, costs as C
from veyra.research.intraday.alphas import r2_sharpen as R, auction as AU, liq
logging.basicConfig(level=logging.WARNING)
pl.Config(tbl_rows=60, tbl_cols=30, tbl_width_chars=250)
CACHE = Path(r"C:\Users\diego\AppData\Local\Temp\claude\s\788439766341\scratchpad\ix_liq\cache")
SESS = liq.sessions(CACHE)
v = AU.View(); arrs = R.load_arrays(); an = R.anatomy(v, arrs)
# ---- log I5/M5 bins (table, bar costs)
sets = pickle.load(open("i5_sets.pkl", "rb"))
bins = pl.read_parquet(R.ROOT / "i5_bins.parquet")
names = {"C3 no-news fade": "c3", "news gap follow": "news"}
for (setname, var), g in bins.group_by(["set", "var"]):
    q1, q2 = (float(x) for x in g["edges"][0].split("/"))
    s = sets[names[setname]]
    lab = pl.when(pl.col(var) <= q1).then(pl.lit("1 low")).when(pl.col(var) <= q2).then(pl.lit("2 mid")).otherwise(pl.lit("3 high"))
    s = s.filter(pl.col(var).is_finite()).with_columns(lab.alias("bin"))
    for b in ("1 low", "2 mid", "3 high"):
        R.summarise(f"I5/M5 {setname} {var} {b} (table)", s.filter(pl.col("bin") == b), SESS,
                    idea="I5/M5 gap anatomy and participation bins (edges fit 2012-15)", params={"set": setname, "var": var, "bin": b, "edges": [q1, q2]})
# ---- surviving I5 class end to end (quote costs)
slots.acquire_slot()
p = P.cached()
js = an["jump_sh"]
keep = (js > -0.00821) & (js <= 0.285)
q = C.CostModel(spread_model="quote")
r = E.run(R.gap_fade_r2(3.0, "has_any", False, keep, list(v.ad.ids), v.dates, follow=True), E.Spec(exit="close", cost=q),
          name="I5 news gap follow, print confirms 09:25 level (jump share in 2012-15 middle tercile), quote costs", p=p)
E.log_run(r, R.FAMILY, "I5 end-to-end (quote costs)", {"z": 3, "jump_sh": [-0.00821, 0.285]})
print(pl.DataFrame([R.row(r)]))
r0 = E.run(R.gap_fade_r2(3.0, "has_any", False, None, follow=True), E.Spec(exit="close", cost=q), name="I5 parent: news gap follow |z|>=3, quote costs", p=p)
E.log_run(r0, R.FAMILY, "I5 end-to-end (quote costs)", {"z": 3})
print(pl.DataFrame([R.row(r0)]))
pickle.dump({"i5": (r.summary, r.by_year, r.trades), "i5_parent": (r0.summary, r0.by_year, r0.trades)}, open(R.ROOT / "i5_e2e.pkl", "wb"))
