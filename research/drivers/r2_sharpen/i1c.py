import pickle, numpy as np, polars as pl
from veyra.research.intraday.alphas import r2_sharpen as R, auction as AU
pl.Config(tbl_rows=60, tbl_cols=30, tbl_width_chars=250)
v = AU.View(); arrs = R.load_arrays(); sess = R.in_sessions(v)
logs = pickle.load(open("i1_logs.pkl", "rb"))
refs = pickle.load(open("refs.pkl", "rb"))
# day-level tercile edges of the earnings count (fixed over all in-sample sessions)
earn = (np.asarray(v.ad.earn) > 0) & v.member
ne = earn.sum(1)[(v.dates >= np.datetime64("2012-01-01")) & (v.dates <= np.datetime64("2019-12-31"))]
q1, q2 = np.quantile(ne, [1/3, 2/3]); print("earn-count tercile edges", q1, q2)
books = {"I1 z2": logs["I1 z2 MOO-MOC"][0], "I1 z3": logs["I1 z3 MOO-MOC"][0],
         "J-A auctions": logs["I1 no gap filter (J-A at auctions) MOO-MOC"][0]}
ec = AU.trade_log(v, AU.cand_earnings_gap(v, 4.0)[0][1], "id")
books["auction earnings gap C"] = ec
out = {}
for k, t in books.items():
    f = R.trade_features(v, arrs, t)
    out[k] = f
    print("=====", k, f.height)
    if k.startswith("I1"):
        print("earnings-day split:", R.spread_test(f, pl.col("earn_day")))
        print(R.group_t(f.with_columns(pl.col("earn_day").alias("e")), "e"))
    terc = pl.when(pl.col("n_earn") <= q1).then(pl.lit("1 quiet")).when(pl.col("n_earn") <= q2).then(pl.lit("2 mid")).otherwise(pl.lit("3 busy"))
    print(R.group_t(f.with_columns(terc.alias("earn_terc")), "earn_terc"))
    print("busy vs quiet:", R.spread_test(f.filter(pl.col("n_earn") <= q1 | (pl.col("n_earn") > q2)) if False else f.filter((pl.col("n_earn") <= q1) | (pl.col("n_earn") > q2)), pl.col("n_earn") > q2))
    print("industry peers reporting >=2:", R.spread_test(f, pl.col("n_earn_ind") >= 2))
    print("macro day:", R.spread_test(f, pl.col("macro")))
    print("friday:", R.spread_test(f, pl.col("friday")))
    # I27
    if k in ("I1 z2", "I1 z3", "J-A auctions"):
        print("I27 no run-up (runup<=1) vs run-up in news direction (>1):", R.spread_test(f, pl.col("runup") <= 1))
        pos = f.filter(pl.col("side") == 1); neg = f.filter(pl.col("side") == -1)
        print("I27 positive news after abnormal short volume (z>1):", R.spread_test(pos, pl.col("short_z") > 1))
        print("I27 negative news after abnormal short volume (z>1):", R.spread_test(neg, pl.col("short_z") > 1))
        print("I27 negative news after retail net buying (rofi>0):", R.spread_test(neg, pl.col("rofi_prev") > 0))
pickle.dump(out, open("i1_feats.pkl", "wb"))
# I1 excluding earnings days as a full result
t = out["I1 z2"].filter(~pl.col("earn_day"))
r = R.summarise("I1 z2 MOO-MOC, no earnings release that morning", t.drop("n_earn","n_earn_ind","macro","friday","earn_day","runup","short_z","rofi_prev"), sess, idea="I1 slice: ex earnings days", params={"z": 2, "slice": "no earnings day"})
print(pl.DataFrame([R.row(r)]))
print({n: R.overlap(t, o) for n, o in refs.items() if n in ("J-B", "earnings open book", "auction earnings gap C")})
t = out["I1 z3"].filter(~pl.col("earn_day"))
r = R.summarise("I1 z3 MOO-MOC, no earnings release that morning", t.drop("n_earn","n_earn_ind","macro","friday","earn_day","runup","short_z","rofi_prev"), sess, idea="I1 slice: ex earnings days", params={"z": 3, "slice": "no earnings day"})
print(pl.DataFrame([R.row(r)]))
