"""F418: which fills of the standard order are worth having? Four permissions on one stream (F414's order at 2.5 units), one count of cuts.

**FA-05, who came to whom.** A bid is hit because the stock fell to it (*served*: somebody was in a hurry) or because the sector rose and lifted the bid
to a stock that stood still (*lifted*: nobody wanted anything; the stock is late or the yardstick is wrong). Ranks 1-200. Label when the order is
sent, only if the last price is already one unit from fair value on the order's side: share = the sector's part of that distance; served <= 1/2 < lifted.
Forecast (truth critic, fixed): *served* is better, 8 at 2.5. **Dead** if the labels differ by under 4.

**RG-05, the index is still.** An index on the move runs through resting orders. Ranks 1-200; only while SPY's move over the last 30 minutes is
under half its normal unit (the truth critic's repair: the state is the index's present speed, not its distance from the open; no second step). Control:
speed over 1 unit; rival: distance since the open under 0.3 units. Forecast 8 at 2.3, 4,000 a year. **Dead** if still isn't 1.5 times the rest.

**PX-07, after the storm.** Sessions on which SPY moved over 1.5 units from 10:00 to 13:00, 13:00-15:15, ranks 1-1000, the unit scaled by *today's* residual
variance since 10:00 over normal. Control: sessions with under 1.5. Headline: gain per bp of depth, which must be 1.5 times that of calm days. Forecast 6 at 2.4.

**PX-10, the peers' veto.** Ranks 1-1000. No order while the median residual (15 minutes, to the sector) of the 20 most correlated names is over 0.7 of its own norm (root mean
square over the last 20 sessions, this clock) in the direction of the coming fill. Control: only the vetoed orders. Forecast 4.4 at 2.2. **Dead** if kept less vetoed is under 2.

All: strict fills, one fill per name, side and session, at most 40 open, LL77's cancels.

**Result 2012-2017** (nine variants, no repair): **all dead.** Served -0.3 at 3.4, lifted -1.0. Index still 1.0 at 3.4, moving 4.1 (t 4.5): the story has the wrong sign (still less moving
-3.0, t -2.7). After a storm 0.5 at 3.6, calm days -0.5. Peers' veto: kept 1.6 at 3.5 (t 2.7), vetoed -1.1, difference 2.7 (t 3.7): true, above its kill line of 2, and
still under its cost. No bar: not for 2018-2021. The veto is worth keeping as a condition for other resting rules.
"""

from collections import deque

import numpy as np

from . import Spec, Variant, partial, ratio
from . import _rest6 as W

L = Spec(entry="limit")


def served(v, w):
    """Masks (served, lifted) for (buy, sell)."""
    o, s = ratio(v.last, v.avg) - 1, v.beta * v.fund[v.sec]
    gap = ratio(v.last, v.fair) - 1
    out = []
    for sd in (1, -1):
        with np.errstate(invalid="ignore", divide="ignore"):
            far = sd * -gap >= v.unit
            share = s / (s - o)
            out.append((far & (share <= 0.5), far & (share > 0.5)))
    return tuple(zip(*out, strict=True))


def peers(D, v, book):
    """``z(i, n)``: the median 15-minute residual of the 20 most correlated names over its usual size."""
    d, all_ = v.d, np.flatnonzero(D.top(2000)[v.d] & (D.sector[v.d] >= 0))
    p = W.last(
        np.where(D.m.data["volume"][d][all_] > 0, D.m.data["px"][d][all_], np.nan).astype(
            np.float64
        )
    )
    r = W.moved(p, v.ts, 15)
    s = W.moved(v.ep.last, v.ts, 15)[v.at[D.sector[d, all_]]]
    r = r - np.nan_to_num(D.pre["beta_sec"][d, all_], nan=1.0)[:, None] * s
    r = np.vstack([r, np.full((1, v.ts.size), np.nan)])  # the last row: no such peer
    at = np.full(D.N, -1)
    at[all_] = np.arange(all_.size)
    i, o, _ = D.linked(np.full(v.cols.size, d), v.cols, "corr", 20)
    k = at[o] >= 0
    i, o = i[k], at[o[k]]
    tab = np.full((v.cols.size, 20), -1)
    tab[i, np.arange(i.size) - np.searchsorted(i, i)] = o
    med = lambda a, n: W.quietly(np.nanmedian, r[tab[a], n[:, None]], axis=1)  # noqa: E731
    size = np.full(D.N, np.nan)
    if len(book) >= 5:
        size = np.sqrt(W.quietly(np.nanmean, np.array(book), axis=0))
    a, n = np.meshgrid(np.arange(v.cols.size), np.arange(0, v.ts.size, 15), indexing="ij")
    now = np.full(D.N, np.nan)
    now[v.cols] = W.quietly(np.nanmean, med(a.ravel(), n.ravel()).reshape(a.shape) ** 2, axis=1)
    book.append(now)
    return lambda i, n: med(i, n) / size[v.cols][i] if i.size else np.zeros(0)


def order(
    D, k=2.5, lo=0, top=200, gate=None, start=30, stop=345, today=False, fill="strict", most=40
):
    book = deque(maxlen=20)

    def make(v):
        on, sel, late, unit = W.calm(v), None, None, v.unit
        if gate in ("storm", "no storm"):  # known at 13:00
            z = abs(v.sp[0, 210] / v.sp[0, 30] - 1) / np.sqrt(v.cs[0, 210] - v.cs[0, 30])
            if not (z > 1.5 if gate == "storm" else z <= 1.5):
                return None
        if today:
            f = W.fives(v)
            a = np.cumsum(np.nan_to_num(f.res[6:]) ** 2, axis=0)
            b = np.cumsum(f.sd[6:] ** 2, axis=0)
            unit = unit * np.sqrt(ratio(a, b))[v.ts // 5 - 7].T
        w = k * unit
        speed = np.abs(W.moved(v.sp, v.ts, 30)[0]) / W.sig(v.cs, v.ts, 30)[0]
        gone = np.abs(v.sp[0, v.ts] / v.D.opening("open", 30)[v.d, D.etf["SPY"]] - 1) / np.sqrt(
            v.cs[0, v.ts]
        )
        if gate == "still":
            on &= speed < 0.5
        elif gate == "moving":
            on &= speed > 1
        elif gate == "near open":
            on &= gone <= 0.3
        elif gate in ("served", "lifted"):
            sel = served(v, w)[gate == "lifted"]
        elif gate in ("veto", "vetoed"):
            z = peers(D, v, book)

            def late(i, n, sd):
                q = -sd * z(i, n)  # over 0.7: the peers moved the way the fill will come
                return q > 0.7 if gate == "vetoed" else q <= 0.7

        J = v.cols.size
        return W.rest(D, v.d, v.tp, v.cols, v.ts, v.fair * (1 - w), v.fair * (1 + w), v.fair, v.fair, on, sel=sel, late=late,
                      fill=fill, most=most, depth=w * 1e4, speed=np.broadcast_to(speed, (J, v.ts.size)),
                      gone=np.broadcast_to(gone, (J, v.ts.size)))  # fmt: skip

    return W.bands(D, make, lo, top, start, stop)


P = {"top": 1000}
LATE = {"top": 1000, "start": 210, "today": True}
VARIANTS = [
    Variant("FA-05", "main: served", partial(order, gate="served"), L, minutes=True),
    Variant("FA-05", "control: lifted", partial(order, gate="lifted"), L, minutes=True),
    Variant("RG-05", "main: the index is still", partial(order, gate="still"), L, minutes=True),
    Variant("RG-05", "control: the index moves", partial(order, gate="moving"), L, minutes=True),
    Variant("RG-05", "rival: the index is where it opened", partial(order, gate="near open"), L, minutes=True),
    Variant("PX-07", "main: after a large move of the index", partial(order, gate="storm", **LATE), L, minutes=True),
    Variant("PX-07", "control: no large move", partial(order, gate="no storm", **LATE), L, minutes=True),
    Variant("PX-10", "main: peers stand still", partial(order, gate="veto", **P), L, minutes=True),
    Variant("PX-10", "control: peers moved the same way", partial(order, gate="vetoed", **P), L, minutes=True),
]  # fmt: skip
DIFFS = [
    ("FA-05 main: served", "FA-05 control: lifted"),
    ("RG-05 main: the index is still", "RG-05 control: the index moves"),
    ("PX-07 main: after a large move of the index", "PX-07 control: no large move"),
    ("PX-10 main: peers stand still", "PX-10 control: peers moved the same way"),
]
