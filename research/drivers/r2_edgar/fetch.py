import json, logging, time
from veyra import config
from veyra.sec import r2_overnight as R
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
man = config.RAW_DIR / "sec" / "eightk" / "manifest.jsonl"
while sum(1 for _ in open(man, encoding="utf-8")) < 24160:
    time.sleep(20)
logging.info("other download finished; starting")
tot = {}
for kind in ("nt", "offer"):
    tot[kind] = R.download(kind)
prio = json.load(open(R.OUT / "prio_8k.json"))
tot["8k_prio"] = R.download("8k", accns=prio)
json.dump(tot, open(R.OUT / "fetch_stats.json", "w"))
print(tot)
