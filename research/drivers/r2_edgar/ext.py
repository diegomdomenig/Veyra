import json, time
import polars as pl
from veyra.research.intraday.alphas import r2_edgar as R
t0 = time.time()
cx = R.Ctx()
out = {}
i11 = pl.read_parquet(R.OUT / "i11_events.parquet")
i11 = i11.filter(pl.col("session") <= R.IS_END)
on = cx.one_per_company(i11.filter(pl.col("kind") == R.OVERNIGHT))
out["i11"] = R.ext_move(cx, on); print("i11", out["i11"], time.time() - t0, flush=True)
out["i11_first2y"] = R.ext_move(cx, on.filter(pl.col("first2y"))); print(out["i11_first2y"], flush=True)
i12 = pl.read_parquet(R.OUT / "i12_events.parquet").filter(pl.col("session") <= R.IS_END)
o = cx.one_per_company(i12.filter((pl.col("rung") == "orig") & (pl.col("kind") == R.OVERNIGHT)))
out["i12_orig"] = R.ext_move(cx, o); print("i12", out["i12_orig"], flush=True)
i10 = pl.read_parquet(R.OUT / "i10_events.parquet").filter(pl.col("session") <= R.IS_END)
out["i10"] = R.ext_move(cx, i10.filter(pl.col("side") != 0)); print("i10", out["i10"], flush=True)
i13 = pl.read_parquet(R.OUT / "i13_events.parquet").filter(pl.col("session") <= R.IS_END)
out["i13_atm"] = R.ext_move(cx, i13.filter(pl.col("atm")).with_columns(side=pl.lit(-1))); print("atm", out["i13_atm"], flush=True)
out["i13_all"] = R.ext_move(cx, i13.with_columns(side=pl.lit(-1))); print("i13", out["i13_all"], flush=True)
json.dump(out, open(R.OUT / "ext_move.json", "w"), indent=1)
print("done", time.time() - t0)
