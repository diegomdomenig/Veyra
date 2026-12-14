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
rows = []
def run(name, sub, d0, d1, entry, exit, side, params, cm=None):
    tl = R.hold_log(v, sub[d0].to_numpy(), sub[d1].to_numpy(), sub["col"].to_numpy(), np.full(sub.height, side), entry, exit, cm=cm)
    res = R.summarise(name, tl, sess, "M13", params)
    r = R.table_row(res, name); r["by_year"] = R.by_year(res); rows.append(r); print(res); return res
top_r = pit_top(e, "inten_r"); top = pit_top(e, "inten")
for lab, m in [("retail_q5", top_r), ("plain_q5", top)]:
    s = e.filter(pl.Series(m))
    run(f"M13A_{lab}_moc_moo_payday", s, "dec", "r_pay", "close", "open", 1, {"leg": "A", "score": lab})
    run(f"M13A_{lab}_moo_moc_payday", s.with_columns(pl.col("r_pay").alias("rp2")), "r_pay", "rp2", "open", "close", 1, {"leg": "A-intraday", "score": lab})
s = e.filter(pl.Series(top_r))
run("M13A_retail_q5_moc_moo_payday_3bp", s, "dec", "r_pay", "close", "open", 1, {"leg": "A", "auction_bps": 3}, cm=C.CostModel(auction_bps=3))
# placebo: the same names one week before the pay date
s2 = s.with_columns((pl.col("dec") - 5).alias("dp"), (pl.col("r_pay") - 5).alias("pp"))
run("M13A_retail_q5_placebo_minus5", s2, "dp", "pp", "close", "open", 1, {"leg": "A placebo -5"})
s3 = e.filter(pl.Series(~top_r))
run("M13A_rest_moc_moo_payday", s3, "dec", "r_pay", "close", "open", 1, {"leg": "A, bottom 80%"})
# C: ex-day MOO -> MOC long in high-yield names (PIT top quintile of yield)
e2 = e.with_columns(pl.col("r_ex").alias("rx2"))
hy = pit_top(e2, "yld")
run("M13C_highyield_q5_exday_moo_moc", e2.filter(pl.Series(hy)), "r_ex", "rx2", "open", "close", 1, {"leg": "C"})
run("M13C_highyield_q5_exday_moc_moo", e2.filter(pl.Series(hy)).with_columns((pl.col("r_ex")-1).alias("rxm")), "rxm", "r_ex", "close", "open", 1, {"leg": "C overnight into ex (info)"})
# B: SPY on heavy pay days: aggregate dividend dollars paid / total member market cap, top decile (PIT)
amt = e.with_columns((pl.col("yld") * pl.Series(mcap[e["dec"].to_numpy(), e["col"].to_numpy()])).alias("dollars"))
agg = amt.group_by("r_pay").agg(pl.col("dollars").sum()).sort("r_pay")
tot = np.nansum(np.where(v.member, mcap, 0), axis=1)
agg = agg.with_columns(pl.Series("frac", agg["dollars"].to_numpy() / tot[agg["r_pay"].to_numpy()]))
fr = np.zeros(len(v.dates)); fr[agg["r_pay"].to_numpy()] = agg["frac"].to_numpy()
thr = pl.Series(fr).shift(1).rolling_quantile(0.9, window_size=252, min_samples=200).to_numpy()
heavy = (fr >= thr) & (fr > 0)
inwin = np.isin(v.dates, sess)
for leg, r in [("on", v.spy_on), ("id", v.spy_id)]:
    m = heavy & inwin & np.isfinite(r)
    tl = pl.DataFrame({"session": v.dates[m], "side": np.ones(m.sum(), np.int8), "gross": r[m], "cost": np.full(m.sum(), 2e-4), "capped": np.zeros(m.sum(), bool)}).with_columns((pl.col("gross") - pl.col("cost")).alias("net"))
    res = R.summarise(f"M13B_SPY_heavy_payday_{leg}", tl, sess, "M13", {"leg": "B", "spy_leg": leg})
    rr = R.table_row(res); rr["by_year"] = R.by_year(res); rows.append(rr); print(res)
    m2 = inwin & np.isfinite(r); print("   uncond", r[m2].mean()*1e4)
json.dump(rows, open(OUT + "m13_rows.json", "w"), default=str, indent=1)
