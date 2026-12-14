import polars as pl
from veyra.sec import eightk as EK
from veyra.research.intraday.alphas import r2_edgar as X
u = EK.units((2012, 2019))
keep = [X.typed_prefilter(t, i) for t, i in zip(u["text"].to_list(), u["items"].to_list())]
u = u.filter(pl.Series(keep)).with_columns(pl.lit("insession").alias("src"))
u.write_parquet(X.OUT / "typed_units_insession.parquet")
print(u.height)
