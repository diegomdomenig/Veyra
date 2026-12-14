import json, numpy as np, polars as pl
from veyra.research.intraday.alphas import r2_edgar as X
from veyra.research.intraday import events as E
cx = X.Ctx(); v = cx.v
ev = pl.read_parquet(X.OUT / "i11_events.parquet")
ev = cx.one_per_company(ev.filter(pl.col("member")))
on = ev.filter(pl.col("kind") == X.OVERNIGHT)
r = X.eval_overnight(cx, cx.to_signal(on), "I11 all MOO->MOC (diag rerun)", "I11 diag", {}, log_run=False)
tl = r.trades
d = np.searchsorted(v.dates, tl["session"].to_numpy().astype("datetime64[D]")); j = tl["col"].to_numpy()
earn = np.asarray(v.ad.earn)[d, j] > 0; news = np.asarray(v.ad.nw_on)[d, j] > 0
key = on.select(pl.col("session").cast(pl.Date), "col", "value", "cxo", "ts")
tl = tl.with_columns(pl.Series("earn", earn), pl.Series("news", news), pl.col("session").cast(pl.Date)).join(key, on=["session", "col"], how="left")
ny = tl["ts"].dt.convert_time_zone("America/New_York")
tl = tl.with_columns(pl.when(ny.dt.hour() < 9).then(pl.lit("pre-open")).when(ny.dt.hour() < 18).then(pl.lit("16-18")).otherwise(pl.lit("18+")).alias("tod"))
g = lambda c: tl.group_by(c).agg(pl.len(), (pl.col("gross").mean() * 1e4).round(1).alias("bp")).sort(c)
for c in ("earn", "news", "cxo", "tod", "capped"): print(g(c))
tl = tl.with_columns(pl.col("value").cut([5e5, 1e6, 5e6]).alias("vb")); print(g("vb"))
print(X.by_liq(r))
sess = r.daily["session"].to_numpy().astype("datetime64[D]")
r2 = E.summarise("I11 all MOO->MOC, no earnings session", r.spec, tl.filter(~pl.col("earn")).drop("earn","news","value","cxo","ts","tod","vb"), sess, 0)
E.log_run(r2, X.FAMILY, "I11 insider buys overnight", {"variant": "all, excluding earnings sessions"})
print(r2, X.by_year(r2))
