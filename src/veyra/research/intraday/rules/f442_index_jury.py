"""F442: SPY moved and the large stocks outside its index did not (ET-10); the Chair on stage (TR-10).

**ET-10.** *Story:* large stocks outside the S&P 500 don't get the index's orders. When SPY moves and they stay, a basket moved it, and the basket
is over in an hour. *Rule* (practice critic's, in units): every half hour 11:00-14:30, SPY's last 60 minutes beyond 1 unit; the jury is the mean
over companies above $5bn that are not in the (estimated, point-in-time) index of their hour less beta x SPY, cut at 3%; its residual against its own
last 60 sessions at that time beyond 0.75 deviations *behind* SPY's move: against SPY for 60 minutes, at most one position an hour.
*Controls:* the same with a jury of index members of the same size range (as many names, nearest in market value; if baskets are the
reason, members can't tell and must earn at least 2 less); the outsiders *ahead* of SPY by as much, same trade against SPY; TS21's average name
(beyond 2 deviations, 90 minutes: 2.8, t 2.1) with outsiders instead (truth critic's form). *Forecast:* 2-2.5 at 0.5.
*Dead* under 2, or within 1 of the members' jury.

**TR-10.** *Story:* the statement comes at 14:00, the questions at 14:30; the first reading goes on while somebody speaks. *Rule* (practice critic): each of
seven funds whose 14:00-14:30 move is over 1.5 units: followed at 14:30, out 15:15 at the market, one bet a day. *Variants:* the largest
fund alone; to 15:58. *Control:* 14:00 statements without a conference. The sign was turned after EV136 had lost with the other one in
these very years (13-20 days), so 2012-2017 can't confirm anything: about 100 trades, under the brief's floor of 150. *Dead* only if the
control does the same. **Counted: 102 trades on 20 days, so it was not priced on 2012-2017** (EV136 with the
sign turned stands for it: 26 to the close for the seven funds, 24 to 15:15 for SPY, on 13-20 days).
**Bar of TR-10 for 2018-2021, set after EV136's 2012-2017 had been seen:** at least 10 gross, above cost without the best two days, and right on more than half
of at least 25 days. The control has only the four meetings of 2018 without a conference: it can't decide.

**Result of ET-10 on 2012-2017** (5 variants priced): **failed**. 0.7 at t 0.8, cost 1.0, on 480 days; members say as much (1.0), without the six best days -0.2.
TS21's form 1.1 (t 0.7) with outsiders. No bar.
"""

import numpy as np

from . import Variant, at, hold, partial, ratio
from . import _calx as K
from . import _cross as X
from . import _funds6 as F
from .f154_fomc_path import ALL, press


def pick(D, who):
    """(D, N) the jury: companies over $5bn outside the index, or for each the member nearest to it in value."""
    key = f"_jury_{who}"
    if key not in D.__dict__:
        cap, big = D.pre["mcap"], D.top(2000)
        mem = K.sp500(D)
        out = big & ~mem & (cap > 5e9)
        if who == "members":
            y = np.zeros_like(out)
            for d in range(D.D):
                a = np.flatnonzero(big[d] & mem[d] & np.isfinite(cap[d]))
                if not a.size:
                    continue
                a = a[np.argsort(cap[d, a], kind="stable")]
                p = np.searchsorted(cap[d, a], np.sort(cap[d, out[d]]))
                free = np.ones(a.size, bool)
                for i in p:  # nearest free one above, else below
                    q = np.flatnonzero(free[i:])
                    n = i + q[0] if q.size else np.flatnonzero(free)[-1] if free.any() else -1
                    if n >= 0:
                        free[n] = False
                y[d, a[~free]] = True
            out = y
        D.__dict__[key] = out
    return D.__dict__[key]


def verdict(D, t, who):
    """(D,) mean beta-adjusted last hour of the jury over its own 60 sessions at that time, in deviations."""
    r = np.clip(D.resid(D.ret(t - 60, t), "SPY"), -0.03, 0.03)
    ok = pick(D, who) & np.isfinite(r)
    n = ok.sum(axis=1)
    m = np.where(n >= 15, ratio(np.where(ok, r, 0).sum(axis=1), n), np.nan)
    return X.zpast(m)


def jury(D, who="outsiders", behind=1, z=0.75, times=range(90, 301, 30)):
    """Against SPY when the jury is ``behind`` (-1: ahead of) its last hour."""
    c, out, free = D.etf["SPY"], [], np.zeros(D.D, np.int64)
    for t in times:
        s = ratio(D.ret(t - 60, t), D.vol(t - 60, t))[:, c]
        v = verdict(D, t, who) * np.sign(s) * -behind
        with np.errstate(invalid="ignore"):
            on = (np.abs(s) > 1) & (v > z) & (free <= t)
        free[on] = t + 60
        out.append(X.signal(D, "SPY", np.where(on, -s, 0), t))
    return X.join(D, out)


def average(D, who="outsiders", times=range(90, 301, 30)):
    """TS21's form: the jury beyond 2 deviations, SPY after it."""
    out = []
    for t in times:
        v = verdict(D, t, who)
        with np.errstate(invalid="ignore"):
            out.append(X.signal(D, "SPY", np.where(np.abs(v) > 2, v, 0), t))
    return X.join(D, out)


def largest(D, conf=True):
    """TR-10: of the funds that qualify, the one with the largest move alone."""
    x = press(D, names=ALL, side=1, conf=conf)
    if not x.height:
        return x
    s = np.abs(ratio(D.ret(270, 300), D.vol(270, 300)))
    d = np.searchsorted(D.dates, x["session"].to_numpy().astype(D.dates.dtype))
    col = {k: i for i, k in enumerate(D.ids)}
    j = np.array([col[q] for q in x["security_id"].to_list()])
    v = s[d, j]
    return x.filter(np.array([v[i] >= v[d == d[i]].max() for i in range(d.size)]))


H60 = hold(60, width=2, hedge=None)
Q = at(345, width=2, hedge=None)
VARIANTS = [
    Variant("ET-10", "main: outsiders behind SPY's hour, 60 minutes", jury, H60),
    Variant("ET-10", "control: members of the same size behind", partial(jury, who="members"), H60),
    Variant("ET-10", "control: outsiders ahead", partial(jury, behind=-1), H60),
    Variant("ET-10", "outsiders beyond 2 deviations, 90 minutes (TS21's form)", average, hold(90, width=2, hedge=None)),
    Variant("ET-10", "control: members, TS21's form", partial(average, who="members"), hold(90, width=2, hedge=None)),
    Variant("TR-10", "main: seven funds followed, 14:30-15:15", partial(press, names=ALL, side=1), Q),
    Variant("TR-10", "the largest fund alone", largest, Q),
    Variant("TR-10", "seven funds, to 15:58", partial(press, names=ALL, side=1), F.TAPE),
    Variant("TR-10", "control: no conference", partial(press, names=ALL, side=1, conf=False), Q),
]  # fmt: skip
DIFFS = [
    ("ET-10 main: outsiders behind SPY's hour, 60 minutes", "ET-10 control: members of the same size behind"),
    ("ET-10 main: outsiders behind SPY's hour, 60 minutes", "ET-10 control: outsiders ahead"),
    ("ET-10 outsiders beyond 2 deviations, 90 minutes (TS21's form)", "ET-10 control: members, TS21's form"),
    ("TR-10 main: seven funds followed, 14:30-15:15", "TR-10 control: no conference"),
]  # fmt: skip
