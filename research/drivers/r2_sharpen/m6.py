import pickle, numpy as np, polars as pl
from veyra.research.intraday.alphas import r2_sharpen as R, auction as AU
pl.Config(tbl_rows=60, tbl_cols=30, tbl_width_chars=250)
v = AU.View(); arrs = R.load_arrays(); sess = R.in_sessions(v)
parts = R.attention_parts(v, arrs)
for k, x in parts.items():
    m = v.member & (v.dates >= np.datetime64("2012-01-01"))[:, None]
    print(k, "coverage", round(np.isfinite(x[m]).mean(), 3))
sig = R.m6_signal(v, arrs, parts=parts)
runs = {
  "M6 attention top decile, gap>1.5 sigma, short MOO-MOC": sig,
  "M6 control A: tug-of-war short-intraday leg, same daily count": R.matched_tug(v, sig),
  "M6 control B: gap>1.5 sigma, top decile of tug-of-war alone": R.m6_signal(v, arrs, parts=parts, use=("tug",)),
}
rows, logs = [], {}
for name, s in runs.items():
    tl = R.auction_trades(v, s, "close")
    r = R.summarise(name, tl, sess, idea="M6 retail-attention MOO fade", params={"z": 1.5, "q": 0.1})
    rows.append(R.row(r)); logs[name] = tl
    rows.append(R.row(R.summarise(name + " @3bp", R.restress(tl), sess, log_it=False)))
print(pl.DataFrame(rows))
refs = pickle.load(open("refs.pkl", "rb"))
t = logs["M6 attention top decile, gap>1.5 sigma, short MOO-MOC"]
print(R.group_t(t.with_columns(R.liq_label().alias("liq")), "liq"))
print({n: R.overlap(t, o) for n, o in refs.items()})
# which parts matter? per-part rank among M6 trades (diagnostic)
f = R.attach(t, v, parts)
print(f.select([pl.corr(k, "gross").alias(k) for k in parts]))
pickle.dump(logs, open("m6_logs.pkl", "wb"))
