import polars as pl, numpy as np
from veyra.research.intraday.alphas import r2_earnings as R, auction as A
v = A.View()
Z = np.load(R.ROOT / "echo_panels.npz")
P = {k: Z[k] for k in Z.files}
P["dsf"] = A.day_so_far(v, "close")
with np.errstate(invalid="ignore"):
    P["z_cc"] = (v.ret - v.spy_cc[:, None]) / v.sig_cc
inwin = (v.dates >= np.datetime64("2012-01-01")) & (v.dates <= np.datetime64("2019-12-31"))
pmz = A.premarket_gap(v)
earn = np.asarray(v.ad.earn) > 0
zprev = A._lag(P["z_cc"])
def quick(name, leg, s):
    tl = A.trade_log(v, s, leg)
    if tl.height < 3:
        print(name, "n", tl.height); return
    dm = tl.group_by("session").agg(pl.col("gross").mean())["gross"]
    t = dm.mean() / (dm.std() / np.sqrt(len(dm)))
    yrs = tl.group_by(pl.col("session").dt.year()).agg(pl.col("gross").mean()).sort("session")["gross"].to_numpy() * 1e4
    print(f"{name}: n {tl.height} ({tl.height/inwin.sum():.2f}/d) gross {tl['gross'].mean()*1e4:.1f} t {t:.2f} yrs+ {(yrs>0).sum()} {np.round(yrs,1)}")
i8 = lambda m, s: (m.astype(np.int8) * s).astype(np.int8)
nd = A._lag(P["neg_day"].astype(np.int8)) > 0
with np.errstate(invalid="ignore"):
    for side, op, trig in [("down", "dn_open", nd), ("up", "up_open", A._lag(P["pos_day"].astype(np.int8)) > 0)]:
        sgn = -1 if side == "down" else 1
        o = P[op] & v.member
        prompted = o & ((zprev * sgn <= -2) | trig)     # previous day moved the same way as... (down: big down move)
        # for downgrades prompted = after a big down day; for upgrades after a big up day
        prompted = o & ((zprev * sgn >= 2) | trig)
        calm = o & (np.abs(zprev) < 2) & ~earn & ~(A._lag(earn.astype(np.int8)) > 0)
        rev = o & (zprev * sgn <= -2)  # rating against the previous day's move
        quick(f"{side} all, follow rating", "id", i8(o, sgn))
        quick(f"{side} prompted (prev day >=2sig same dir), follow", "id", i8(prompted, sgn))
        quick(f"{side} calm (E3), follow", "id", i8(calm, sgn))
        quick(f"{side} contrarian (prev day >=2sig opposite), follow", "id", i8(rev, sgn))
        quick(f"{side} earnings at open, follow", "id", i8(o & earn, sgn))
        for lab, m in [("prompted", prompted), ("calm", calm)]:
            quick(f"{side} {lab} gap>2 agrees, follow gap", "id", i8(m & (pmz * sgn > 2), sgn))
            quick(f"{side} {lab} gap within 1, follow rating", "id", i8(m & (np.abs(pmz) < 1), sgn))
        # E3 with agreeing gap
        quick(f"{side} E3 & gap agrees >=1", "id", i8(calm & (pmz * sgn >= 1), sgn))
        quick(f"{side} E3 & gap disagrees or flat", "id", i8(calm & ~(pmz * sgn >= 1), sgn))
        # E1 alternative: overnight after trigger and echo arrived (ex post diagnostic only)
        quick(f"{side} E1 overnight when echo arrived (ex post)", "on", i8(trig & P[op], sgn))
        quick(f"{side} E1 overnight when no echo (ex post)", "on", i8(trig & ~P[op], sgn))
