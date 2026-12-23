"""F425 (round 6; FA-07, FH-01): heavy opening auctions without news, sorted by surprise and by siblings.

LL58 (daily z over 2.5, auction over 1.5 times normal, no article: 52.5 at 13.1 from 09:35 to 10:30, 134 a year) is
the yardstick. Both ideas ask *which* heavy prints were blind orders, so that smaller gaps can be traded too.

**FA-07, nobody expected it.** An order collected overnight and executed in one print ends with that print. It
moves the price only if it surprises: expiry Fridays are 5 to 15 times normal and earn nothing (FL33). Surprise ``s`` =
the auction's volume over its usual one, over the same ratio's median among names of that size that morning.
*Rule:* ranks 1-1000, no article or 8-K since the close, gap less beta x the sector fund's over 2 daily
volatilities, ``s`` of 2 or more: against the gap at 09:35, out at 10:30 (the order is gone, so the way back is
short; the close, cheaper by 3, is a variant). The thesis asked for 1.5 volatilities; both critics for 2.
*Control:* the same gap with ``s`` under 1.2. Also ``s`` between 1.2 and 2: the gain must rise
with ``s``. (Prints heavy by the plain ratio that the morning explains are only 113 in six years: not priced.)
*Forecast* 28 at 13, 180 a year.
*Dead* if under 20 or not 15 above the control.

**FH-01, the lonely print.** Somebody sent a big order blind, or there is news nobody labelled. Neighbours know: a blind
order leaves its siblings alone. *Rule:* ranks 1-1000, auction over 1.5 times normal, gap over 1 daily volatility, printed
by 09:33, no article or 8-K, not on expiry, review or Russell days, normal spread of the first half hour under 8 bp.
Witness at 09:36: the twin (residual correlation over 0.6 in 60 sessions), else the median of the five closest siblings,
at least three open. Lonely = the witness's gap (in daily volatilities, same direction) under a quarter of the
name's. Against the gap at 09:45, at most 10 a day, largest first, out in the closing auction (the truth critic's exit:
CF39's fades earn most after the first half hour, and the auction is cheap); 10:30 is a variant. *Control:* shared
prints, witness over half of the gap. *Forecast* 9 at 5.5, 390 a year. *Dead* if lonely less shared is under 6 or gross under 9.
Bands of the gap (1-1.5, 1.5-2.5, over 2.5) are reported from the main run: if only the last pays, this is LL58.

**Verdict after 2012-2017 had been seen (seven variants priced).** Both are dead by the lines above. FA-07: 36.9 (t 3.8) at 14.1, but
30.0 under a surprise of 1.2 and 11.9 between: no slope, the difference is 6.9 (t 0.8). What pays is the size of the gap (52.1 beyond 2.5
volatilities, LL58's own cell; 19.6 at 14.8 from 2 to 2.5, and the quote sample puts the 09:35 half-spread 1 bp above the model's).
FH-01: 7.4 (t 3.1) at 7.4, shared prints -1.5: the sort has the right sign (8.9, t 1.1) but the trade earns its cost and no more.
**Bar for 2018-2021, if they are looked at all the same:** FA-07 main over 25 and 15 above the control; FH-01 main over 10 and 6 above
shared prints.
"""

import numpy as np

from . import Spec, Variant, at, partial, sector
from . import _open6 as O


def surprise(D, z=2.0, lo=2.0, hi=np.inf, top=1000):
    """At 09:35: against no-news gaps over ``z`` daily volatilities on an auction whose surprise ``s`` is in
    [lo, hi)."""
    p = O.prints(D, 5)
    with np.errstate(invalid="ignore"):
        ok = (np.abs(p["z"]) > z) & (p["s"] >= lo) & (p["s"] < hi) & D.top(top)
    d, j = np.nonzero(ok)
    q = D.news_count(d, j, None, 5) == 0
    d, j = d[q], j[q]
    return D.frame(d, j, 5, -np.sign(p["g"][d, j]), z=p["z"][d, j], ratio=p["v"][d, j], surprise=p["s"][d, j],
                   crowded=O.crowded_day(D)[d])  # fmt: skip


def lonely(D, lo=-np.inf, hi=0.25, z=1.0, heavy=1.5, top=1000, spread=4e-4, most=10):
    """At 09:45: against no-news gaps over ``z`` daily volatilities on a heavy auction whose witness moved
    between ``lo`` and ``hi`` of the gap in its direction."""
    p = O.prints(D, 6)
    with np.errstate(invalid="ignore"):
        ok = (np.abs(p["z"]) > z) & (p["v"] > heavy) & D.top(top) & (D.at_open["open_t"] <= 3)
        ok &= O.normal_spread(D, 0) < spread
    ok &= ~O.crowded_day(D)[:, None]
    d, j = np.nonzero(ok)
    q = D.news_count(d, j, None, 15) == 0
    d, j = d[q], j[q]
    w, n = O.witness(D, d, j, p["z"])
    share = w / p["z"][d, j]
    with np.errstate(invalid="ignore"):
        q = (share >= lo) & (share < hi)
    d, j, share, n = d[q], j[q], share[q], n[q]
    x = D.frame(d, j, 15, -np.sign(p["g"][d, j]), z=p["z"][d, j], ratio=p["v"][d, j], share=share)
    big = O.pl.col("z").abs().rank("ordinal", descending=True).over("session")
    return x.filter(big <= most)


main, close = sector(surprise), Spec()
lone = sector(lonely)
VARIANTS = [
    Variant("FA-07", "main: surprise 2 or more, gap over 2 volatilities, 09:35 to 10:30", main, at(60)),
    Variant("FA-07", "control: surprise under 1.2", sector(partial(surprise, lo=0.0, hi=1.2)), at(60)),
    Variant("FA-07", "surprise 1.2 to 2", sector(partial(surprise, lo=1.2, hi=2.0)), at(60)),
    Variant("FA-07", "main, to the close", main, close),
    Variant("FH-01", "main: lonely print, 09:45 to the close", lone, close),
    Variant("FH-01", "control: shared print", sector(partial(lonely, lo=0.5, hi=np.inf)), close),
    Variant("FH-01", "lonely print, to 10:30", lone, at(60)),
]  # fmt: skip
DIFFS = [
    ("FA-07 main: surprise 2 or more, gap over 2 volatilities, 09:35 to 10:30", "FA-07 control: surprise under 1.2"),
    ("FH-01 main: lonely print, 09:45 to the close", "FH-01 control: shared print"),
]  # fmt: skip
