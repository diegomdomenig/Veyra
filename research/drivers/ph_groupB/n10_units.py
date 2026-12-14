"""N10 PH: build the overnight typed units (PH members), then score a 40-unit sample to price
the run. Never prints the key."""
import logging, sys
import polars as pl
from veyra.research import ph
from veyra.research.intraday import ph_news as N
from veyra.research.intraday.alphas import r2_edgar as X
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
logging.getLogger("httpx").setLevel(logging.WARNING)
cx = X.Ctx(window="ph", allow_ph=True)
d = N.n10_inputs("ph", cx=cx, build=True)
print({k: v.height for k, v in d.items()})
print("overnight typed units by year", d["on"]["published"].dt.year().value_counts().sort("published").to_dicts())
u = N.n10_units_to_score("ph")
print("to score", u.height, "chars mean", u["text"].str.len_chars().mean())
if len(sys.argv) > 1 and sys.argv[1] == "sample":
    s = N.n10_score(budget=0.05, limit=40)
    c = float(s["cost"].sum()); n = s.height
    print(f"sample: {n} scored, ${c:.4f}, ${c / max(n, 1):.6f}/unit -> est ${c / max(n, 1) * u.height:.3f} for {u.height}")
