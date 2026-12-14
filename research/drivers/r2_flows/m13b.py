import sys, json, numpy as np, polars as pl
sys.stdout.reconfigure(encoding="utf-8")
exec(open("C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/r2_flows/m13_setup.py").read())
s = e.filter(pl.Series(top_r))
tl = R.hold_log(v, s["dec"].to_numpy(), s["r_pay"].to_numpy(), s["col"].to_numpy(), np.ones(s.height), "close", "open", tag=s["r_pay"].to_numpy())
cal = R.calendar(v.dates)
cal = cal.with_columns(pl.col("session").dt.day().alias("dom"))
first = cal.with_columns(pl.col("month_end").shift(1).fill_null(False).alias("first"))
tl = tl.join(first.select("session", "first", "dom"), left_on="exit_session", right_on="session", how="left")
print(tl.group_by("first").agg(pl.len(), (pl.col("gross").mean()*1e4).alias("g"), (pl.col("gross").std()*1e4/pl.len().sqrt()).alias("se")))
print(tl.group_by(pl.col("dom") <= 3).agg(pl.len(), (pl.col("gross").mean()*1e4).alias("g")))
print(tl.with_columns(pl.col("dom").cut([3, 10, 17, 24])).group_by("dom").agg(pl.len(), (pl.col("gross").mean()*1e4).alias("g")).sort("dom"))
# cross-sectional control: all members' overnight return on the same exit session (hedged), among high-yield non-payers
# high-yield proxy: trailing 252-session dividend sum / price
divs = R.panel_slice(v, ("div",))["div"]
ttm = A.ts_mean(np.nan_to_num(divs), 252, 200) * 252
hy = A._lag(ttm / v.close)
paying = np.zeros(v.member.shape, bool)
allp = e  # all pay events
paying[allp["r_pay"].to_numpy(), allp["col"].to_numpy()] = True
pw = paying.copy()
for k in (1, 2, 3):
    pw[k:] |= paying[:-k]; pw[:-k] |= paying[k:]
ctrl = []
r_on = v.r_on - v.spy_on[:, None]
for d in np.unique(tl["exit_session"].to_numpy().astype("datetime64[D]")):
    r = np.searchsorted(v.dates, d)
    m = v.member[r] & ~pw[r] & np.isfinite(r_on[r]) & np.isfinite(hy[r])
    q = np.nanquantile(hy[r][m], 0.8)
    ctrl.append((d, np.nanmean(r_on[r][m & (hy[r] >= q)]), np.nanmean(r_on[r][m])))
cd = pl.DataFrame(ctrl, schema=["exit_session", "ctrl_hy", "ctrl_all"], orient="row").with_columns(pl.col("exit_session").cast(pl.Date))
t2 = tl.join(cd, on="exit_session")
print(t2.select((pl.col("gross").mean()*1e4).alias("g"), (pl.col("ctrl_hy").mean()*1e4).alias("ctrl_hy"), (pl.col("ctrl_all").mean()*1e4).alias("ctrl_all"), ((pl.col("gross")-pl.col("ctrl_hy")).mean()*1e4).alias("excess_hy")))
x = t2.group_by("exit_session").agg((pl.col("gross") - pl.col("ctrl_hy")).mean().alias("x"))["x"].to_numpy()
print("excess over high-yield non-payers: %.2f bp t %.2f days %d" % (x.mean()*1e4, x.mean()/x.std(ddof=1)*np.sqrt(len(x)), len(x)))
print(t2.group_by(pl.col("exit_session").dt.year()).agg(pl.len(), (pl.col("gross").mean()*1e4).alias("g"), ((pl.col("gross")-pl.col("ctrl_hy")).mean()*1e4).alias("x")).sort("exit_session"))
