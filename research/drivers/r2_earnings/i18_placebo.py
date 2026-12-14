import pickle
import polars as pl, numpy as np
from veyra.research.intraday.alphas import r2_earnings as R, auction as A
v = A.View()
src = pl.read_parquet(R.ROOT / "driver_sources.parquet").with_columns(pl.lit("unclear").alias("driver"))
peers = pickle.loads((R.ROOT / "peers.pkl").read_bytes())
tr = pl.read_parquet(R.ROOT / "i18_trades.parquet").filter(pl.col("kind") == "untyped")
r = R.evaluate_set(v, tr, "untyped", "x", {}, log=False)
print(r); print(r.by_year)
print(R.liq_table(r))
# placebo: random member peers (same count per source), same sign rule
rng = np.random.default_rng(0)
fake = {}
for g, segs in peers.items():
    out = []
    for r0, r1, m in segs:
        mem = np.flatnonzero(v.member[min(r0, len(v.dates) - 1)])
        out.append((r0, r1, {a: list(rng.choice(mem, size=len(b), replace=False)) for a, b in m.items()}))
    fake[g] = out
pt = R.readthrough_trades(v, src, fake).filter(pl.col("kind") == "untyped")
rp = R.evaluate_set(v, pt, "placebo random peers", "x", {}, log=False)
print(rp); print(rp.by_year)
# split by side and by graph
for s in (-1, 1):
    print("side", s, R.evaluate_set(v, tr.filter(pl.col("side") == s), f"side {s}", "x", {}, log=False))
for g in ("txt10", "comp"):
    print(g, R.evaluate_set(v, tr.filter(pl.col("graph") == g), g, "x", {}, log=False))
# peers with an active own gap vs none
print("peer gap 0 (no pre-market trade)", R.evaluate_set(v, tr.filter(pl.col("g_peer") == 0), "gp0", "x", {}, log=False))
print("peer gap nonzero", R.evaluate_set(v, tr.filter(pl.col("g_peer") != 0), "gp!=0", "x", {}, log=False))
# net side per day: is the book directional?
d = tr.group_by("session").agg(pl.col("side").sum().alias("net"), pl.len().alias("n"))
print(d.select((pl.col("net").abs() / pl.col("n")).mean()))
