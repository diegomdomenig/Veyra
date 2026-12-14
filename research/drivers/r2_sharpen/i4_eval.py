import pickle, numpy as np, polars as pl
from pathlib import Path
from veyra.research.intraday.alphas import r2_sharpen as R, liq
pl.Config(tbl_rows=80, tbl_cols=30, tbl_width_chars=250)
CACHE = Path(r"C:\Users\diego\AppData\Local\Temp\claude\s\788439766341\scratchpad\ix_liq\cache")
SESS = liq.sessions(CACHE)
ev = pl.read_parquet(R.ROOT / "i4_c1_candidates.parquet")
c = pl.col
filters = {
    "C1 (liq: no article)": c("n_bef") == 0,
    "C1 + no 8-K": (c("n_bef") == 0) & (c("k8_bef") == 0),
    "C1 Jev no-news (a)": c("inf_bef") == 0,
    "C1 Jev no-news + no 8-K (a+b)": (c("inf_bef") == 0) & (c("k8_bef") == 0),
}
def first(df):
    return df.sort("session", "security_id", "bucket").unique(["session", "security_id"], keep="first", maintain_order=True)
def mk(df):
    return df.select("session", "bucket", "security_id", "side", "liq_rank", "year", "yrow", "eid", "stop_k", "sd_d",
                     pl.col("g_close").alias("gross"), pl.col("c_close").alias("cost"), "capped", "g_h12", "c_h12",
                     "n_bef", "inf_bef", "k8_bef").with_columns((c("gross") - c("cost")).alias("net")).filter(c("gross").is_finite())
rows, sets = [], {}
for nm, f in filters.items():
    for sub, extra in (("", pl.lit(True)), (" [C2 sigma>=1.8%]", c("sd_d") >= 0.018)):
        t = mk(first(ev.filter(f & extra)))
        r = R.summarise(nm + sub + " (table)", t, SESS, idea="I4 overextension fade no-news definitions (liq table, bar costs)",
                        params={"filter": nm, "c2": bool(sub)})
        rows.append(R.row(r)); sets[nm + sub] = t
print(pl.DataFrame(rows).drop("hit"))
# what does the widening add? trades in (a) not in C1, and their gross
base = sets["C1 (liq: no article)"]; wide = sets["C1 Jev no-news (a)"]
new = wide.join(base.select("session", "security_id"), on=["session", "security_id"], how="anti")
print("widened-only trades", new.height, "gross", round(new["gross"].mean()*1e4, 2), "removed by 8-K among base:",
      base.filter(c("k8_bef") > 0).height, round(base.filter(c("k8_bef") > 0)["gross"].mean()*1e4, 2))
print("widened-only by year"); print(R.group_t(new.with_columns(c("session").dt.year().alias("y")), "y"))
pickle.dump(sets, open("i4_sets.pkl", "wb"))
