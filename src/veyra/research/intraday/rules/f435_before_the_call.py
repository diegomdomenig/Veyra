"""F435 (round 6; EA-07, TR-04): the wait before a results call, entered by a resting order, and left by what the call says.

Story. Between the first digestion of the results and the call the company is silent and the price drifts on nerves; the call
resets it. NE6 went against the drift (1.5 units from 09:45) five minutes before calls from 10:30 on, out an hour into the
call: 21.4 (t 4.4; 5.8 where the call was over), but at 16.7 of cost, two crossings of a wide spread. EA-07 rests instead:
an order to the news usually loses, but here the hour of the news is printed and the order is gone before it. TR-04 keeps the position when
the call then confirms it (NE1's drift) and so pays one spread for two effects.

EA-07. Results before 09:25, call 10:30-15:00. In the last hour before it, never before 10:15, a buy 1.5 units below and a sale
1.5 units above the 09:45 price moved by beta x sector ETF, renewed every five minutes; where the price is already past
that level the order rests at the last price. The first fill ends the orders, and so does an item of the company's own; the last order dies five
minutes before the call. Main: out at market an hour into the call (NE6's exit, the tested one).
TR-04. At market five minutes before the call, against a drift of 1.5 units. 45 minutes into the call: hold to the closing auction if the call's move
has our sign and so had the move from the last close to 09:45; else leave at market.

Editor's choices. The truth critic's order (NE6's own threshold, last hour) over 2.5 units from 09:50, which fills on digestion; the practice critic's
moving fair price and exit. TR-04 without the jump-in-trades check (it doesn't select) and in all ranks, ranks shown apart.

Control. Reporters whose call is over, same clock.
Forecast 10 at 6 (EA-07), 20 at 15 (TR-04). Kills EA-07: under 6, under half of the market entry, or the control earns half as
much. Kills TR-04: under its cost, or the stayers earn under 5 after minute 45.

Seen in 2012-2017 (eight variants priced; the control of the combined rule was added after the first seven; an order now lives four
minutes of five, because the look-ahead test caught the fifth being read a minute early). At market 20.5 at 16.7; EA-07 18.3 at 11.3
(control 2.4), held to the auction 16.1 at 5.9; EA-07 with TR-04's exit 24.7 at 9.9 (t 5.1; control 2.9), in ranks 1-1000 27.3 at
7.7, 21.0 without its six best days; TR-04 at market 24.6 at 15.4 (control 5.7). Half the fills were orders whose level the price had
passed within the first minute: they are charged a market order's cost.

Bar for 2018-2021, set after 2012-2017 had been seen. The combined rule ("resting order, held to the auction only if the call agrees")
carries the decision: at least 13 gross, at least 9 more than its control, and ranks 1-1000 together at least 12. EA-07's
main and TR-04 are reported beside it, over their cost or not."""

import numpy as np
import polars as pl

from . import Spec, Variant, partial, sector
from . import _calls6 as K
from . import _events as E

TOL = 1e-6


def _px(D, d, j, t):
    return D.px[d, np.asarray(t) // 5 - 1, j].astype(np.float64)


def _news(D, d, j, a, b):
    """Rows with an item of their own in (a, b]."""
    E.own_news(D, d[:0], j[:0], 0, K.KINDS)
    q = D.__dict__[f"_own_{K.KINDS}"]
    cell = (d * D.N + j) * 10_000 + 8_000
    return np.searchsorted(q, cell + b + 1) > np.searchsorted(q, cell + a + 1)


def _leave(D, d, j, c, side, how):
    """The minute to leave: ``hour`` into the call; ``call``: at minute 45, or the auction if the call agrees."""
    if how == "hour":
        return c + 60
    if how == "close":
        return np.full(d.size, 390)
    r = E.move(D, d, j, c, c + 45)[0]
    b = E.move(D, d, j, np.full(d.size, -1), np.full(d.size, 15))[0]
    with np.errstate(invalid="ignore"):
        stay = (r * side > 0) & (b * side > 0)
    return np.where(stay, 390, c + 45)


def market(D, who="call", z=1.5, leave="hour"):
    d, j, c = K.callers(D, who, 60, 330)
    r, u, _ = E.move(D, d, j, np.full(d.size, 15), c - 5)
    with np.errstate(invalid="ignore"):
        k = E.member(D, d, j) & (np.abs(u) >= z)
    d, j, c, s = d[k], j[k], c[k], -np.sign(r[k])
    return D.frame(d, j, c - 5, s, exit_t=_leave(D, d, j, c, s, leave), k_c=c, k_z=np.abs(u[k]))


def rest(D, who="call", z=1.5, leave="hour"):
    d, j, c = K.callers(
        D, who, 60, 330, by=45
    )  # the hour of the call must be known before the first order
    n = E.member(D, d, j)
    d, j, c = d[n], j[n], c[n]
    unit = np.full(d.size, np.nan)
    for q in np.unique(c):  # from the sessions before only
        i = c == q
        unit[i] = D.vol(15, int(q) - 5, resid=True)[d[i], j[i]]
    s = D.sector[d, j]
    b = np.where(s >= 0, D.pre["beta_sec"][d, j], np.nan)
    e = np.where(np.isfinite(b), s, D.etf["SPY"])
    b = np.where(np.isfinite(b), b, np.nan_to_num(D.pre["beta"][d, j], nan=1.0))
    p0, e0 = _px(D, d, j, np.full(d.size, 15)), _px(D, d, e, np.full(d.size, 15))
    lo, hi = np.asarray(D.m.low[d, j], np.float64), np.asarray(D.m.high[d, j], np.float64)
    a = np.maximum(45, c - 60)
    live = np.isfinite(p0) & np.isfinite(e0) & np.isfinite(unit) & (unit > 0)
    m, out = np.arange(390), []
    for step in range(11):
        t = a + 5 * step
        i = np.flatnonzero(live & (t < c - 5))
        if not i.size:
            break
        i = i[~_news(D, d[i], j[i], a[i], t[i])]
        still = np.zeros(d.size, bool)
        still[i] = True
        live &= still
        last = _px(D, d[i], j[i], t[i])
        fair = p0[i] * (1 + b[i] * (_px(D, d[i], e[i], t[i]) / e0[i] - 1))
        end = np.minimum(
            t[i] + 4, c[i] - 6
        )  # the next order is decided at t + 5, on minutes to t + 4
        win = (m >= t[i][:, None] + 1) & (m <= end[:, None])
        for side in (1, -1):
            lim = side * np.minimum(side * fair * (1 - side * z * unit[i]), side * last)
            ok = np.isfinite(lim)
            k = i[ok]
            out.append(D.frame(d[k], j[k], t[k], np.full(k.size, side), limit=lim[ok], expire=end[ok],
                               exit_t=_leave(D, d[k], j[k], c[k], np.full(k.size, side), leave),
                               k_c=c[k], k_gone=(side * (fair * (1 - side * z * unit[i]) - last) > 0)[ok]))  # fmt: skip
            with np.errstate(invalid="ignore"):
                h = (
                    lo[i] < lim[:, None] * (1 - TOL)
                    if side > 0
                    else hi[i] > lim[:, None] * (1 + TOL)
                )
            live[i[(h & win).any(axis=1)]] = False  # filled: seen before the next order goes out
    return pl.concat(out) if out else D.frame([], [], 0, [], limit=[], expire=[], exit_t=[])


def M(**kw):
    return sector(partial(market, **kw))


def L(**kw):
    return sector(partial(rest, **kw))


OUT, REST = Spec(exit="minute"), Spec(entry="limit", exit="minute")
VARIANTS = [
    Variant("NE6", "base: at market five minutes before the call, out an hour into it", M(), OUT),
    Variant("EA-07", "main: resting order in the last hour before the call, out an hour into it", L(), REST, minutes=True),
    Variant("EA-07", "control: call already over, same clock", L(who="early"), REST, minutes=True),
    Variant("EA-07", "out in the closing auction", L(leave="close"), REST, minutes=True),
    Variant("EA-07", "resting order, held to the auction only if the call agrees", L(leave="call"), REST, minutes=True),
    Variant("EA-07", "control: the same with a call already over", L(leave="call", who="early"), REST, minutes=True),
    Variant("TR-04", "main: at market, held to the auction only if the call agrees", M(leave="call"), OUT),
    Variant("TR-04", "control: call already over, same clock", M(leave="call", who="early"), OUT),
]  # fmt: skip
DIFFS = [
    ("EA-07 resting order, held to the auction only if the call agrees",
     "EA-07 control: the same with a call already over"),
    ("EA-07 main: resting order in the last hour before the call, out an hour into it",
     "EA-07 control: call already over, same clock"),
    ("TR-04 main: at market, held to the auction only if the call agrees",
     "TR-04 control: call already over, same clock"),
]  # fmt: skip
