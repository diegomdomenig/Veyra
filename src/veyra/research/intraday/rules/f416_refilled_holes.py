"""F416 (WC-04): the empty book has no opinion. Rest on both sides of a stock that had a hole and a spike today, both refilled.

**Story.** A stock whose price fell into a hole *and* shot into a spike today, both refilled within minutes, has a thin book; neither was
information, or it would have stayed. The next careless market order digs the next hole. Such stocks have 3-4 times as many further dips (counted by the
pair and by both critics); whether they are refilled as often as other dips is the question.

**Rule.** 5-minute residuals against the sector fund. *Day unit*: normal deviation of the half hour times today's median ratio of |residual| to it (over
0.6745), buckets so far. *Hole*: a bucket's lowest price-eligible trade 4 day units under its start (less the fund's part), 60% refilled by the end of the next bucket; *spike*: the mirror. From ten
minutes after both are complete, 10:30-15:15, ranks 1-1000, no story or 8-K since the previous close, no jump of SPY in 30 minutes: rest a buy
and a sell, each minute anew, at the **larger of 3 of LL77's deviations and 6 day units** from LL77's fair value. A fill ends the name's day. At most 15 open;
nothing new while more than 40% of the names are in the state (a market event). Out: resting at the fair value of the fill, else the closing auction.

**Editing.** Both critics found that 6 day units are only 1.7-1.9 of LL77's deviations, where LL77 earned nothing: the practice critic's deeper limit is
taken, with the truth critic's two caps. His limit of 40 names doesn't fit our count (no returns): a tenth of the names are in the state at noon, a
quarter at the close, so it would have left six orders a year; the cap is a share.

**Controls.** (1) Same rule and depth in names without a hole or spike so far today. (2) The same, only names that were in the state on one of the last 20
sessions: is it the name or the day?

**Forecast**, before pricing: 6 gross at 2.3, 2,500 fills a year. **Dead** if main is not 2 above control (1) and 2 above its cost.

**Result 2012-2017** (five variants, no repair): **dead.** Main 2.4 at 3.7 (t 1.2, 3,715 fills); no hole so far 3.2 (t 2.3); the same names on other days 2.2. More dips, not
better ones: plain fat tails. No bar: not for 2018-2021.
"""

import numpy as np

from . import Spec, Variant, partial, ratio
from . import _rest6 as W

L = Spec(entry="limit")


def state(v):
    """(J, T) minute at which the first hole, the first spike were complete (999: not yet known), and the day unit."""
    f = W.fives(v)
    q = np.abs(ratio(f.res, f.sd)) / 0.6745
    K, J = q.shape
    unit = np.full((K, J), np.nan)
    for k in range(5, K):  # known at the end of bucket k
        unit[k] = W.quietly(np.nanmedian, q[1 : k + 1], axis=0) * f.sd[k]
    when = []
    for sd, ext in ((1, f.low), (-1, f.high)):
        t = np.full(J, 999.0)
        for k in range(6, 76):
            with np.errstate(invalid="ignore"):
                dip = sd * (ratio(ext[k], f.start[k]) - 1 - f.part[k])
                hit = dip <= -4 * unit[k - 1]
                gap = sd * (f.start[k] - ext[k])
                a = sd * (f.end[k] - ext[k]) >= 0.6 * gap
                b = sd * (f.end[k + 1] - ext[k]) >= 0.6 * gap
            c = np.where(a, 5 * (k + 1), 5 * (k + 2))
            t = np.where(hit & (a | b), np.minimum(t, c), t)
        when.append(t)
    return when[0], when[1], W.known(unit, v.ts)


def holes(D, need="both", k=3.0, units=6.0, crowd=0.4, most=15, fill="strict"):
    """``need``: ``both`` a hole and a spike; ``one`` only one of them; ``none``; ``name``: none today, but in the state on
    one of the last 20 sessions."""
    past = np.full((21, D.N), False)

    def make(v):
        h, s, du = state(v)
        done = np.where((h < 999) & (s < 999), np.maximum(h, s), 999)
        ts = v.ts
        inn = done[:, None] + 10 <= ts
        first = np.minimum(h, s)[:, None]
        old = past[:20].any(axis=0)[v.cols]
        past[1:] = past[:-1].copy()
        past[0] = False
        past[0, v.cols[done < 999]] = True
        if need == "both":
            use = inn & (inn.mean(axis=0) <= crowd)
        elif need == "one":
            use = (first + 10 <= ts) & (done[:, None] > ts)
        else:
            use = first > ts
            if need == "name":
                use &= old[:, None]
        on = use & W.calm(v, None)
        w = np.fmax(k * v.unit, units * du)
        lim = v.fair * (1 - w), v.fair * (1 + w)
        return W.rest(D, v.d, v.tp, v.cols, ts, *lim, v.fair, v.fair, on, fill=fill, most=most,
                      one="name", depth=w * 1e4, units=ratio(w, v.unit), crowd=np.broadcast_to(inn.mean(axis=0), w.shape))  # fmt: skip

    return W.bands(D, make, start=60)


VARIANTS = [
    Variant("WC-04", "main: after a refilled hole and a refilled spike", holes, L, minutes=True),
    Variant("WC-04", "control: no hole, no spike so far", partial(holes, need="none"), L, minutes=True),
    Variant("WC-04", "control: names of the last 20 sessions, none today", partial(holes, need="name"), L, minutes=True),
    Variant("WC-04", "after one of them only", partial(holes, need="one"), L, minutes=True),
    Variant("WC-04", "minute average through the limit", partial(holes, fill="vwap"), L, minutes=True),
]  # fmt: skip
DIFFS = [
    ("WC-04 main: after a refilled hole and a refilled spike", "WC-04 control: no hole, no spike so far"),
    ("WC-04 main: after a refilled hole and a refilled spike", "WC-04 control: names of the last 20 sessions, none today"),
]  # fmt: skip
