from ana import *
a = pl.read_parquet(f"{OUT}/auction.parquet")
cal = eod.calendar_flags(a["session"].unique())
a = a.join(cal, on="session").with_columns((pl.col("r_on1") - pl.col("spy_on")).alias("ab_on")).filter(pl.col("close_vs_auction").abs() < 1e-3)
print("auction: mean |dev| bp, share, and fade return for |dev|>10bp, by calendar flag")
for c in ["tom", "opex", "quad", "russell", "msci"]:
    for v in (True, False):
        s = a.filter(pl.col(c) == v)
        f = s.filter(pl.col("dev").abs() > .001)
        print(f"{c:8s} {str(v):5s} days={s['session'].n_unique():4d} |dev|={s['dev'].abs().mean()*1e4:5.2f} share={s['share'].mean():.3f} "
              f"n_fade={f.height:6d} fade_bp={(-(f['dev'].sign())*f['ab_on']).mean()*1e4:6.2f}")
t = pl.read_parquet(f"{OUT}/slot12_trades.parquet").join(cal, on="session", how="left")
d = pl.read_parquet(f"{OUT}/slot_base_daily.parquet")
base = E.Result("s12", E.Spec(exit=6), t, d, {}, None)
for c in ["tom", "opex", "quad", "russell", "msci"]:
    r = res(base, t[c].fill_null(False), f"slot12_{c}", "slot12_calendar"); print(row(r))
