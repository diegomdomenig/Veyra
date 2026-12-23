"""F440: two trades in bond funds: the bond day (TR-13) and the bond deals of the morning (ET-02).

**TR-13, bond day.** *Story:* holders of mortgages must sell duration when yields rise and buy it when they fall, the same day. *Rule:* TLT at 11:00,
move since the last close over 1 unit (``D.vol``: 21 sessions, the night included): followed, out at the market 15:58-15:59. Editor's choice:
both critics are right that 1.5 units and 15:00 together are a second untested choice on a rule found as a *control* of TS17 (5.9, t 3.0 to
the auction), so the main is the tested form with the cheap exit. *Control:* HYG and LQD at the same minute of the same days in TLT's
direction (LQD holds half the duration and no mortgage hedger trades it); GLD on its own move by the same rule (a trend day in a fund without
forced hedgers). *Variants:* out at 15:00; from 15:00; over 1.5 units. Yields up is ``short``, yields down is ``long``. *Forecast:* 4 at 1.0.
*Dead* under 3, or if falling yields carry it (long well above short), or if GLD does the same. The result isn't independent of the
number that suggested it: 2012-2017 can only show whether the cheaper exit keeps the gross. 2018-2021 decides.

**ET-02, bond deals.** *Story:* a company that sells bonds files its supplement at breakfast; buyers sell old bonds to make room. *Rule:* Monday to
Thursday, supplements accepted 06:00-10:00 (``_funds6.deals``, counted from the past only, filers with a term sheet in the last four days
out): two or more: short LQD at 10:06, long TLT at its 60-session slope of 5-minute moves, out 12:55, sized by the count up to six (practice
critic). *Controls:* the same trade on days with none; HYG hedged with SPY on the deal days (its deals are private); the trade from the
open to 10:05 as a *reading* of how much is gone before we know (not tradable). *Dose:* one, two or three, four and more must rise in order.
*Forecast:* 1.3-1.5 at 1.3. *Dead* if four and more is under 1.5 above none, or if the dose isn't in order. Treasury auctions of 10 and 30 years
aren't in our data; the truth critic's cut without them can't be made. Weekday and month are matched afterwards on the priced trades.

**Result 2012-2017** (13 variants priced). TR-13: 5.2 at t 2.6, cost 1.7 on 445 days, 3.6 without the six best; yields up 9.9, yields down 0.6, as the
story has it (mortgages lengthen when yields rise); HYG and LQD 1.8, GLD -1.5; nothing in 2016 and 2017. The auction would add 0.7 for 0.3. ET-02
**failed**: four and more -0.6, none -1.6 (0.9 apart, kill line 1.5), the dose out of order, never above cost. It has no bar.

**Bar for 2018-2021, set after 2012-2017 had been seen.** TR-13 main: at least 3.0 gross and above its cost without the six best days; days of rising
yields (short) at least 5 and above those of falling yields; at least 3 above GLD.
"""

import numpy as np

from . import Variant, at, partial, ratio
from . import _cross as X
from . import _funds6 as F


def day(D, names=("TLT",), z=1.0, t=90, by=None, enter=None):
    """Funds with a move since the last close beyond ``z`` units at ``t``: followed. ``by``: the move of this fund decides for all.
    ``enter``: the minute of the trade, when later."""
    r = ratio(D.ret(None, t), D.vol(None, t))
    out = []
    for q in names:
        x = r[:, D.etf[by or q]]
        with np.errstate(invalid="ignore"):
            out.append(F.fund(D, q, np.where(np.abs(x) > z, x, 0), enter or t))
    return X.join(D, out)


def supply(D, lo=2, hi=99, name="LQD", hedge="TLT", t=35, sized=False):
    """ET-02: Monday to Thursday with ``lo`` to ``hi`` supplements this morning: short ``name`` against ``hedge``."""
    n = F.deals(D)
    wd = (D.dates.astype("datetime64[D]").astype(int) + 3) % 7  # 0: Monday
    on = (n >= lo) & (n <= hi) & (wd <= 3)
    f = X.fit(D, name, (hedge,), h=1)
    if f is None:
        return X.none(D)
    on &= np.isfinite(f.b[:, 0])
    w = np.clip(n, 1, 6).astype(float) if sized else None
    return F.fund(D, name, np.where(on, -1, 0), t, w, hedge=hedge, beta=f.b[:, 0])


NOON = at(205, delay=1, width=2, hedge=None)
VARIANTS = [
    Variant("TR-13", "main: TLT over 1 unit at 11:00, tape", day, F.TAPE),
    Variant("TR-13", "closing auction (TS17)", day, F.BELL),
    Variant("TR-13", "out at 15:00", day, at(330, width=2, hedge=None)),
    Variant("TR-13", "from 15:00", partial(day, enter=330), F.TAPE),
    Variant("TR-13", "over 1.5 units, tape", partial(day, z=1.5), F.TAPE),
    Variant("TR-13", "control: HYG and LQD with TLT's move", partial(day, names=("HYG", "LQD"), by="TLT"), F.TAPE),
    Variant("TR-13", "control: GLD on its own move", partial(day, names=("GLD",)), F.TAPE),
    Variant("ET-02", "main: two or more, sized by the count", partial(supply, sized=True), NOON),
    Variant("ET-02", "four or more", partial(supply, lo=4), NOON),
    Variant("ET-02", "two or three", partial(supply, lo=2, hi=3), NOON),
    Variant("ET-02", "one", partial(supply, lo=1, hi=1), NOON),
    Variant("ET-02", "control: none", partial(supply, lo=0, hi=0), NOON),
    Variant("ET-02", "control: HYG against SPY, two or more", partial(supply, name="HYG", hedge="SPY"), NOON),
]  # fmt: skip
DIFFS = [
    ("TR-13 main: TLT over 1 unit at 11:00, tape", "TR-13 closing auction (TS17)"),
    ("TR-13 main: TLT over 1 unit at 11:00, tape", "TR-13 control: GLD on its own move"),
    ("ET-02 main: two or more, sized by the count", "ET-02 control: none"),
    ("ET-02 four or more", "ET-02 control: none"),
]
