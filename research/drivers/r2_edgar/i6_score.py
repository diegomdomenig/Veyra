import logging, sys, polars as pl
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
from veyra.news import jev
from veyra.research.intraday.alphas import r2_edgar as X
budget = float(sys.argv[1])
print("key before", jev.key_status())
u = X.eightk_units()
u.select("id", "security_id", "has_ex99").write_parquet(X.OUT / "i6_units_meta.parquet")
done = jev.cached(source="8k_overnight")
print("units", u.height, "cached", done.height, "mean chars", u["text"].str.len_chars().mean())
s = jev.run(u.select("id", "security_id", "published", "text"), budget=budget, source="8k_overnight")
print("scored", s.height, "total cost", s["cost"].sum())
print("key after", jev.key_status())
