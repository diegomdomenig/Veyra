from ana import *
base = load("close")
t = base.trades
t = t.with_columns(pl.col("spy_a").qcut([.2,.4,.6,.8], labels=["q1","q2","q3","q4","q5"]).alias("qa"),
                   pl.col("spy_rod").qcut([.2,.4,.6,.8], labels=["m1","m2","m3","m4","m5"]).alias("qm"))
print(t.group_by("qa","side").agg(pl.len(), (pl.col("gross").mean()*1e4).alias("g"), (pl.col("side")*pl.col("ret")).mean().mul(1e4).alias("sr"),
      (pl.col("side")*pl.col("hedge_ret")).mean().mul(1e4).alias("sh"), pl.col("spy_rod").mean().mul(1e4).alias("spyrod"), pl.col("sigma").mean()).sort("qa","side"))
print(t.group_by("qm","side").agg(pl.len(), (pl.col("gross").mean()*1e4).alias("g"), (pl.col("side")*pl.col("ret")).mean().mul(1e4).alias("sr"),
      (pl.col("side")*pl.col("hedge_ret")).mean().mul(1e4).alias("sh"), pl.col("hedge_ret").mean().mul(1e4).alias("spy_last"), pl.col("az").mean()).sort("qm","side"))
