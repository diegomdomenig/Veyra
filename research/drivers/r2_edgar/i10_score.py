import logging, polars as pl
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
from veyra.news import jev
from veyra.research.intraday.alphas import r2_edgar as X
print(jev.key_status())
u = X.nt_units()
u.write_parquet(X.OUT / "nt_units.parquet")
print(u.height, u["text"].str.len_chars().describe())
print(u["text"][5][:600])
s = X.jev_custom(u.select("id", "security_id", "published", "text"), X.NT_QUESTIONS, "nt", budget=0.3)
print(s.height, s["cost"].sum(), s["reason"].value_counts())
print(jev.key_status())
