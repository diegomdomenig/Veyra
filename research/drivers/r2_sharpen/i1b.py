import pickle, numpy as np, polars as pl
from veyra.research.intraday.alphas import r2_sharpen as R, auction as AU
pl.Config(tbl_rows=60, tbl_cols=30, tbl_width_chars=250)
v = AU.View(); arrs = R.load_arrays(); sess = R.in_sessions(v)
logs = pickle.load(open("i1_logs.pkl", "rb"))
refs = R.reference_books(v)
pickle.dump(refs, open("refs.pkl", "wb"))
jb = refs["J-B"]; print("J-B rebuilt", jb.height, round(jb["gross"].mean()*1e4, 2))
for k in ("I1 z2 MOO-MOC", "I1 z3 MOO-MOC", "I1 z2 MOO-next MOO", "I1 no gap filter (J-A at auctions) MOO-MOC"):
    t = logs[k][0]
    print("==", k)
    print({n: R.overlap(t, o) for n, o in refs.items()})
# venue comparison: same name-days, 09:35->15:35 minute trade (J-A log, one per name-day)
ja = pl.read_parquet(R.JEV_NEWS / "trades_open_d5_h360.parquet").filter(pl.col("session") <= R.LAST)
ja = ja.group_by("security_id", "session").agg(pl.col("gross").first().alias("g0935"), pl.col("cost").first().alias("c0935"))
for k in ("I1 z2 MOO-MOC", "I1 z3 MOO-MOC"):
    t = logs[k][0].join(ja, on=["session", "security_id"], how="inner")
    print(k, "matched", t.height, "of", logs[k][0].height,
          "MOO->MOC", round(t["gross"].mean()*1e4, 2), "09:35->15:35", round(t["g0935"].mean()*1e4, 2),
          "cost(bar) 09:35", round(t["c0935"].mean()*1e4, 2))
    # first five minutes: MOO -> 09:35 close (c0935 from auction dataset), side-signed, unhedged vs SPY ignored
    pos = {s: i for i, s in enumerate(v.ad.ids)}
    di = np.searchsorted(v.dates, t["session"].to_numpy().astype("datetime64[D]"))
    j = np.array([pos[s] for s in t["security_id"]])
    f5 = np.asarray(v.ad.c0935)[di, j] / v.oa[di, j] - 1
    print("   MOO->09:35 (unhedged) bp", round(np.nanmean(t["side"].to_numpy() * f5) * 1e4, 2),
          "std of gross MOO-MOC", round(t["gross"].std()*1e4, 1), "std 0935", round(t["g0935"].std()*1e4, 1))
# J-B in the same frame (official-open gap) traded at the auctions? not tradable (uses the open print). Skip.
# gap agreement on J-B days vs I1 days
i1 = logs["I1 z2 MOO-MOC"][0]
print("J-B name-days also in I1:", R.overlap(jb.with_columns(pl.lit(0.0).alias("g")), i1))
