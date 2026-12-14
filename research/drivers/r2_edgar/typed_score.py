import logging, sys, polars as pl
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
from veyra.research.intraday.alphas import r2_edgar as X
f = sys.argv[1]; budget = float(sys.argv[2])
u = pl.read_parquet(X.OUT / f)
s = X.jev_custom(u.select("id", "security_id", "published", "text"), X.TYPED_QUESTIONS, "typed", budget=budget)
print(s.height, round(s["cost"].sum(), 4)); print(s["event"].value_counts().sort("count", descending=True))
