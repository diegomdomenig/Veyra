from common import *
ev = load_moves()
R = ev.filter((pl.col("rec") | pl.col("cal")) & NONEWS)
Rn = ev.filter((pl.col("rec") | pl.col("cal")) & (pl.col("news_before_any") > 0))
c = pl.col
rules = {
  "big break: dsig>=0.6 & vs3>=2.5 & ts3>=1.3": (c("move_dsig") >= 0.6) & (c("vs3") >= 2.5) & (c("ts3") >= 1.3),
  "ts3>=1.5": c("ts3") >= 1.5,
  "against prior: tot<0 & dsig>=0.6": (c("tot_s") < 0) & (c("move_dsig") >= 0.6),
  "against prior & vol: tot<0 & vs3>=2": (c("tot_s") < 0) & (c("vs3") >= 2),
  "ret5<-1 & move up (rebound) dsig>=0.6": (c("ret5_zs") < -1) & (c("move_dsig") >= 0.6),
}
rows = []
for lab, f in rules.items():
    for nm, base in (("nonews", R), ("news_before", Rn)):
        sub = liq.first_per_session(base.filter(f))
        rows.append({"rule": lab, "set": nm, **stats(sub, sign=-1)})
        liq.evaluate(sub, SESS, f"momentum {lab} {nm}", "g_close", "c_close", sign=-1, idea="momentum (follow) after a move", params={"rule": lab, "set": nm})
show(rows)
# C1 conditional on market state
C1 = (c("tot_s") >= 2) & (c("ret1_zs") > 0) & (c("ret5_zs") > 0)
sub = liq.first_per_session(R.filter(C1))
for f, br in (("vix", [14, 18, 22]), ("spy_rvday", [0.8, 1.2, 1.8]), ("vs3", [0.8, 1.5, 3]), ("ts3", [0.9, 1.1, 1.3]), ("move_dsig", [0.5, 0.8, 1.2]), ("bucket", [6, 24, 48]), ("pre_vol", [0.01, 0.5, 2]), ("news_prev3_any", [0.5, 2.5]), ("price", [15, 40, 100]), ("sd_d", [0.012, 0.018, 0.026])):
    t = sub.with_columns(c(f).cut(br).alias("bin")).group_by("bin").agg(pl.len().alias("n"), *[(c(g).mean() * 1e4).round(2).alias(g) for g in ("g_h6", "g_h12", "g_close", "g_next_open")]).sort("bin")
    print(f"\n== C1 by {f}"); print(t)
    liq.evaluate(sub, SESS, f"C1 split by {f}", "g_close", "c_close", idea="C1 conditional table", params={"bins": br}, log_it=True)
