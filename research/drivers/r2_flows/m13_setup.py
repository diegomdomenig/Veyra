import sys, json, numpy as np, polars as pl
sys.stdout.reconfigure(encoding="utf-8")
from veyra.research.intraday import costs as C
from veyra.research.intraday.alphas import auction as A, r2_flows as R
OUT = "C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/r2_flows/"
v = A.View()
sess = R.is_sessions(v.dates)
e = R.dividend_events(v)
print(e.height, e["special"].sum())
mcap = R.fund_slice(v)["mcap"]
adv = R.adv(v)
rs = R.retail_share(v)
rs21 = A._lag(A.ts_mean(rs, 21, 10), 1)  # through d-2 when used at d-1's close... (row d holds mean through d-1)
rp = e["r_pay"].to_numpy(); rx = e["r_ex"].to_numpy(); c = e["col"].to_numpy()
dec = rp - 1  # decision: MOC of the session before the pay date
px = v.close[rx - 1, c]  # close before ex (yield base)
yld = e["amount"].to_numpy() / px
with np.errstate(invalid="ignore", divide="ignore"):
    inten = yld * mcap[dec, c] / adv[dec, c]
    inten_r = inten * rs21[dec - 1, c]  # retail share through d-2 relative to the decision at d-1
e = e.with_columns(pl.Series("yld", yld), pl.Series("inten", inten), pl.Series("inten_r", inten_r), pl.Series("dec", dec),
                   pl.Series("known_ok", e["r_known"].to_numpy() <= dec), pl.Series("mem", v.member[dec, c]))
e = e.filter(pl.col("known_ok") & pl.col("mem") & ~pl.col("special") & pl.col("inten_r").is_finite())
e = e.sort("dec").with_columns(pl.col("dec").cast(pl.Int64))
print(e.height, e.select(pl.col("yld").median(), pl.col("inten").median()))
# PIT top-quintile threshold: quantile of the previous 252 sessions' events
def pit_top(df, col, q=0.8, win=252):
    d = df["dec"].to_numpy(); x = df[col].to_numpy(); thr = np.full(len(x), np.nan)
    for i in range(len(x)):
        m = (d < d[i]) & (d >= d[i] - win)
        if m.sum() >= 200: thr[i] = np.quantile(x[m], q)
    return x >= thr
top_r = pit_top(e, "inten_r"); top = pit_top(e, "inten")
