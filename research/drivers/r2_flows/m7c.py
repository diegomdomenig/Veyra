import sys, json, numpy as np, polars as pl
from scipy.stats import spearmanr
sys.stdout.reconfigure(encoding="utf-8")
from veyra.research.intraday import costs as C
from veyra.research.intraday.alphas import auction as A, r2_flows as R
OUT = "C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/r2_flows/"
v = A.View()
t = pl.read_parquet(OUT + "m7_table.parquet").filter(pl.col("event").dt.year().is_between(2012, 2019))
# ---- placebo first stage: the same scores against abnormal auction volume on other days
ca_vol = np.asarray(v.ad.ca_vol, dtype=np.float64)
with np.errstate(invalid="ignore", divide="ignore"):
    lca = np.log(np.where(ca_vol > 0, ca_vol, np.nan))
def abn(e, cols):
    base = np.nanmedian(lca[e-21:e], axis=0); ab = lca[e] - base
    return ab[cols] - np.nanmedian(ab[cols])
u = t.filter(pl.col("ds").is_finite() & (pl.col("ds").abs() < 0.05) & pl.col("score").is_finite())
for lab, off in [("event", 0), ("event-1", -1), ("event+1", 1), ("opex-1m (~-20)", -20), ("opex+1m (~+20)", 20), ("event-5 (decision day)", -5)]:
    per = []
    for ev, g in u.group_by("r_e"):
        e = ev[0] + off
        a = abn(e, g["col"].to_numpy())
        ok = np.isfinite(a)
        per.append(spearmanr(np.abs(g["score"].to_numpy()[ok]), a[ok]).statistic)
    per = np.array(per)
    print(f"placebo {lab}: corr {per.mean():.4f} t {per.mean()/per.std(ddof=1)*np.sqrt(len(per)):.2f}")
