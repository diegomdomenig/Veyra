"""F448 (round 6; BG-04): fifteen free minutes. The closing habit of calm giants, entered by resting orders.

Story: clients whose benchmark is the close trade the rest of their orders in the last quarter of an hour, every day in the same direction
for weeks. Before 15:45 nothing happens, so a resting order gives nothing away.

Rule: ranks 1-200 with a daily deviation up to 1.5%, volume to 15:30 up to 1.5 times normal. Signal: mean return of 15:30-16:00 over the last 20
sessions less the sector's (FL7). Main list (practice critic): names where the past auctions' side and size (PF13) point the same way; the 10
highest bought, the 10 lowest sold. One limit half the name's usual quoted spread (last three monthly samples) better than the 15:30 price, live
15:31-15:40; what is not filled is crossed 15:42-15:43. Out in the closing auction, so the closing order can be in by 15:44. SPY at the daily beta on
the net. The two parts are priced apart; the ticket is their average by dollars.
Control: the same names crossed at 15:30 (the old order); crossed at 15:42 (says what the fills cost in selection).
Clock: NYSE takes closing orders and shows the first imbalance at 15:45 in these years, Nasdaq at 15:50 (``calendar.CUTOFFS``). If the drift is the client's
rest, or the answer to the message, it starts five minutes later in Nasdaq names. The control list is priced to 15:45 and to 15:50; ``nasdaq`` splits it.

Forecast: 2.2 gross for the old order at 2.7; the resting ticket 2.1 at 1.9. Dead if filled names earn less than half of the crossed ones, or the ticket is
not above its cost, or its net is not above the old order's. Net 0.2-0.7: thin, and only as good as the fill model.

Written before any result of this module was seen (2026-12-23).

Results of 2012-2017 (after 2012-2017 had been seen). The habit is true (1.8 crossed at 15:30, t 17.6; every year 1.5-2.3) and too small for every ticket: filled
1.3, not filled 1.6, together 1.4 gross; cost 2.9 and 4.0, of which 1.0 is a hedge sent fill by fill. Without a hedge 1.4 at 2.1 against 1.8 at 2.9 for the
old order: patience saves 0.4 net and stays below cost. Dead as a trade by its own line. A third of the "filled" orders had been passed by the price
before they were live and paid the market. The clock does not fit either: to 15:45 the names gain 0.3 on NYSE and 0.2 on Nasdaq, to 15:50 0.6 and 0.8,
so the drift does not start later on Nasdaq.
Bar for 2018-2021: none. Use: a free tilt for positions that are open at 15:30 anyway (BG-09)."""

import numpy as np

from . import Spec, Variant, at, partial, sector_rel
from . import _close6 as C
from . import _r4night as N
from .f218_same_buyer import auctions, half_hour

T, END, CROSS = 360, 370, 372


def listed(D, both=True, n=10, top=200, calm=0.015):
    """(D, N) +1 the ``n`` highest, -1 the ``n`` lowest habits among calm giants."""
    key = f"_c6_calm_{both}"
    if key not in D.__dict__:
        ok = D.top(1000) & ~D.early[:, None]
        h = sector_rel(D, half_hour(D), ok)
        with np.errstate(invalid="ignore"):
            use = (
                D.top(top) & ok & (D.pre["sigma"] <= calm) & (D.rvol(0, T) <= 1.5) & np.isfinite(h)
            )
            if both:
                use &= np.sign(sector_rel(D, auctions(D), ok)) == np.sign(h)
        x = np.zeros((D.D, D.N))
        for sg in (1, -1):
            v = np.where(use & (np.sign(h) == sg), np.abs(h), -np.inf)
            o = np.argsort(-v, axis=1, kind="stable")[:, :n]
            k = np.zeros(x.shape, bool)
            np.put_along_axis(k, o, np.isfinite(np.take_along_axis(v, o, axis=1)), axis=1)
            x[k] = sg
        D.__dict__[key] = x
    return D.__dict__[key]


def _limit(D, x):
    """Sessions, columns, sides and limits of the list ``x``."""
    d, j = np.nonzero(x)
    s, half = x[d, j].astype(int), C.spread(D)[d, j] / 2
    lim = D.price(T)[d, j] * (1 - s * half)
    k = np.isfinite(lim)
    return d[k], j[k], s[k], lim[k]


def rest(D, **kw):
    """The orders that rest from 15:31 to 15:40."""
    d, j, s, lim = _limit(D, listed(D, **kw))
    return D.frame(
        d, j, T, s, limit=lim, expire=np.full(d.size, float(END)), beta=N.beta_day(D)[d, j]
    )


def missed(D, **kw):
    """Those not filled by 15:40, by the engine's own test: crossed at 15:42."""
    d, j, s, lim = _limit(D, listed(D, **kw))
    lo, hi, v = (
        np.asarray(D.m.data[f][d, j, T + 1 : END + 1], np.float64)
        for f in ("low", "high", "volume")
    )
    with np.errstate(invalid="ignore"):
        hit = np.where(
            s[:, None] > 0, lo < lim[:, None] * (1 - 1e-6), hi > lim[:, None] * (1 + 1e-6)
        ) & (v > 0)
    k = ~hit.any(axis=1)
    return D.frame(d[k], j[k], CROSS, s[k], beta=N.beta_day(D)[d[k], j[k]])


def cross(D, t=T, **kw):
    """The same names (those with a limit) at the market at ``t``."""
    d, j, s, _ = _limit(D, listed(D, **kw))
    return D.frame(
        d, j, t, s, beta=N.beta_day(D)[d, j], nasdaq=(D.pre["cutoff"][d, j] == 950).astype(int)
    )


W = {"width": 2}
VARIANTS = [
    Variant("BG-04", "main: rested 15:31-15:40, filled, to the close", rest, Spec(entry="limit", **W)),
    Variant("BG-04", "main: not filled, crossed at 15:42", missed, Spec(**W), minutes=True),
    Variant("BG-04", "control: all crossed at 15:30", cross, Spec(**W)),
    Variant("BG-04", "control: all crossed at 15:42", partial(cross, t=CROSS), Spec(**W)),
    Variant("BG-04", "clock: 15:30 to 15:45", cross, at(375, width=1)),
    Variant("BG-04", "clock: 15:30 to 15:50", cross, at(380, width=1)),
    Variant("BG-04", "all crossed at 15:30, past auctions not asked", partial(cross, both=False), Spec(**W)),
]  # fmt: skip

DIFFS = [
    ("BG-04 main: rested 15:31-15:40, filled, to the close", "BG-04 control: all crossed at 15:42"),
    ("BG-04 control: all crossed at 15:42", "BG-04 control: all crossed at 15:30"),
]  # fmt: skip
