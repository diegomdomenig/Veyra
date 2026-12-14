"""Opening gaps with no news (J8 no-news half): fade at 09:35 / 09:40, exit 10:30, h6, h12, close."""
from pathlib import Path
import numpy as np, polars as pl
from veyra.research.intraday.alphas import liq
pl.Config.set_tbl_rows(100); pl.Config.set_tbl_cols(30); pl.Config.set_tbl_width_chars(250)
CACHE = Path(__file__).parent / "cache"
ev, pc, pv = liq.load("gaps", CACHE, paths=True)
sess = liq.sessions(CACHE)
etf = {}
for y in range(2012, 2020):
    z = np.load(CACHE / f"etf_{y}.npz")
    for kk in ("close", "vwap", "dates"):
        etf.setdefault(kk, []).append(z[kk])
    etf["tickers"] = z["tickers"]
etf = {k: (np.concatenate(v) if k != "tickers" else v) for k, v in etf.items()}
hc, hv = liq.hedge_paths(ev, etf)
ke = ev["bucket"].to_numpy() + 1
side = ev["side"].to_numpy()
# exit at the VWAP of bucket 11 (10:25-10:30)
g1030 = np.full(ev.height, np.nan)
for k0 in (1, 2):
    m = ke == k0
    g, _ = liq.path_exit(pc[m], pv[m], side[m], hc[m], hv[m], 11 - k0)
    g1030[m] = g
ev = ev.with_columns(pl.Series("g_1030", g1030), pl.col("c_h12").alias("c_1030"))
s = -pl.col("side").cast(pl.Float64)  # gap direction
ev = ev.with_columns((pl.col("first5_z") * s).alias("first5_s"), (pl.col("firstk_z") * s).alias("firstk_s"),
                     pl.col("gap_z").abs().alias("agz"), (pl.col("gap_ab_z") * s).alias("gap_ab_s"))
nonews = ev.filter((pl.col("news_over_any") == 0) & ~pl.col("earn_now"))
news = ev.filter((pl.col("news_over_any") > 0) | pl.col("earn_now"))
print("all n", ev.height, "nonews", nonews.height, "news", news.height)
def tab(df, by, outs=("g_1030", "g_h6", "g_h12", "g_close")):
    return df.group_by(by).agg(pl.len().alias("n"), *[(pl.col(o).mean() * 1e4).round(2).alias(o) for o in outs]).sort(by)
for lab, df in (("nonews", nonews), ("news", news)):
    df = df.with_columns(pl.col("agz").cut([2, 3, 4, 6]).cast(pl.String).alias("gzbin"))
    print(f"\n== {lab}: by entry bucket and |gap z|"); print(tab(df, ["bucket", "gzbin"]))
d1 = nonews.filter(pl.col("bucket") == 1)
for f in ("first5_s", "firstk_s", "gap_ab_s", "pre_vol", "vs0", "liq_rank", "vix", "price", "prev_retail_oib", "spy_gap"):
    b = d1.filter(pl.col(f).is_finite())
    q = b.select(pl.col(f).rank("ordinal") / pl.len()).to_series()
    b = b.with_columns(((q * 5).floor().clip(0, 4)).cast(pl.Int8).alias("q"))
    t = b.group_by("q").agg(pl.col(f).median().round(3).alias("med"), pl.len().alias("n"), *[(pl.col(o).mean() * 1e4).round(2).alias(o) for o in ("g_1030", "g_h12", "g_close")]).sort("q")
    print(f"\n== nonews 09:40 entry, quintiles of {f}"); print(t)
# logged trials
for k0 in (0, 1):
    for thr in (2, 3):
        sub = nonews.filter((pl.col("bucket") == k0) & (pl.col("agz") >= thr))
        for g, c in (("g_1030", "c_1030"), ("g_close", "c_close")):
            r = liq.evaluate(sub, sess, f"gap_nonews_k{k0}_z{thr}_{g}", g, c, idea="J8 no-news gap fade", params={"k": k0, "z": thr})
            print(r)
