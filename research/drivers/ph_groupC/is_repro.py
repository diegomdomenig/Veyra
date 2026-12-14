"""In-sample reproduction of the group-C books with the ported code (nothing logged)."""
import json, pickle, sys, time, logging
from pathlib import Path
import polars as pl
from veyra.research import panel as P
from veyra.research.intraday import ph_other_books as B

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(name)s %(message)s")
OUT = Path(__file__).parent
which = sys.argv[1]
t0 = time.time()
res = {}
if which == "liq":
    p = P.cached()
    for k in sys.argv[2].split(","):
        r = B.liq_fades("is", p=p, books=(k,))[k]
        res[k] = r
        print(json.dumps(B.row(r)), flush=True)
elif which == "spy":
    res["A6"] = B.spy_momentum("is")
    print(json.dumps(B.row(res["A6"])), flush=True)
    res["A7"] = B.close_seasonality("is")
    print(json.dumps(B.row(res["A7"])), flush=True)
elif which == "jc":
    r, c, t = B.jc_books("is")
    res["all"], res["confirmed"] = r, c
    t.write_parquet(OUT / "is_jc_close.parquet")
    print(json.dumps(B.row(r)), flush=True)
    print(json.dumps(B.row(c)), flush=True)
elif which == "n6":
    res["N6"] = B.earnings_open("is")
    print(json.dumps(B.row(res["N6"])), flush=True)
for k, r in res.items():
    print(k, {y: {a: round(b, 2) if isinstance(b, float) else b for a, b in v.items()} for y, v in B.by_year(r).items()}, flush=True)
    r.trades.write_parquet(OUT / f"is_{which}_{k.replace(chr(39), 'p')}.parquet")
pickle.dump({k: (B.row(r), B.by_year(r)) for k, r in res.items()}, open(OUT / f"is_{which}_{sys.argv[2] if len(sys.argv) > 2 else ''}.pkl".replace(",", "_").replace(chr(39), "p"), "wb"))
print("done", round(time.time() - t0), "s", flush=True)
