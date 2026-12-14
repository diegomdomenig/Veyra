import pickle
from common import *
out = pickle.load(open("cache/final_runs.pkl", "rb"))
side = pl.read_parquet(CACHE / "side.parquet").select("session", "security_id")
ev = liq.load("moves", CACHE).select("session", "security_id", "liq_rank").unique(["session", "security_id"])
gp = liq.load("gaps", CACHE).select("session", "security_id", "liq_rank").unique(["session", "security_id"])
lr = pl.concat([ev, gp]).unique(["session", "security_id"])
for name, (s, by, tr) in out.items():
    print(f"\n### {name}")
    print({k: (round(v, 3) if isinstance(v, float) else v) for k, v in s.items() if k not in ("spec", "name")})
    print(by.select("year", "n", pl.col("gross_bps").round(1), pl.col("net_bps").round(1)).to_dicts())
    t = tr.join(lr, on=["session", "security_id"], how="left").with_columns(liq.liq_group().alias("liq"))
    print(t.group_by("liq").agg(pl.len(), (pl.col("gross").mean() * 1e4).round(1).alias("gross"), (pl.col("net").mean() * 1e4).round(1).alias("net")).sort("liq").to_dicts())
    pdd = t.group_by("session").len()["len"]
    print("trades/day on active days: median", pdd.median(), "p95", pdd.quantile(0.95), "max", pdd.max(), "active days", pdd.len())
    print("long/short:", t.group_by("side").agg(pl.len(), (pl.col("gross").mean() * 1e4).round(1)).to_dicts())
runs = pl.read_parquet("C:/Users/diego/Documents/Dev/Veyra/data/research/intraday/runs.parquet").filter(pl.col("family") == "liq")
print("\nlogged liq trials:", runs.height)
print(runs.group_by("idea").len().sort("len", descending=True))
