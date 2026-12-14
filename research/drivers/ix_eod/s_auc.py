from ana import *
a = pl.read_parquet(f"{OUT}/auction.parquet").with_columns(pl.col("session").dt.year().alias("year"))
print(a.select([pl.col(c).quantile(q).alias(f"{c}_{q}") for c in ["dev","share"] for q in (.01,.1,.5,.9,.99)]))
print("dev==0 share", (a["dev"].abs() < 1e-9).mean(), " close_vs_auction |.|>1bp share", (a["close_vs_auction"].abs() > 1e-4).mean())
a = a.with_columns((pl.col("r_on1") - pl.col("spy_on")).alias("ab_on"), (pl.col("dev") / pl.col("sigma")).alias("devz"))
a = a.filter(pl.col("ab_on").is_finite() & pl.col("dev").is_finite() & (pl.col("close_vs_auction").abs() < 1e-3))
# conditional mean of next overnight abnormal return by dev bins (bp)
edges = [-1, -.005, -.002, -.001, -.0003, .0003, .001, .002, .005, 1]
a = a.with_columns(pl.col("dev").cut(edges[1:-1]).alias("bin"))
print(a.group_by("bin").agg(pl.len(), (pl.col("dev").mean()*1e4).alias("dev_bp"), (pl.col("ab_on").mean()*1e4).alias("ab_on_bp"),
      (pl.col("ab_on").std()*1e4/pl.len().sqrt()).alias("se")).sort("dev_bp"))
# by share
a = a.with_columns(pl.col("share").qcut(5, labels=[f"s{i}" for i in range(5)]).alias("sb"))
big = pl.col("dev").abs() > .002
print(a.filter(big).group_by("sb").agg(pl.len(), (pl.col("share").mean()).alias("share"), (-(pl.col("dev").sign()) * pl.col("ab_on")).mean().mul(1e4).alias("fade_bp")).sort("sb"))
# fade trade log: side=-sign(dev) for |dev|>thr, entry at close (hypothetical), exit next open, net of SPY
sess = np.unique(a["session"].to_numpy())
for thr in (0.001, 0.002, 0.005):
    t = (a.filter(pl.col("dev").abs() > thr)
         .with_columns((-pl.col("dev").sign()).alias("side"))
         .with_columns((pl.col("side") * pl.col("ab_on")).alias("gross"), pl.lit(2e-4 + 0.2e-4).alias("cost"), pl.lit(False).alias("capped"))
         .with_columns((pl.col("gross") - pl.col("cost")).alias("net")))
    r = E.summarise(f"auction_fade_dev>{thr}", E.Spec(exit="next_open", hedge="SPY"), t, sess, 0)
    E.log_run(r, "eod", "auction_fade_hypothetical", {"thr": thr, "entry": "close (hypothetical)", "cost": "auction 1bp + open auction 1bp + fee"})
    print(row(r)); print("   ", years(r))
    print("   ", t.group_by("liq").agg(pl.len(), (pl.col("gross").mean()*1e4).alias("g")).sort("liq").rows())
    # how much of the deviation reverts
    print("    mean |dev| bp", t["dev"].abs().mean()*1e4, " reversal share", (t["gross"].mean() / t["dev"].abs().mean()))
