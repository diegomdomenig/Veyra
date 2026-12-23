"""F427 (round 6; FH-06): the closing auction's debt, collected in the next opening auction.

**Story.** A closing auction over four times normal that pushed the price is an index or fund order without an
opinion. Its dent comes back, but the night repays only a fifth at the median; the rest is paid in the next opening
auction and the first hour. Where the night already repaid it, nothing is left. Known: CF23's fade of heavy closing
auctions after a late move (6.7 at 8.6 to 10:30, in ranks 1-200 more), FL95 (unexplained auctions, 8.8 to the close).

**Rule.** Ranks 1-500, no article or 8-K since the close, no results on either day. Yesterday's closing auction over
4 times its 60-session median, and the print over 0.15 daily volatilities from the 15:50 price, sector taken off.
At 09:25 the last pre-market price, sector taken off, shows how much of that push the night repaid.
*Main:* under half repaid but not further away: market-on-open against the push, out at 10:30 (practice critic:
the hour after 09:35 still pays), sector fund as hedge.
*Control:* over half repaid. Kept apart: names that went on the wrong way (some closing buyers were right); names without a
pre-market price (over half of them: nothing is known, the thesis called them unpaid).
*Yardstick:* all heavy auctions with a push, whatever the night did; the selector must beat it.
*Second control:* the same push on an auction 0.7 to 1.5 times normal.

**Forecast** 8 at 4. **Dead** if repaid names pay within 4 of unpaid ones, or if the main rule doesn't beat the
yardstick. Trades bunch on index days: judged by days.

**After 2012-2017 of these six variants had been seen.** 10.6 (t 1.8) at 7.2 unpaid, 5.5 repaid, 14.6 (t 3.7) where the price
went further the wrong way: the larger the debt at 09:25, the more comes back; "the closing buyer was right" is not seen.
One repair (FH-06r), which is the thesis's own wording: not repaid = under half came back, further moves included. *Controls:*
repaid ones; the same state after a normal auction (else it is only a gap that fades).

**Bar for 2018-2021, set after 2012-2017 had been seen (eight variants priced).** FH-06r: 13.4 (t 4.2) at 6.7, six years of six, 9.1
without its six best days; repaid 5.5, the same state after a normal auction 6.3. It becomes the family's main rule. It must earn over 8
gross with t over 2, and more than both controls, by 3 or more over the normal auction. The narrow main (0 to half repaid) is
too thin to judge (219 days).
"""

import numpy as np

from . import Spec, Variant, partial, ratio, sector
from . import _events as E
from . import _open6 as O


def debt(D, night="unpaid", heavy=(4.0, np.inf), push=0.15, top=500):
    """At 09:25: against yesterday's push of the closing auction. ``night``: ``unpaid`` (0 to half of it came
    back), ``paid`` (over half), ``wrong`` (went further), ``owing`` (both:
    under half came back), ``unseen`` (no pre-market price), ``all``."""
    size = ratio(D.after["close_vol"], D.trailing("close_vol", 60, "median", 30))
    e = D.resid(ratio(D.after["close"], D.price(380)) - 1)
    s = ratio(e, D.pre["sigma"])
    with np.errstate(invalid="ignore"):
        x = np.where((size >= heavy[0]) & (size < heavy[1]) & (np.abs(s) > push), e, 0)
    x[D.early] = 0
    y = np.zeros_like(x)
    y[1:] = x[:-1]
    g, seen = E.gap_seen(D)[0], np.isfinite(E.premarket(D))
    share = np.where(seen, ratio(-g, y), np.nan)  # of the push that came back
    with np.errstate(invalid="ignore"):
        pick = {"unpaid": (share >= 0) & (share < 0.5), "paid": share >= 0.5, "wrong": share < 0,
                "owing": share < 0.5, "unseen": ~seen, "all": np.ones_like(seen)}[night]  # fmt: skip
    d, j = np.nonzero((y != 0) & pick & D.top(top) & ~O.results_near(D))
    q = D.news_count(d, j, None, -5) == 0
    d, j = d[q], j[q]
    return D.frame(
        d, j, -5, -np.sign(y[d, j]), share=share[d, j], push=y[d, j] * 1e4, size=size[d - 1, j]
    )


T30 = Spec(entry="moo", exit="minute", at=60)
main = sector(debt)
VARIANTS = [
    Variant("FH-06", "main: under half repaid, open to 10:30", main, T30),
    Variant("FH-06", "control: over half repaid", sector(partial(debt, night="paid")), T30),
    Variant("FH-06", "went further the wrong way", sector(partial(debt, night="wrong")), T30),
    Variant(
        "FH-06",
        "yardstick: every heavy auction with a push",
        sector(partial(debt, night="all")),
        T30,
    ),
    Variant(
        "FH-06",
        "control: same push, normal auction",
        sector(partial(debt, night="all", heavy=(0.7, 1.5))),
        T30,
    ),
    Variant("FH-06", "main, to the close", main, Spec(entry="moo")),
    Variant(
        "FH-06r",
        "repair: not repaid, wrong way included, open to 10:30",
        sector(partial(debt, night="owing")),
        T30,
    ),
    Variant(
        "FH-06r",
        "control: not repaid, normal auction",
        sector(partial(debt, night="owing", heavy=(0.7, 1.5))),
        T30,
    ),
]
DIFFS = [
    (
        "FH-06r repair: not repaid, wrong way included, open to 10:30",
        "FH-06 control: over half repaid",
    ),
    (
        "FH-06r repair: not repaid, wrong way included, open to 10:30",
        "FH-06r control: not repaid, normal auction",
    ),
    ("FH-06 main: under half repaid, open to 10:30", "FH-06 control: over half repaid"),
    (
        "FH-06 yardstick: every heavy auction with a push",
        "FH-06 control: same push, normal auction",
    ),
]
