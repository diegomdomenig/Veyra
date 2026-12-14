import polars as pl
from veyra.research.intraday.alphas import r2_edgar as X
cx = X.Ctx()
ev = X.insider_buys()
ev = cx.place(ev)
ev = ev.with_columns(X.second_insider(ev), X.drop_z(cx, ev))
ev.write_parquet(X.OUT / "i11_events.parquet")
e = ev.filter(pl.col("member") & (pl.col("ts").dt.year().is_between(2012, 2019)))
print(e.group_by("kind").agg(pl.len(), pl.col("second").sum(), pl.col("first2y").sum(), (pl.col("drop_z") < -2).sum(), pl.col("cxo").sum()))
