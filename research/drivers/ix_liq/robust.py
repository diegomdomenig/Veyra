from common import *
import sys
ev, PC, PV = load_moves(paths=True)
etf = {}
for y in range(2012, 2020):
    z = np.load(CACHE / f"etf_{y}.npz")
    for kk in ("close", "vwap", "dates"):
        etf.setdefault(kk, []).append(z[kk])
    etf["tickers"] = list(z["tickers"])
etf = {k: (np.concatenate(v) if k != "tickers" else v) for k, v in etf.items()}
R = ev.filter((pl.col("rec") | pl.col("cal")) & NONEWS)
c = pl.col
C1 = (c("tot_s") >= 2) & (c("ret1_zs") > 0) & (c("ret5_zs") > 0)
sub = liq.first_per_session(R.filter(C1))
print("n", sub.height)
# sensitivity grid
rows = []
for t in (1.5, 2, 2.5, 3):
    for lab, f in (("ret1>0&ret5>0", (c("ret1_zs") > 0) & (c("ret5_zs") > 0)), ("ret1>0.5&ret5>0.5", (c("ret1_zs") > 0.5) & (c("ret5_zs") > 0.5)), ("none", pl.lit(True))):
        s2 = liq.first_per_session(R.filter((c("tot_s") >= t) & f))
        rows.append({"tot>=": t, "cond": lab, **stats(s2, ("g_h6", "g_h12", "g_close", "g_next_open"))})
        liq.evaluate(s2, SESS, f"C1 grid tot>={t} {lab}", "g_close", "c_close", idea="C1 sensitivity grid", params={"tot": t, "cond": lab})
show(rows)
r = liq.evaluate(sub, SESS, "C1 overextended no-news fade, close", "g_close", "c_close", idea="C1")
print(r); print("top5", r.summary["top5pct_days_share"], "capped", r.summary["capped_share"], "hit", r.summary["hit_rate"])
print(r.by_year)
print(liq.group_table(r, liq.liq_group(), "liq"))
print(liq.group_table(r, (pl.col("bucket") // 12), "hour_block"))
# winsorised / median
g = sub["g_close"].drop_nulls().to_numpy() * 1e4
print("median", np.median(g), "wins 1%", np.clip(g, *np.percentile(g, [1, 99])).mean())
# drop the top 10 days
d = r.daily.sort("gross", descending=True)
print("mean daily gross excl. top 10 days (bp per trade)", d[10:]["gross"].sum() / d[10:]["n"].sum() * 1e4)
print(d.head(10))
# long vs short
print(sub.group_by("side").agg(pl.len(), (pl.col("g_close").mean() * 1e4).alias("g_close"), (pl.col("g_h12").mean() * 1e4).alias("g_h12")))
# sector hedge at the close: replace SPY leg by beta * sector ETF leg
di = np.searchsorted(etf["dates"], sub["session"].to_numpy().astype("datetime64[D]"))
ke = sub["bucket"].to_numpy().astype(int) + 1
tick = etf["tickers"]
e = np.array([tick.index(t) for t in sub["sector"].to_list()])
early = np.isnan(etf["close"][di, 77, 0])
lastk = np.where(early, 41, 77)
spy = etf["close"][di, lastk, 0] / etf["vwap"][di, ke, 0] - 1
sec = etf["close"][di, lastk, e] / etf["vwap"][di, ke, e] - 1
side = sub["side"].to_numpy()
gs = sub["g_close"].to_numpy() + side * (spy - sub["sec_beta"].to_numpy() * sec)
print("sector-hedged close gross bp", np.nanmean(gs) * 1e4, "unhedged", np.nanmean(sub["g_close"].to_numpy() + side * spy) * 1e4)
