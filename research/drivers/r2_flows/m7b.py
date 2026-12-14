import sys, numpy as np, polars as pl
from scipy.stats import spearmanr
sys.stdout.reconfigure(encoding="utf-8")
OUT = "C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/r2_flows/"
t = pl.read_parquet(OUT + "m7_table.parquet").filter(pl.col("event").dt.year().is_between(2012, 2019))
print(t.height, t["event"].n_unique())
print(t.select(pl.col("ds").is_finite().mean().alias("has"), pl.col("new_count").mean().alias("new"), (pl.col("ds").abs()<0.05).mean().alias("lt5"), pl.col("ds").median().alias("med"), (pl.col("ds")<0).mean().alias("neg"), (pl.col("ds")>0).mean().alias("pos"), (pl.col("ds")==0).mean().alias("zero")))
print(t.filter(pl.col("ds").is_finite()).select([pl.col("ds").quantile(q).alias(str(q)) for q in (0.01,0.1,0.25,0.5,0.75,0.9,0.99)]))
u = t.filter(pl.col("ds").is_finite() & (pl.col("ds").abs() < 0.05) & pl.col("abn_cav").is_finite() & pl.col("score").is_finite())
for nm, f in [("|score|", pl.col("score").abs()), ("|ds|", pl.col("ds").abs())]:
    per = []
    for ev, g in u.with_columns(f.alias("x")).group_by("event"):
        per.append(spearmanr(g["x"], g["abn_cav"]).statistic)
    per = np.array(per)
    print(nm, "abn_cav: mean per-event rank corr %.4f t %.2f n %d" % (per.mean(), per.mean()/per.std(ddof=1)*np.sqrt(len(per)), len(per)))
    per = []
    for ev, g in u.with_columns(f.alias("x")).filter(pl.col("dev").is_finite()).group_by("event"):
        per.append(spearmanr(g["x"], g["dev"].abs()).statistic)
    per = np.array(per); print(nm, "|dev|: %.4f t %.2f" % (per.mean(), per.mean()/per.std(ddof=1)*np.sqrt(len(per))))
per = []
for ev, g in u.filter(pl.col("dev").is_finite()).group_by("event"):
    per.append(spearmanr(g["score"], g["dev"]).statistic)
per = np.array(per); print("signed score vs dev: %.4f t %.2f" % (per.mean(), per.mean()/per.std(ddof=1)*np.sqrt(len(per))))
# deciles of |score|
u2 = u.with_columns(pl.col("score").abs().rank().over("event").truediv(pl.len().over("event")).mul(10).ceil().clip(1,10).alias("dec"))
print(u2.group_by("dec").agg(pl.len(), pl.col("abn_cav").mean(), pl.col("abn_cav").median().alias("med"), (pl.col("dev")*1e4*pl.col("score").sign()).mean().alias("signed_dev_bp")).sort("dec"))
# placebo: same scores against the previous non-quad third Friday (opex one month earlier)?
