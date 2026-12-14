import sys, json, numpy as np, polars as pl
from datetime import date
sys.stdout.reconfigure(encoding="utf-8")
from veyra.research.intraday.alphas import r2_flows as R
OUT = "C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/r2_flows/"
spyd = R._clean_daily(["SPY"], date(2006, 1, 1)).filter(pl.col("security_id").str.starts_with("SPY@")).sort("date")
d = pl.read_parquet(OUT + "etf_days.parquet").filter(pl.col("ticker") == "SPY").sort("session")
rows = []
res_all = {}
for lab, lag, lams in [("l2_094", 2, (0.94,)), ("l1_094", 1, (0.94,)), ("l2_max", 2, (0.94, 0.97))]:
    e = R.vol_control_exposure(spyd["ret"].to_numpy(), lag=lag, lams=lams)
    ex = pl.DataFrame({"session": spyd["date"], "e": e}).with_columns((pl.col("e") - pl.col("e").shift(1)).alias("de"))
    ex = ex.with_columns(pl.col("de").abs().shift(1).rolling_quantile(0.9, window_size=250, min_samples=120).alias("q90"))
    x = d.join(ex, on="session", how="left").with_columns(
        (pl.col("c1530") / pl.col("prev_ca") - 1).alias("rod")).filter(
        pl.col("session").dt.year().is_between(2012, 2019) & ~pl.col("early"))
    sess = x["session"].to_numpy()
    trig = pl.col("de").abs() >= pl.col("q90")
    side = pl.when(trig).then(pl.col("de").sign()).otherwise(0)
    for leg, sg in [("1530_close", 1), ("close_open", -1)]:
        tl = R.etf_trades(x, side * sg, leg)
        res = R.summarise(f"M11_{lab}_{leg}", tl, sess, "M11", {"var": lab, "leg": leg, "sign": sg})
        r = R.table_row(res); r["by_year"] = R.by_year(res); rows.append(r); print(res)
        res_all[(lab, leg)] = (res, tl)
    # control for the same-day move: drop days with |rod| >= 1% and regress
    tl = R.etf_trades(x, side, "1530_close").join(x.select("session", "rod"), on="session")
    small = tl.filter(pl.col("rod").abs() < 0.01)
    print("   ex big days: n", small.height, "gross %.2f t %.2f" % (small["gross"].mean()*1e4, small["gross"].mean()/small["gross"].std()*np.sqrt(small.height)))
    y = tl["side"] * tl["ret"]  # = gross
    X = np.column_stack([np.ones(tl.height), (tl["side"] * tl["rod"].sign() * (tl["rod"].abs() >= 0.01)).to_numpy()])
    b, *_ = np.linalg.lstsq(X, y.to_numpy(), rcond=None)
    res_ = y.to_numpy() - X @ b; se = np.sqrt(np.diag(np.linalg.inv(X.T @ X)) * res_.var(ddof=2))
    print("   regression: alpha %.2f bp (t %.2f), big-day-momentum coef %.2f bp (t %.2f)" % (b[0]*1e4, b[0]/se[0], b[1]*1e4, b[1]/se[1]))
    print("   agreement of side with sign(rod):", (tl["side"] == tl["rod"].sign()).mean())
json.dump(rows, open(OUT + "m11_rows.json", "w"), default=str, indent=1)
