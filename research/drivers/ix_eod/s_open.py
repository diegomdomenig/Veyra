from ana import *
o = pl.read_parquet(f"{OUT}/open_slot.parquet").sort("col", "session")
o = o.with_columns(pl.col("r0").shift(1).rolling_mean(40, min_samples=20).over("col").alias("mu40"),
                   (pl.col("r0") > 0).cast(pl.Float64).shift(1).rolling_mean(40, min_samples=20).over("col").alias("pos40"),
                   pl.col("r0").shift(1).rolling_mean(5, min_samples=3).over("col").alias("mu5"))
o = o.filter(pl.col("session").dt.year() >= 2012).filter(pl.col("mu40").is_finite() & pl.col("r_exec").is_finite())
o = o.with_columns((pl.col("mu40").rank() / pl.len()).over("session").alias("rk"))
sess = np.unique(o["session"].to_numpy())
def ev(name, m, cm_auc=1e-4):
    t = (o.filter(m).with_columns(pl.col("mu40").sign().alias("side"))
         .with_columns((pl.col("side") * pl.col("r_exec")).alias("gross"), (pl.col("cost_x") + cm_auc).alias("cost"))
         .with_columns((pl.col("gross") - pl.col("cost")).alias("net")))
    r = E.summarise(name, E.Spec(exit=1, entry="open"), t, sess, 0)
    E.log_run(r, "eod", "open_slot_seasonality", {"name": name, "entry": "open auction", "exit": "10:00-10:05 VWAP"})
    print(row(r)); print("   ", years(r)); print("   ", liq(r)); return r
tails = (pl.col("rk") >= .95) | (pl.col("rk") <= .05)
cons = (pl.col("mu40").sign() * (pl.col("pos40") - .5)) >= .2
m5 = (pl.col("mu40").sign() * pl.col("mu5")) > 0
ev("open_tails5", tails)
ev("open_tails5_cons20", tails & cons)
ev("open_tails5_cons20_mu5", tails & cons & m5)
ev("open_tails5_cons20_L012", tails & cons & (pl.col("liq") <= 2))
