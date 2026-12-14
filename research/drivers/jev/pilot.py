import logging
import polars as pl
from veyra.news import jev, jev_aliases
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
uni = list(jev_aliases.load())
nt = (pl.scan_parquet(jev.BZ / "news_tickers.parquet")
      .filter(pl.col("security_id").is_in(uni) & (pl.col("n_tickers") <= 2)
              & pl.col("published").dt.year().is_between(2012, 2019))
      .select("id", "security_id").unique().collect().sort("id", "security_id"))
s = nt.sample(5000, seed=11)
u = jev.units(s["id"].unique().to_list()).join(s, on=["id", "security_id"], how="semi").sort("id", "security_id")
print("units", u.height, "key", jev.key_status())
a = jev.run(u, named=False, budget=0.5, workers=8)
print("anon cached", a.height)
n = jev.run(u.head(1000), named=True, budget=0.1, workers=8)
print("named cached", n.height, "key", jev.key_status())
