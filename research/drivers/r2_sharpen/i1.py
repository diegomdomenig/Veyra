import pickle, numpy as np, polars as pl
from veyra.research.intraday.alphas import r2_sharpen as R, auction as AU
from veyra.research.intraday import costs as C
pl.Config(tbl_rows=60, tbl_cols=30, tbl_width_chars=250)
v = AU.View(); arrs = R.load_arrays(); sess = R.in_sessions(v)
a = R.overnight_articles(v.dates, v.ad.early.astype(bool))
nd = R.name_days(a.filter(pl.col("session").dt.year().is_between(2012, 2019)))
print("articles", a.height, "name-days", nd.height)
runs = {
  "I1 z2 MOO-MOC": dict(z=2.0, sigma="cc", exit="close"),
  "I1 z3 MOO-MOC": dict(z=3.0, sigma="cc", exit="close"),
  "I1 z2 MOO-next MOO": dict(z=2.0, sigma="cc", exit="next_open"),
  "I1 no gap filter (J-A at auctions) MOO-MOC": dict(z=None, sigma="cc", exit="close"),
  "I1 z2 sigma_on MOO-MOC": dict(z=2.0, sigma="on", exit="close"),
}
rows, logs = [], {}
for name, kw in runs.items():
    sig = R.i1_signal(v, nd, arrs, kw["z"], kw["sigma"])
    tl = R.auction_trades(v, sig, kw["exit"])
    r = R.summarise(name, tl, sess, idea="I1 Jev-confirmed gap at the auctions", params=kw)
    rows.append(R.row(r)); logs[name] = r
    st = R.summarise(name + " @3bp", R.restress(tl), sess, log_it=False)
    rows.append(R.row(st))
print(pl.DataFrame(rows))
pickle.dump({k: (r.trades, r.summary) for k, r in logs.items()}, open("i1_logs.pkl", "wb"))
for k in ("I1 z2 MOO-MOC", "I1 no gap filter (J-A at auctions) MOO-MOC"):
    t = logs[k].trades
    print(k); print(R.group_t(t.with_columns(R.liq_label().alias("liq")), "liq"))
    print(R.group_t(t.with_columns(pl.col("side").alias("s")), "s"))
