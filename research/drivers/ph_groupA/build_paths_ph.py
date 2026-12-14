import logging, sys, time
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s", stream=sys.stdout)
import polars as pl
from datetime import date
from veyra.research import ph
from veyra.research.intraday.alphas import r2_earnings as RE, news as NW
t = time.time()
root = ph.cache_root(RE.ROOT, "ph")
earn = NW.earnings_releases(date(2019, 12, 1), ph.PH_END).filter(pl.col("session") < ph.HARD_STOP)
out = RE.build_paths(ph.years("ph"), root, earn=earn)
print(root, out.height, out["session"].min(), out["session"].max(), time.time() - t, flush=True)
