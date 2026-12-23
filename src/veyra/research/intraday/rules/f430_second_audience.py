"""F430 (round 6; FI-02): an insider purchase filed during the session, bought only in that day's closing auction.

Story: machines act in the first minutes; lists and newspapers bring the purchase to a slower public in the evening,
which buys the next day. The other side are holders who sell the next day without having seen the form. EV110
(everything bought a minute after the form) earned 25 to the close and 63 in three sessions; the part in between
needs no spread. That part was only ever the difference of two variants.

Rule: forms of ``_filings6`` accepted between 09:30 and 15:34, all ranks, bought in the closing auction (decided at 15:40),
sector hedge, sold in the next closing auction. The first critic's exit is the main one: EV111 earned its money
between open and close, so 10:30 may sell to the readers too early.

Control: per purchase the three names of about the same rank with the nearest residual return over the five sessions
before and today to 15:40, without a purchase in 21 sessions, same auctions. (The thesis's control, the same names
three sessions earlier, lies on the days on which the insider himself bought.)

Forecast: 12-15 to the next close at a cost of 5.4, about 28 to the third close, 300 a year. Killed if the main variant is under
8 gross, or if neither it nor the third close is 8 above its control.

2012-2017: main 22.6 (t 4.8) at 5.0, twins -3.8; 2017 was -12.7, the other years 14 to 45. Next open 10.8, 10:30 21.4 at
12.5, third close 39.6 (t 4.1) at 5.4, twins 3.2. So half the day's gain comes overnight and the rest by 10:30, but only
the auctions are cheap. Six variants priced.

Bar for 2018-2021, set after 2012-2017 had been seen: main at least 10 gross and at least 8 above its twins. The third
close is reported beside it and doesn't replace it."""

import numpy as np
import polars as pl

from . import Spec, Variant, at, partial, sector
from . import _events as E
from . import _filings6 as F

T = 370  # 15:40


def evening(D, twins=False):
    e = E.once(D.events("buy6").filter(pl.col("t").is_between(1, T - 5)))
    d, j = E.cols(e, "d", "j")
    k = E.member(D, d, j) & ~D.early[d]
    d, j = d[k], j[k]
    if twins:
        d, j = F.twins(D, d, j, T, F.recent(D))
    return D.frame(d, j, T, np.ones(d.size))


own, ctl = sector(evening), sector(partial(evening, twins=True))
CLOSE1, CLOSE3 = Spec(entry="moc", days=1), Spec(entry="moc", days=3)
VARIANTS = [
    Variant("FI-02", "main: closing auction to the next", own, CLOSE1),
    Variant("FI-02", "control: twins without a purchase", ctl, CLOSE1),
    Variant("FI-02", "to the next open", own, Spec(entry="moc", exit="open", days=1)),
    Variant("FI-02", "to 10:30 next day", own, at(60, entry="moc", days=1)),
    Variant("FI-02", "to the third close", own, CLOSE3),
    Variant("FI-02", "control: twins, third close", ctl, CLOSE3),
]
DIFFS = [
    ("FI-02 main: closing auction to the next", "FI-02 control: twins without a purchase"),
    ("FI-02 to the third close", "FI-02 control: twins, third close"),
]
