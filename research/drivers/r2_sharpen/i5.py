import pickle, numpy as np, polars as pl
from pathlib import Path
from veyra.research.intraday.alphas import r2_sharpen as R, auction as AU, liq
pl.Config(tbl_rows=80, tbl_cols=30, tbl_width_chars=250)
CACHE = Path(r"C:\Users\diego\AppData\Local\Temp\claude\s\788439766341\scratchpad\ix_liq\cache")
SESS = liq.sessions(CACHE)
v = AU.View(); arrs = R.load_arrays(); an = R.anatomy(v, arrs)
cols = ["session", "bucket", "security_id", "side", "gap_z", "news_over_any", "earn_now", "g_close", "c_close", "capped", "liq_rank", "sd_d"]
g = pl.concat([pl.read_parquet(CACHE / f"gaps_{y}.parquet", columns=cols).filter(pl.col("bucket") == 0) for y in range(2012, 2020)])
g = g.filter(pl.col("g_close").is_finite()).with_columns(pl.col("g_close").alias("gross"), pl.col("c_close").alias("cost")).with_columns((pl.col("gross") - pl.col("cost")).alias("net"))
g = R.attach(g, v, {k: an[k] for k in ("post_sh", "early_sh", "late_sh", "jump_sh", "ext_sh", "oa_part", "pm_part", "a_oa")})
g = g.with_columns(pl.col("session").dt.year().alias("year"))
c3 = g.filter((pl.col("gap_z").abs() >= 3) & (pl.col("news_over_any") == 0) & ~pl.col("earn_now"))
nw = g.filter((pl.col("gap_z").abs() >= 3) & (pl.col("news_over_any") > 0) & ~pl.col("earn_now")).with_columns(
    (-pl.col("gross")).alias("gross"), (-pl.col("gross") - pl.col("cost")).alias("net"), (-pl.col("side")).alias("side"))
print("C3", c3.height, round(c3["gross"].mean()*1e4, 2), "news gaps (follow)", nw.height, round(nw["gross"].mean()*1e4, 2))
print("share medians C3:", {k: round(c3[k].median(), 3) for k in ("post_sh", "early_sh", "late_sh", "jump_sh")})
print("share medians news:", {k: round(nw[k].median(), 3) for k in ("post_sh", "early_sh", "late_sh", "jump_sh")})
out = []
for setname, s in (("C3 no-news fade", c3), ("news gap follow", nw)):
    fit = s.filter(pl.col("year") <= 2015)
    for var in ("jump_sh", "late_sh", "oa_part", "pm_part"):
        q1, q2 = fit[var].drop_nans().quantile(1/3), fit[var].drop_nans().quantile(2/3)
        lab = pl.when(pl.col(var).is_nan() | pl.col(var).is_null()).then(pl.lit("na")).when(pl.col(var) <= q1).then(pl.lit("1 low")).when(pl.col(var) <= q2).then(pl.lit("2 mid")).otherwise(pl.lit("3 high"))
        for half, hm in (("2012-15", pl.col("year") <= 2015), ("2016-19", pl.col("year") >= 2016)):
            h = s.filter(hm)
            parent = h["gross"].mean() * 1e4
            gt = R.group_t(h.with_columns(lab.alias("bin")), "bin")
            for r_ in gt.iter_rows(named=True):
                st = R.spread_test(h.with_columns(lab.alias("bin")), pl.col("bin") == r_["bin"])
                out.append({"set": setname, "var": var, "edges": f"{q1:.3g}/{q2:.3g}", "half": half, "bin": r_["bin"], "n": r_["n"],
                            "gross": r_["gross"], "t_day": r_["t"], "parent": round(parent, 2), "vs_rest": st.get("spread"), "t_vs_rest": st.get("t")})
tab = pl.DataFrame(out)
print(tab.filter(pl.col("bin") != "na").select("set","var","half","bin","n","gross","parent","vs_rest","t_vs_rest"))
tab.write_parquet(R.ROOT / "i5_bins.parquet")
pickle.dump({"c3": c3, "news": nw}, open("i5_sets.pkl", "wb"))
