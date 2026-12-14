"""Check: the archived C2'/C1' rows were run before close_exit='auto'; with 'moc' the ported code gives them exactly."""
import json, sys, pickle
import polars as pl
from veyra.research import panel as P
from veyra.research.intraday import events as E, ph_other_books as B
from veyra.research.intraday.alphas import r2_sharpen as R
p = P.cached()
spec = E.Spec(exit="close", cost=B.quote(), close_exit="moc")
for k in sys.argv[1].split(","):
    sd = 0.018 if k == "C2'" else None
    r = E.run(R.overextension_r2(2.0, sd, "jev_wide", True, window="is"), spec, "is", k + " moc", p=p)
    print(json.dumps(B.row(r)), flush=True)
    if k == "C1'":
        old = pickle.load(open(R.ROOT / "i4_e2e.pkl", "rb"))["C1 Jev no-news (a2) + no 8-K, close, quote costs"][2]
        key = ["session", "bucket", "security_id"]
        j = old.join(r.trades, on=key, how="full", suffix="_n")
        print("old", old.height, "new", r.trades.height, "unmatched", j.filter(pl.col("gross").is_null() | pl.col("gross_n").is_null()).height,
              "max |dgross|", (j["gross"] - j["gross_n"]).abs().max(), "max |dcost|", (j["cost"] - j["cost_n"]).abs().max(), flush=True)
