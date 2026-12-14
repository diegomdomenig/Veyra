exec(open("s_spy.py").read().split("q = lambda")[0])
sd = sd.with_columns((pl.col("rod").abs() / (pl.col("vix") / 100 / np.sqrt(252))).alias("rodz"),
                     (pl.col("rod").abs().shift(1).rolling_quantile(0.8, window_size=250, min_samples=120)).alias("q80_past"))
for k in (0.75, 1.0, 1.5):
    go(f"rodz_vix_ge{k}", pl.col("rodz") >= k)
go("absrod_ge1pct", pl.col("rod").abs() >= 0.01)
go("absrod_ge_past250_q80", pl.col("rod").abs() >= pl.col("q80_past"))
print(sd.select((pl.col("rodz") >= 1).mean(), (pl.col("rod").abs() >= .01).mean()))
# MIM on large days, by year counts
d = sd.filter(pl.col("rodz") >= 1)
print(d.group_by("year").agg(pl.len(), (pl.col("rod").sign()*pl.col("r_exec")).mean().mul(1e4).alias("g")).sort("year"))
