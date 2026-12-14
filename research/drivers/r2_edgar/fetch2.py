import json, logging
import polars as pl
from veyra.sec import r2_overnight as R
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
logging.getLogger("httpx").setLevel(logging.WARNING)
tg = R.offering_targets().filter(R.overnight(pl.col("accepted")) & ~pl.col("note_program"))
tg = tg.sort(pl.col("accepted").dt.year() > 2019, "accepted")
acc = tg["accn"].unique(maintain_order=True).to_list()
print("overnight offerings", len(acc))
tot = {"nt": R.download("nt")}
tot["offer"] = R.download("offer", accns=acc)
prio = json.load(open(R.OUT / "prio_8k.json"))
tot["8k_prio"] = R.download("8k", accns=prio)
json.dump(tot, open(R.OUT / "fetch_stats.json", "w"))
print(tot)
