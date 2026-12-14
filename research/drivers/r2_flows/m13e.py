import sys, numpy as np, polars as pl
sys.stdout.reconfigure(encoding="utf-8")
exec(open("C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/r2_flows/m13_setup.py").read())
amt = e.with_columns((pl.col("yld") * pl.Series(mcap[e["dec"].to_numpy(), e["col"].to_numpy()])).alias("dollars"))
agg = amt.group_by("r_pay").agg(pl.col("dollars").sum()).sort("r_pay")
tot = np.nansum(np.where(v.member, mcap, 0), axis=1)
fr = np.zeros(len(v.dates)); fr[agg["r_pay"].to_numpy()] = agg["dollars"].to_numpy() / tot[agg["r_pay"].to_numpy()]
thr = pl.Series(fr).shift(1).rolling_quantile(0.9, window_size=252, min_samples=200).to_numpy()
heavy = (fr >= thr) & (fr > 0)
cal = R.calendar(v.dates).with_columns(pl.col("month_end").shift(1).fill_null(False).alias("first"))
first = cal["first"].to_numpy()
inwin = np.isin(v.dates, sess)
for lab, m in [("heavy", heavy), ("heavy & not first session", heavy & ~first), ("heavy & first", heavy & first), ("first, not heavy", first & ~heavy), ("all", np.ones_like(heavy))]:
    mm = m & inwin & np.isfinite(v.spy_on)
    x = v.spy_on[mm]
    print(f"{lab}: n {mm.sum()} SPY overnight {x.mean()*1e4:.2f} bp t {x.mean()/x.std(ddof=1)*np.sqrt(len(x)):.2f}")
