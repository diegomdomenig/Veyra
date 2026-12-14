from common import *
ev = load_moves()
A = ev.filter(pl.col("rec") & (pl.col("prior_max") < 2.5) & NONEWS)
Bc = ev.filter(pl.col("cal") & NONEWS)
rows = []
for lab, base in (("A", A), ("B", Bc)):
    rows.append({"set": lab, "cond": "all", **stats(base)})
    conds = {
      "move_dsig>=0.6": pl.col("move_dsig") >= 0.6,
      "move_dsig>=1": pl.col("move_dsig") >= 1.0,
      "vs3<0.8": pl.col("vs3") < 0.8,
      "vs3>2.5": pl.col("vs3") > 2.5,
      "ts3>1.3": pl.col("ts3") > 1.3,
      "bucket<=8": pl.col("bucket") <= 8,
      "bucket>=36": pl.col("bucket") >= 36,
      "liq>=600": pl.col("liq_rank") >= 600,
      "liq<100": pl.col("liq_rank") < 100,
      "tot_s>=1.5": pl.col("tot_s") >= 1.5,
      "tot_s>=2.5": pl.col("tot_s") >= 2.5,
      "tot_s<0.5": pl.col("tot_s") < 0.5,
      "gap_s>0.5": pl.col("gap_s") > 0.5,
      "ret1_zs>0.5": pl.col("ret1_zs") > 0.5,
      "news_prev3==0": pl.col("news_prev3_any") == 0,
      "pre_vol==0": pl.col("pre_vol") == 0,
      "vix>=20": pl.col("vix") >= 20,
      "spy_rvday>=1.5": pl.col("spy_rvday") >= 1.5,
      "spy_z3s>1": pl.col("spy_z3s") > 1,
      "sec_z3s>1.5": pl.col("sec_z3s") > 1.5,
      "sec_z3s<-0.5 (against sector)": pl.col("sec_z3s") < -0.5,
      "|zsec|>=3": pl.col("zsecs") >= 3,
      "breadth<0.008": pl.col("breadth") < 0.008,
    }
    for c, f in conds.items():
        rows.append({"set": lab, "cond": c, **stats(base.filter(f))}); liq.evaluate(base.filter(f), SESS, f"univariate {lab} {c}", "g_h6", "c_h6", idea="univariate condition on base set (retro-logged; 6 exits viewed)", params={"set": lab, "cond": c})
show(rows)
