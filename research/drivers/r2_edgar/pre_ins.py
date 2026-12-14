import polars as pl
from veyra.research.intraday.alphas import r2_edgar as X
cx = X.Ctx()
i11 = cx.one_per_company(pl.read_parquet(X.OUT / "i11_events.parquet").filter(pl.col("member"))).filter(pl.col("kind") == X.INSESSION)
i12 = cx.one_per_company(pl.read_parquet(X.OUT / "i12_events.parquet")).filter(pl.col("kind") == X.INSESSION)
W = ((-63, -33), (-33, -3), (-3, 1), (-3, 0))
print("i11", X.pre_minutes(i11, W))
print("i12 orig", X.pre_minutes(i12.filter(pl.col("rung") == "orig"), W))
