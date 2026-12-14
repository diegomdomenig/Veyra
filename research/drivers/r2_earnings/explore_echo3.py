import polars as pl, numpy as np
from datetime import date
from veyra.research.intraday.alphas import r2_earnings as R, auction as A
v = A.View()
Z = np.load(R.ROOT / "echo_panels.npz"); P = {k: Z[k] for k in Z.files}
jv = R.jev_scores(date(2011, 12, 1), date(2019, 12, 31))
jv = jv.with_columns(pl.Series("d", R.day_session(jv["ny"], v.dates, v.ad.early)))
inwin = (v.dates >= np.datetime64("2012-01-01")) & (v.dates <= np.datetime64("2019-12-31"))
earn = np.asarray(v.ad.earn) > 0
for side, trig, echo, pcol in [("down", "neg_day", "dn_open", "p_down"), ("up", "pos_day", "up_open", "p_up")]:
    sgn = -1 if side == "down" else 1
    base = jv.filter(pl.col("materiality") >= 2, pl.col(pcol) >= 0.5)
    for cat in ["earnings", "guidance", "analyst", "price_commentary", "deal", "legal", "clinical", "product", "other"]:
        g = R._grid(v, base.filter(pl.col("category") == cat)) & P[trig]
        nx = A._lag(g.astype(np.int8)) > 0
        nx &= inwin[:, None]
        n = nx.sum()
        if n < 30: continue
        pe = (nx & P[echo]).sum() / n
        tl = A.trade_log(v, (nx.astype(np.int8) * sgn).astype(np.int8), "on")
        print(f"{side} trigger cat {cat}: n {n} P(echo) {pe:.3f} E1 gross {tl['gross'].mean()*1e4:.1f}")
    # earnings-day triggers (release known at d0 open or after d0 close?)
    g = P[trig]; nx = (A._lag(g.astype(np.int8)) > 0) & inwin[:, None]
    for lab, m in [("earnings at d0 open", A._lag(earn.astype(np.int8)) > 0), ("earnings tonight (d0+1)", earn)]:
        x = nx & m
        tl = A.trade_log(v, (x.astype(np.int8) * sgn).astype(np.int8), "on")
        print(f"{side} {lab}: n {x.sum()} P(echo) {(x & P[echo]).sum()/max(x.sum(),1):.3f} E1 {tl['gross'].mean()*1e4:.1f}")
