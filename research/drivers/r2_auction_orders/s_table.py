"""Candidates table, by-year, liquidity, overlap and correlation with existing candidates."""
import numpy as np
import polars as pl

from veyra.research.intraday import costs as C
from veyra.research.intraday.alphas import auction as A
from veyra.research.intraday.alphas import r2_auction_orders as R

pl.Config.set_tbl_rows(60)
pl.Config.set_tbl_cols(30)
pl.Config.set_tbl_width_chars(250)
SCR = "C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/r2_auction_orders"
ctx = R.Ctx()
news = R.news_table()
v = ctx.v

# ---- existing candidates (not logged again)
ex = {k: A.run_candidate(v, k) for k in ("tug_of_war_1pct", "composite_1pct", "close_dislocation_1pct")}
ex_on = {}
for k in ("tug_of_war_1pct", "composite_1pct"):
    fn, kw = A.CANDIDATES[k]
    legs = fn(v, **kw)
    ex_on[k + " on"] = A.evaluate(v, legs[0][1], "on", k + " on", log=False)


# close seasonality proxy: 40-session mean of the abnormal 15:30 -> close return, 5% tails
def cs_proxy():
    with np.errstate(invalid="ignore", divide="ignore"):
        r = np.log(ctx.close / np.asarray(ctx.ad.c1530, dtype=np.float64))
        rs = np.log(ctx.ad.spy["close"] / R.np.asarray(ctx.md.spy["p"][:, 0]))  # 15:30 SPY
        x = r - rs[:, None]
    x = np.where(ctx.early[:, None], np.nan, x)
    mu = A._lag(A.ts_mean(x, 40, 20))
    sig = A.tails(mu, ctx.member, 0.05, 1)
    d, j = np.nonzero(sig)
    side = sig[d, j]
    ret = np.exp(r[d, j]) - 1
    rh = np.exp(rs[d]) - 1
    cost = np.full(d.size, 0.0)
    return R.book(ctx, d, j, side, ret, rh, cost, 0.0, np.full(d.size, np.inf), d,
                  "close seasonality proxy (5% tails of the 40-day mean 15:30->close)", log_it=False)


ex["close_seasonality_proxy"] = cs_proxy()

# ---- this batch's main configurations (already logged when first run)
f2 = R.loc_fills(ctx, 2.0)
c = {}
c["M1 k=2 MOO"] = R.run_loc(ctx, 2.0, "moo", news=news, fills=f2, log_it=False)
c["M1 k=1.5 MOO"] = R.run_loc(ctx, 1.5, "moo", news=news, log_it=False)
c["M1 k=3 MOO"] = R.run_loc(ctx, 3.0, "moo", news=news, log_it=False)
c["M1 k=2 09:35-10:00 VWAP"] = R.run_loc(ctx, 2.0, "vwap", news=news, fills=f2, log_it=False)
c["M1 k=2 next MOC"] = R.run_loc(ctx, 2.0, "moc", news=news, fills=f2, log_it=False)
zs = R.spy_late_z(ctx)
b = c["M1 k=2 MOO"]
dec = np.searchsorted(ctx.dates, b.trades["dec"].to_numpy().astype("datetime64[D]"))
b.trades = b.trades.with_columns(pl.Series("spy_z", zs[dec]))
c["M1 k=2 MOO, |SPY late z|<=2 (ex post)"] = R.resummarise(ctx, b, pl.col("spy_z").abs() <= 2,
                                                           "M1 k=2 ex late SPY", 2e-4)
c["M2 k=2 MOC"] = R.run_loo(ctx, 2.0, "moc", log_it=False)
c["M2 k=1.5 MOC"] = R.run_loo(ctx, 1.5, "moc", log_it=False)
c["M2 k=3 MOC"] = R.run_loo(ctx, 3.0, "moc", log_it=False)
c["M2 k=2 10:00-10:05 VWAP"] = R.run_loo(ctx, 2.0, "vwap6", log_it=False)
c["M2 k=2 MOC, top 300"] = R.run_loo(ctx, 2.0, "moc", subset=v.dv_rank < 300,
                                     name="M2 LOO ladder k=2 MOC top 300")
c["M2 k=2 10:00 VWAP, top 300"] = R.run_loo(ctx, 2.0, "vwap6", subset=v.dv_rank < 300,
                                            name="M2 LOO ladder k=2 vwap6 top 300")
tf = R.third_fridays(ctx.dates)[:, None] & (v.dv_rank < 500)
c["M2 k=2 third Fridays, top 500"] = R.run_loo(ctx, 2.0, "moc", subset=tf, log_it=False)
c["M3 leg B (fade print -> MOO)"] = R.run_footprint(ctx, "B", 3.0, 3.0, log_it=False)
c["M3 leg A (t0+2 -> MOC)"] = R.run_footprint(ctx, "A", 3.0, 3.0, log_it=False)
ev = R.open_events(ctx, news, 1.0).filter(pl.col("entry").is_finite(), pl.col("spy_entry").is_finite())
clean = ~pl.col("news") & ~pl.col("earn")
c["M4 delayed open fade (no news)"] = R.run_open_events(
    ctx, ev.filter(clean & pl.col("delayed")), "fade", "M4 delayed", log_it=False)
c["M4 on-time control fade"] = R.run_open_events(
    ctx, ev.filter(clean & ~pl.col("delayed") & (pl.col("otime") < 571)), "fade", "M4 ontime", log_it=False)
c["M4 mirror: delayed + news, follow"] = R.run_open_events(
    ctx, ev.filter(pl.col("news") & ~pl.col("earn") & pl.col("delayed")), "follow", "M4 news follow", log_it=False)

rows = []
for k, r in c.items():
    s = R.summary_row(r)
    s["name"] = k
    for en, e in {**ex, **ex_on}.items():
        s["corr " + en] = R.daily_corr(r, e)
    s["overlap TOW/comp/disl"] = "/".join(f"{R.name_overlap(r, ex[x]):.2f}" for x in (
        "tug_of_war_1pct", "composite_1pct", "close_dislocation_1pct"))
    rows.append(s)
tab = pl.DataFrame(rows)
print(tab.select("name", "trades_day", "gross", "t", "cost", "net", "hit", "sh_g", "sh_n", "yrs", "top5", "capped"))
print(tab.select("name", pl.col("^corr .*$"), "overlap TOW/comp/disl"))
tab.write_parquet(f"{SCR}/table.parquet")
for k in ("M1 k=2 MOO", "M2 k=2 MOC", "M2 k=2 10:00-10:05 VWAP", "M3 leg B (fade print -> MOO)",
          "M4 delayed open fade (no news)", "M4 mirror: delayed + news, follow", "M1 k=2 MOO, |SPY late z|<=2 (ex post)"):
    r = c[k]
    print(k)
    print(r.by_year.select("year", "n", "gross_bps", "net_bps").transpose(include_header=True))
    print(R.liq_table(r))
    # capped vs within cap
    print(r.trades.group_by("capped").agg(pl.len(), (pl.col("gross").mean() * 1e4).alias("g")))
# 3 bp stress for the auction-only ones
for k, fn in (("M1 k=2 MOO", lambda cm: R.run_loc(ctx, 2.0, "moo", news=news, fills=f2, cm=cm, log_it=False)),
              ("M2 k=2 MOC", lambda cm: R.run_loo(ctx, 2.0, "moc", cm=cm, log_it=False)),
              ("M3 B", lambda cm: R.run_footprint(ctx, "B", 3.0, 3.0, cm=cm, log_it=False))):
    r = fn(C.CostModel(auction_bps=3.0))
    print("3bp", k, r)
