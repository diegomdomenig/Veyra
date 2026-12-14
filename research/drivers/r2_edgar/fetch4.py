import json, logging
import polars as pl
from veyra.sec import r2_overnight as R
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
logging.getLogger("httpx").setLevel(logging.WARNING)
tot = {}
prio = json.load(open(R.OUT / "prio_8k.json"))
tot["8k_prio"] = R.download("8k", accns=prio, workers=8)
json.dump(tot, open(R.OUT / "fetch_stats_8k.json", "w"))
tg = R.offering_targets().filter(R.overnight(pl.col("accepted")) & ~pl.col("note_program")).unique("accn")
a2 = tg.sort(pl.col("accepted").dt.year() > 2019, "accepted")["accn"].to_list()
tot["offer2"] = R.download("offer", accns=a2, workers=8)
json.dump(tot, open(R.OUT / "fetch_stats_8k.json", "w"))
print(tot)
