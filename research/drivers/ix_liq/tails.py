from common import *
ev = load_moves()
sc = pl.read_parquet("cache/score_g_close.parquet")
P = ev.join(sc, on="row")
for thr in (10, 12, 15):
    sub = liq.first_per_session(P.filter(pl.col("score") * 1e4 >= thr))
    g = sub["g_close"].drop_nulls().to_numpy() * 1e4
    lo, hi = np.percentile(g, [1, 99])
    print(thr, "n", g.size, "mean", g.mean().round(2), "median", np.median(g).round(2), "wins1%", np.clip(g, lo, hi).mean().round(2), "q1/q99", lo.round(0), hi.round(0), "sd", g.std().round(0))
    r = liq.evaluate(sub, SESS, f"model_close_score{thr}", "g_close", "c_close", idea="walk-forward linear score (24 features), first event/session with score>=thr, OOS 2014-2019", params={"thr": thr})
    print(r); print(r.summary["top5pct_days_share"], r.summary["capped_share"]); print(r.by_year)
    print(liq.group_table(r, liq.liq_group(), "liq"))
    print(sub.select(pl.col(["move_dsig","tot_s","gap_s","pre_zs","ret1_zs","ret5_zs","spy_z3s","vix","liq_rank","bucket","ts3","vs3"]).median()))
