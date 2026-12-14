import pickle, numpy as np, polars as pl
d = pickle.load(open("bt_j4.pkl", "rb"))
t = d["j4_lag_1000_1130_xclose"]["trades"]
def st(x, lab):
    g = x.group_by("session").agg(pl.col("gross").mean().alias("m"), pl.col("gross").sum().alias("s"), pl.col("net").sum().alias("ns"))
    m = g["m"].to_numpy(); 
    print(f"{lab}: n {x.height}, days {g.height}, gross {x['gross'].mean()*1e4:.2f} bp, net {x['net'].mean()*1e4:.2f}, t {m.mean()/m.std()*np.sqrt(m.size):.2f}")
st(t, "all")
f = t.sort("bucket").group_by("session", "security_id").first()
st(f, "first trigger per stock-day")
# days with many triggers (market-wide ETF shocks) vs few
nd = t.group_by("session").len()
t2 = t.join(nd, on="session")
for lo, hi in ((0, 5), (5, 20), (20, 60), (60, 10**6)):
    st(t2.filter((pl.col("len") >= lo) & (pl.col("len") < hi)), f"days with {lo}-{hi} triggers")
st(t.filter(pl.col("side") > 0), "buys"); st(t.filter(pl.col("side") < 0), "sells")
