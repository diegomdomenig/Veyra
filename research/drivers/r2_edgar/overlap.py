# Overlap of the I11 books with the existing candidates (re-runs, not logged).
import json, numpy as np, polars as pl
from veyra.research.intraday.alphas import r2_edgar as X
from veyra.research.intraday.alphas import r2_sharpen as SH
cx = X.Ctx()
ev = cx.one_per_company(pl.read_parquet(X.OUT / "i11_events.parquet").filter(pl.col("member")))
r_on = X.eval_overnight(cx, cx.to_signal(ev.filter(pl.col("kind") == X.OVERNIGHT)), "I11 on", "x", log_run=False)
ins = ev.filter(pl.col("kind") == X.INSESSION).select("security_id", "ts", "side", "dv_rank")
r_in = X.run_to_close(ins, "I11 in", "x", log_run=False)
print(r_on); print(r_in)
ids = np.asarray(cx.ids)
def book(r):
    t = r.trades
    if "security_id" not in t.columns:
        t = t.with_columns(pl.Series("security_id", ids[t["col"].to_numpy()]))
    return t.with_columns(pl.col("session").cast(pl.Date), pl.col("side").cast(pl.Int8)).select("session", "security_id", "side", "gross")
books = SH.reference_books(cx.v)
out = {}
for nm, r in (("I11 overnight", r_on), ("I11 in session", r_in)):
    t = book(r)
    out[nm] = {k: SH.overlap(t, b) for k, b in books.items()}
    for k, v in out[nm].items(): print(nm, "|", k, v)
t1, t2 = book(r_on), book(r_in)
print("on vs in", SH.overlap(t1, t2))
json.dump(out, open(X.OUT / "overlap.json", "w"), indent=1)
