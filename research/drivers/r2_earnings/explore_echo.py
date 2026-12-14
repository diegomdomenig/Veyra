import polars as pl, numpy as np
from datetime import date
from veyra.research.intraday.alphas import r2_earnings as R, auction as A
pl.Config.set_tbl_rows(60); pl.Config.set_tbl_cols(20); pl.Config.set_tbl_width_chars(200)
v = A.View()
arts = R.analyst_articles(date(2010, 1, 1), date(2019, 12, 31))
arts.write_parquet(R.ROOT / "analyst_articles.parquet")
jv = R.jev_scores(date(2011, 12, 1), date(2019, 12, 31))
print("jev rows", jv.height)
P = R.echo_panels(v, arts, jv)
np.savez_compressed(R.ROOT / "echo_panels.npz", **{k: P[k] for k in ["neg_day", "pos_day", "dn_open", "up_open", "cut_open", "raise_open", "jneg", "jpos"]})
inwin = (v.dates >= np.datetime64("2012-01-01")) & (v.dates <= np.datetime64("2019-12-31"))
nxt = lambda x: A._lag(x.astype(np.int8)) > 0  # row d0+1 holds d0's flag
for side, trig, echo, echo2 in [("down", "neg_day", "dn_open", "cut_open"), ("up", "pos_day", "up_open", "raise_open")]:
    t = nxt(P[trig]) & inwin[:, None]
    n = t.sum()
    pe = (t & P[echo]).sum() / n
    pe2 = (t & (P[echo] | P[echo2])).sum() / n
    m = v.member & inwin[:, None]
    base = (m & P[echo]).sum() / m.sum()
    jtrig = nxt(P["jneg" if side == "down" else "jpos"]) & inwin[:, None] & ~t & m
    basej = (jtrig & P[echo]).sum() / jtrig.sum()
    # big move without Jev article
    dsf = A._lag(P["dsf"])
    with np.errstate(invalid="ignore"):
        bigmove = ((dsf <= -3) if side == "down" else (dsf >= 3)) & m & ~t
    baseb = (bigmove & P[echo]).sum() / bigmove.sum()
    print(f"{side}: triggers {n} ({n/inwin.sum():.2f}/day); P(echo rating) {pe:.3f}; P(rating or PT) {pe2:.3f}; base all member-days {base:.4f}; Jev-article days w/o 3sig {basej:.4f}; 3sig move w/o Jev {baseb:.4f} (n {bigmove.sum()})")
sigs = R.echo_signals(v, P)
def quick(name, leg, s):
    tl = A.trade_log(v, s, leg)
    dm = tl.group_by("session").agg(pl.col("gross").mean())["gross"]
    t = dm.mean() / (dm.std() / np.sqrt(len(dm)))
    print(f"{name}: n {tl.height} ({tl.height/inwin.sum():.2f}/d) gross {tl['gross'].mean()*1e4:.1f} t {t:.2f}")
for k, (leg, s) in sigs.items():
    quick(k, leg, s)
