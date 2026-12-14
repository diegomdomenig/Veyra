from ana import *
e = pl.read_parquet(f"{OUT}/etf_days.parquet").with_columns(pl.col("session").dt.year().alias("year"))
allS = e.filter(pl.col("ticker") == "SPY")["session"].to_numpy()
def go(name, d, side):
    r = eod.spy_timing(d, side, name, all_sessions=allS)
    E.log_run(r, "eod", "etf_mim_timing", {"cond": name}); print(row(r)); print("    ", years(r)); return r
for tk in e["ticker"].unique().sort().to_list():
    d = e.filter(pl.col("ticker") == tk)
    go(f"{tk}_all_ownrod", d, pl.col("rod").sign())
    go(f"{tk}_spybig1pct_ownrod", d.filter(pl.col("spy_rod").abs() >= .01), pl.col("rod").sign())
