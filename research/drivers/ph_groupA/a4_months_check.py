import polars as pl
from veyra.research import ph
from veyra.research.intraday.alphas import r2_auction_orders as O
phr = ph.cache_root(O.ROOT, "ph")
months = sorted(p.name for p in (phr / "months").glob("*.parquet"))
print(len(months), months[0], months[-1])
k = ["security_id", "session_date"]
tot = bad = 0
for m in [f"2019-{i:02d}.parquet" for i in range(7, 13)]:
    a = pl.read_parquet(phr / "months" / m); b = pl.read_parquet(O.ROOT / "months" / m)
    j = a.join(b, on=k, suffix="_is")
    cols = [c for c in a.columns if c not in k]
    for c in cols:
        x, y = j[c], j[c + "_is"]
        neq = ~((x == y).fill_null(False) | (x.is_null() & y.is_null()) | (x.is_nan().fill_null(False) & y.is_nan().fill_null(False)))
        bad += int(neq.sum()); tot += j.height
    print(m, a.height, b.height, "joined", j.height)
print("cells compared", tot, "mismatches", bad)
import json; print(json.loads((phr / "meta.json").read_text()))
