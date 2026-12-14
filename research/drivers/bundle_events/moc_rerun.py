"""MOC cut-off re-runs (in-sample 2012-2019, panel cut at 2019): close_exit 'moc' vs 'auto'."""
import json, sys, time
sys.stdout.reconfigure(encoding="utf-8")
from pathlib import Path
import numpy as np, polars as pl
from veyra.research.intraday import costs as C, events as E, minute_events as ME
from veyra.research.intraday.alphas import eod, liq as L, r2_edgar as X, r2_sharpen as R

OUT = Path("C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/bundle_events/moc")
OUT.mkdir(exist_ok=True)
which = sys.argv[1].split(",")
p = X.panel_is()
assert p.dates[-1] <= np.datetime64("2019-12-31")
BAR, QUOTE = C.CostModel(spread_model="bar"), C.CostModel(spread_model="quote")
rows = []


def row(r, key, ce, cm):
    s = r.summary
    late = float(r.trades["moc_late"].mean()) if "moc_late" in r.trades.columns else 0.0
    d = {"book": key, "close_exit": ce, "costs": cm, "n": s["n_trades"], "per_day": round(s["trades_per_day"], 2),
         "gross": round(s["gross_bps"], 2), "t": round(s["t_gross"], 2), "cost": round(s["cost_bps"], 2),
         "net": round(s["net_bps"], 2), "sh_g": round(s["sharpe_gross"], 2), "sh_n": round(s["sharpe_net"], 2),
         "late_share": round(late, 4), "yrs_pos": int((r.by_year["gross_bps"] > 0).sum())}
    if "moc_late" in r.trades.columns and late > 0:
        tl = r.trades.filter(pl.col("moc_late"))
        d["late_gross"] = round(float(tl["gross"].mean() * 1e4), 2)
    print(json.dumps(d), flush=True)
    with open(OUT / "rows.jsonl", "a", encoding="utf-8") as fh:
        fh.write(json.dumps(d) + "\n")
    r.trades.write_parquet(OUT / f"{key}_{ce}_{cm}.parquet")


books = {"C1": lambda: L.overextension(tot=2.0), "C2": lambda: L.overextension(tot=2.0, min_sd=0.018),
         "C3": lambda: L.gap_fade(z=3.0), "eod1545": lambda: eod.eod_signal(zmin=0.5, at="15:45")}
t0 = time.time()
for k in which:
    if k in books:
        cms = (("bar", BAR),) if k == "eod1545" else (("bar", BAR), ("quote", QUOTE))
        for ce in ("moc", "auto"):
            for lab, cm in cms:
                r = E.run(books[k](), E.Spec(exit="close", hedge="SPY", cost=cm, close_exit=ce), "is", k, p=p)
                row(r, k, ce, lab)
        print(k, "done", round(time.time() - t0), flush=True)
    if k == "I3":
        old = pl.read_parquet(R.ROOT / "i3_jc_close.parquet")
        ev = old.select("id", "security_id", "ts", "side", "cell")
        specs = [ME.MSpec(delay=1.0, width=3, exit="close", cost=QUOTE, close_exit=ce) for ce in ("moc", "auto")]
        res = ME.run_many(ev, specs, "is", ["I3 all J-C", "I3 all J-C"], p=p)
        for r, ce in zip(res, ("moc", "auto")):
            row(r, "I3_all", ce, "quote")
            sub = ME.subset(r, pl.col("cell") == "confirmed", "I3 confirmed")
            row(sub, "I3_confirmed", ce, "quote")
        print("I3 done", round(time.time() - t0), flush=True)
