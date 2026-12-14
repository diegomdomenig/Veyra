import logging
import polars as pl
from veyra.news import jev, jev_aliases
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
logging.getLogger("urllib3").setLevel(logging.WARNING)
uni = list(jev_aliases.load())
print("start", jev.key_status(), flush=True)
spent0 = jev.key_status()["usage"]
for y in range(2012, 2022):
    nt = (pl.scan_parquet(jev.BZ / "news_tickers.parquet")
          .filter(pl.col("security_id").is_in(uni) & (pl.col("n_tickers") <= 2)
                  & (pl.col("published").dt.year() == y))
          .select("id", "security_id").unique().collect())
    u = jev.units(nt["id"].unique().to_list()).join(nt, on=["id", "security_id"], how="semi").sort("published")
    used = jev.key_status()["usage"] - spent0
    left = 40.0 - used
    print(f"{y}: {u.height} units, ${used:.2f} used so far", flush=True)
    if left <= 0:
        print("budget reached"); break
    jev.run(u, named=False, budget=left, workers=12, chunk=2000)
print("done", jev.key_status(), "cached", jev.cached(False).height, flush=True)
