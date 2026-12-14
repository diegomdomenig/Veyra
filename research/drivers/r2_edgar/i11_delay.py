import polars as pl
from veyra.research.intraday.alphas import r2_edgar as X
cx = X.Ctx()
ev = cx.one_per_company(pl.read_parquet(X.OUT / "i11_events.parquet").filter(pl.col("member")))
ins = ev.filter(pl.col("kind") == X.INSESSION).select("security_id", "ts", "side", "dv_rank")
for dl in (5, 15):
    r = X.run_to_close(ins, f"I11 all +{dl}min->close", "I11 in session", {"variant": "all", "delay": dl}, delay=dl, pre=())
    print(r, X.by_year(r), flush=True)
