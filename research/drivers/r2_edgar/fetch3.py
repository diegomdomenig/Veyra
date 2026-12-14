import json, logging
import polars as pl
from veyra.sec import r2_overnight as R
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
logging.getLogger("httpx").setLevel(logging.WARNING)
tg = R.offering_targets().filter(R.overnight(pl.col("accepted")) & ~pl.col("note_program")).unique("accn")
a1 = tg.filter((pl.col("form") != "424B2") & (pl.col("accepted").dt.year() <= 2019)).sort("accepted")["accn"].to_list()
a2 = tg.filter(~pl.col("accn").is_in(a1)).sort(pl.col("accepted").dt.year() > 2019, "accepted")["accn"].to_list()
tot = {"offer1": R.download("offer", accns=a1)}
prio = json.load(open(R.OUT / "prio_8k.json"))
tot["8k_prio"] = R.download("8k", accns=prio)
json.dump(tot, open(R.OUT / "fetch_stats.json", "w"))
tot["offer2"] = R.download("offer", accns=a2)
json.dump(tot, open(R.OUT / "fetch_stats.json", "w"))
tot["8k_rest"] = R.download("8k")
json.dump(tot, open(R.OUT / "fetch_stats.json", "w"))
print(tot)
