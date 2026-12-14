import json, polars as pl
from veyra.research.intraday import ph_news as N
from veyra.research.intraday.alphas import r2_edgar as X
cx = X.Ctx()
ev = N.n1_events(cx)
old = pl.read_parquet(X.OUT / "i11_events.parquet")
print("events equal to cached i11_events:", ev.equals(old), ev.height, old.height)
r = N.n1("is", cx=cx, ev=ev)
ref = {x["name"]: x for f in ("i11_on", "i11_on_k") for x in json.load(open(X.OUT / f"{f}.json")) if not (f == "i11_on" and not x["name"].endswith("+0"))}
for k, v in r.items():
    s = N.stats(v); f = ref.get(k, {})
    print(f"{k:32s} n {s['n']} vs {f.get('n')} gross {s['gross_bps']:.4f} vs {f.get('gross', float('nan')):.4f} t {s['t']:.3f} vs {f.get('t', float('nan')):.3f} net {s['net_bps']:.3f}", flush=True)
r = N.n2("is", cx=cx, ev=ev)
ref = {x["name"]: x for x in json.load(open(X.OUT / "insess_1.json"))}
for k, v in r.items():
    s = N.stats(v); f = ref.get(k, {})
    print(f"{k:32s} n {s['n']} vs {f.get('n')} gross {s['gross_bps']:.4f} vs {f.get('gross', float('nan')):.4f} t {s['t']:.3f} vs {f.get('t', float('nan')):.3f} net {s['net_bps']:.3f} vs {f.get('net', float('nan')):.3f}", flush=True)
