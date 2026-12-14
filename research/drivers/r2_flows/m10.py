import sys, json, numpy as np, polars as pl
sys.stdout.reconfigure(encoding="utf-8")
from veyra.research.intraday.alphas import r2_flows as R
OUT = "C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/r2_flows/"
U = ["IWM", "GDX", "XBI", "SMH", "XLF", "XLE", "XOP", "KRE", "QQQ", "XLK"]
d = pl.read_parquet(OUT + "etf_days.parquet").filter(~pl.col("early")).sort("ticker", "session")
g = R.gearing(d["session"])
spy = d.filter(pl.col("ticker") == "SPY").select("session", (pl.col("c1530") / pl.col("prev_ca") - 1).alias("spy_rod"), (pl.col("ca") / pl.col("prev_ca") - 1).alias("spy_cc"))
x = d.filter(pl.col("ticker").is_in(U)).join(g, on=["session", "ticker"], how="left").join(spy, on="session")
x = x.with_columns((pl.col("c1530") / pl.col("prev_ca") - 1).alias("rod"), (pl.col("ca") / pl.col("prev_ca") - 1).alias("cc"))
x = x.with_columns((pl.col("rod") - pl.col("spy_rod")).alias("resid"), (pl.col("cc") - pl.col("spy_cc")).alias("resid_cc"))
x = x.sort("ticker", "session").with_columns(
    pl.col("resid_cc").shift(1).rolling_std(60, min_samples=30).over("ticker").alias("sig"),
    (pl.col("rod") * pl.col("gearing")).alias("score"))
x = x.with_columns(pl.col("score").abs().shift(1).rolling_quantile(0.9, window_size=250, min_samples=120).over("ticker").alias("q90"),
                   pl.col("gearing").shift(1).rolling_quantile(1/3, window_size=250, min_samples=120).over("ticker").alias("g33"),
                   pl.col("gearing").shift(1).rolling_quantile(2/3, window_size=250, min_samples=120).over("ticker").alias("g67"))
x = x.filter(pl.col("session").dt.year().is_between(2012, 2019))
both = x.select(pl.all()).vstack(d.filter(pl.col("ticker") == "SPY").filter(pl.col("session").dt.year().is_between(2012, 2019)).join(g, on=["session", "ticker"], how="left").join(spy, on="session").with_columns([pl.lit(None, dtype=pl.Float64).alias(c) for c in ("rod","cc","resid","resid_cc","sig","score","q90","g33","g67")]).select(x.columns))
sess = x["session"].unique().sort().to_numpy()
rows = []
def ev(name, side, leg, params, hedge="SPY"):
    tl = R.etf_trades(both, side, leg, hedge=hedge)
    tl = tl.filter(pl.col("ticker") != "SPY")
    res = R.summarise(name, tl, sess, "M10", params, spec=R.E.Spec(exit="close", hedge=hedge, cost=R.QUOTE))
    r = R.table_row(res, name); r["by_year"] = R.by_year(res); rows.append(r); print(res); return res, tl
resid_ok = (pl.col("resid").abs() >= 1.5 * pl.col("sig")) & (pl.col("resid").sign() == pl.col("rod").sign())
top = pl.col("score").abs() >= pl.col("q90")
side = pl.when(top & resid_ok & (pl.col("ticker") != "SPY")).then(pl.col("rod").sign()).otherwise(0)
res, tl = ev("M10_top10_resid1.5_1530_close_hedged", side, "1530_close", {"rule": "top10 score, resid>=1.5sig"})
ev("M10_top10_resid1.5_1530_close_unhedged", side, "1530_close", {"rule": "same, unhedged"}, hedge=None)
ev("M10_top10_resid1.5_close_open_reverse_hedged", -side, "close_open", {"rule": "reverse overnight"})
# dose response: residual trigger alone, by gearing tercile (trailing per-ETF terciles)
side2 = pl.when(resid_ok & (pl.col("ticker") != "SPY")).then(pl.col("rod").sign()).otherwise(0)
for lab, cond in [("g_low", pl.col("gearing") < pl.col("g33")), ("g_mid", (pl.col("gearing") >= pl.col("g33")) & (pl.col("gearing") < pl.col("g67"))), ("g_high", pl.col("gearing") >= pl.col("g67"))]:
    ev(f"M10_resid1.5_{lab}_1530_close_hedged", pl.when(cond).then(side2).otherwise(0), "1530_close", {"rule": "resid>=1.5sig", "gearing_tercile": lab})
# cross-ETF tercile of gearing level (pooled): high-gearing ETFs vs low
print(x.group_by("ticker").agg(pl.col("gearing").median()).sort("gearing"))
tl2 = R.etf_trades(both, side2, "1530_close", hedge="SPY").filter(pl.col("ticker") != "SPY")
print(tl2.group_by("ticker").agg(pl.len(), (pl.col("gross").mean()*1e4).alias("g")).sort("g"))
json.dump(rows, open(OUT + "m10_rows.json", "w"), default=str, indent=1)
# overlap with SPY big-day momentum
_, tlh = res, tl
bd = spy.filter(pl.col("spy_rod").abs() >= 0.01).select("session", "spy_rod")
j = tlh.join(bd, on="session", how="left")
print("M10 trades on big-day-momentum days:", j["spy_rod"].is_not_null().mean(), " same direction:", j.filter(pl.col("spy_rod").is_not_null()).select((pl.col("side") == pl.col("spy_rod").sign()).mean()).item())
ex = j.filter(pl.col("spy_rod").is_null())
print("M10 hedged ex big days: n %d gross %.2f" % (ex.height, ex["gross"].mean()*1e4))
print(tlh.group_by("ticker").agg(pl.len(), (pl.col("gross").mean()*1e4).alias("g")).sort("g"))
