import json
from veyra.research.intraday import ph_news as N
from veyra.research.intraday.alphas import r2_edgar as X
r = N.n10("is")
ref = {x["name"]: x for x in json.load(open(X.OUT / "i14.json"))}
for k, v in r.items():
    if k.startswith("_"): continue
    s = N.stats(v); f = ref[k]
    print(f"{k:60s} n {s['n']} vs {f['n']}  gross {s['gross_bps']:.6f} vs {f['gross']:.6f}  t {s['t']:.4f} vs {f['t']:.4f} net {s['net_bps']:.4f} vs {f['net']:.4f}")
