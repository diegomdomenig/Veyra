from common import *
ev = load_moves()
R = ev.filter((pl.col("rec") | pl.col("cal")) & NONEWS)
c = pl.col
rules = {
  # overextension since the previous close (fade to close)
  "tot>=1.5": c("tot_s") >= 1.5,
  "tot>=2": c("tot_s") >= 2,
  "tot>=2.5": c("tot_s") >= 2.5,
  "tot>=2 & ret1>0": (c("tot_s") >= 2) & (c("ret1_zs") > 0),
  "tot>=2 & ret1>0 & ret5>0": (c("tot_s") >= 2) & (c("ret1_zs") > 0) & (c("ret5_zs") > 0),
  "tot>=2 & ret5>1": (c("tot_s") >= 2) & (c("ret5_zs") > 1),
  "tot>=2 & ret1>0 & ts3<1.1": (c("tot_s") >= 2) & (c("ret1_zs") > 0) & (c("ts3") < 1.1),
  "tot>=2 & ret1>0 & ts3<1.1 & quiet3": (c("tot_s") >= 2) & (c("ret1_zs") > 0) & (c("ts3") < 1.1) & (c("news_prev3_any") == 0),
  "tot>=2 & ret1>0 & spy_z3s>0": (c("tot_s") >= 2) & (c("ret1_zs") > 0) & (c("spy_z3s") > 0),
  "tot>=2 & ret1>0 & vix>=18": (c("tot_s") >= 2) & (c("ret1_zs") > 0) & (c("vix") >= 18),
  "tot>=2 & ret1>0 & rvday>=1.2": (c("tot_s") >= 2) & (c("ret1_zs") > 0) & (c("spy_rvday") >= 1.2),
  "tot>=3 & ret1>0": (c("tot_s") >= 3) & (c("ret1_zs") > 0),
  # short-horizon: big low-volume drift
  "dsig>=0.6 & vs3<0.8": (c("move_dsig") >= 0.6) & (c("vs3") < 0.8),
  "dsig>=0.6 & vs3<0.8 & liq>=600": (c("move_dsig") >= 0.6) & (c("vs3") < 0.8) & (c("liq_rank") >= 600),
  "dsig>=0.6 & vs_pre<0.6 & ts3<1": (c("move_dsig") >= 0.6) & (c("vs_pre") < 0.6) & (c("ts3") < 1.0),
  "dsig>=0.8 & ts3<1 & pre_zs>0": (c("move_dsig") >= 0.8) & (c("ts3") < 1.0) & (c("pre_zs") > 0),
  "dsig>=0.6 & spy_rvday>=1.5": (c("move_dsig") >= 0.6) & (c("spy_rvday") >= 1.5),
  "dsig>=0.6 & vix>=20": (c("move_dsig") >= 0.6) & (c("vix") >= 20),
  "dsig>=0.6 & bucket>=2 & bucket<=8 & vs3<1": (c("move_dsig") >= 0.6) & c("bucket").is_between(2, 8) & (c("vs3") < 1),
  "multi: z6s>=3 & z3>=3 & vs3<1": (c("z6s") >= 3) & (c("az3") >= 3) & (c("vs3") < 1),
  "sector resid: zsecs>=4 & |sec_z3|<1": (c("zsecs") >= 4) & (c("sec_z3s").abs() < 1),
}
rows = []
for lab, f in rules.items():
    sub = liq.first_per_session(R.filter(f))
    rows.append({"rule": lab, **stats(sub)})
    for g in ("g_h6", "g_h12", "g_close"):
        liq.evaluate(sub, SESS, f"rule {lab} {g}", g, g.replace("g_", "c_"), idea="hand rule on no-news move records (first per session)", params={"rule": lab})
show(rows)
