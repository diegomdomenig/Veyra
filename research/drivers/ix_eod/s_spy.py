from ana import *
sd = pl.read_parquet(f"{OUT}/spy_days.parquet")
cal = eod.calendar_flags(sd["session"]).join(eod.macro_days(sd["session"]), on="session")
sd = sd.join(cal, on="session").with_columns(pl.col("session").dt.year().alias("year"))
allS = sd["session"].to_numpy()
def slope(d, x="rod", y="r_last"):
    a = d[x].to_numpy(); b_ = d[y].to_numpy(); m = np.isfinite(a) & np.isfinite(b_); a, b_ = a[m], b_[m]
    X = np.column_stack([np.ones_like(a), a]); c, *_ = np.linalg.lstsq(X, b_, rcond=None); e = b_ - X @ c
    se = np.sqrt(e.var(ddof=2) / ((a - a.mean())**2).sum()); return c[1], c[1]/se
def go(name, mask, side=pl.col("rod").sign(), x="rod"):
    d = sd.filter(mask)
    r = eod.spy_timing(d, side, name, all_sessions=allS)
    E.log_run(r, "eod", "spy_mim_timing", {"cond": name})
    s1, t1 = slope(d, x, "r_exec"); s2, t2 = slope(d, x, "r_last")
    yb = d.with_columns((side * pl.col("r_exec")).alias("g")).group_by("year").agg(pl.col("g").mean()*1e4).sort("year")
    print(row(r, f"days={d.height} slope_exec={s1:.3f}(t{t1:.1f}) slope_last={s2:.3f}(t{t2:.1f})"))
    print("      ", " ".join(f"{y}:{g:5.1f}" for y, g in yb.iter_rows()))
    return r
q = lambda c, x: sd[c].quantile(x)
go("all", pl.lit(True))
go("all_side_rod1500", pl.lit(True), pl.col("r_1500").sign(), "r_1500")
go("f30_and_12_agree", pl.col("r_f30").sign() == pl.col("r_12").sign(), pl.col("r_f30").sign())
go("rv_ratio_top3rd", pl.col("rv_ratio") >= q("rv_ratio", 2/3))
go("rv_ratio_bot3rd", pl.col("rv_ratio") <= q("rv_ratio", 1/3))
go("vix_top3rd", pl.col("vix") >= q("vix", 2/3))
go("vix_bot3rd", pl.col("vix") <= q("vix", 1/3))
go("absf30_top3rd", pl.col("r_f30").abs() >= sd["r_f30"].abs().quantile(2/3))
go("absf30_top3rd_side_f30", pl.col("r_f30").abs() >= sd["r_f30"].abs().quantile(2/3), pl.col("r_f30").sign(), "r_f30")
go("absrod_top5th_letf", pl.col("rod").abs() >= sd["rod"].abs().quantile(.8))
go("absrod_top10pct_letf", pl.col("rod").abs() >= sd["rod"].abs().quantile(.9))
go("absrod_bot_half", pl.col("rod").abs() <= sd["rod"].abs().quantile(.5))
for c in ["macro", "nfp", "cpi", "fomc", "gdp", "opex", "opex_week", "quad", "tom", "russell", "msci"]:
    go(c, pl.col(c))
go("not_macro", ~pl.col("macro"))
go("rv_top3rd_and_absrod_top3rd", (pl.col("rv_ratio") >= q("rv_ratio", 2/3)) & (pl.col("rod").abs() >= sd["rod"].abs().quantile(2/3)))
