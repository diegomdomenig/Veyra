"""F176: the year's losers are sold for tax reasons until the end of December (funds: of October), and
rebound once it stops. Retail share: sub-penny off-exchange prints over volume, 20 sessions."""

import numpy as np

from veyra.research.intraday.r3_data import _roll

from . import Spec, Variant, partial, ratio
from . import _calx as X


def retail(D) -> np.ndarray:
    """(D, N) retail share of volume over the previous 20 sessions."""
    if "_retail" not in D.__dict__:
        n = sum(np.asarray(D.flow[k]).sum(axis=1, dtype=np.float64) for k in ("rbuy", "rsell"))
        D.__dict__["_retail"] = _roll(ratio(n, np.nansum(np.asarray(D.b.volume), axis=1)), 20, 10)
    return D.__dict__["_retail"]


def losers(D, back=4, mon=12, who="retail", nights=0, by="year", high=False):
    """``back`` sessions before the end of month ``mon`` (``nights``: on each of its last ones instead): the
    tenth of names with the lowest return of the year so far (``by="high"``: furthest under their
    252-session high) long, with above-median retail share or (``inst``) ownership by funds."""
    k = X.left(D)
    days = (X.month(D) == mon) & ((k < nights) if nights else (k == back))
    if by == "high":  # on the total-return index: splits and dividends in
        under = ratio(D.trailing("tr", 1, "max", 1), D.trailing("tr", 252, "max", 120)) - 1

    def pick(d):
        ok = D.top(2000)[d]
        r = under[d] if by == "high" else X.period(D, d, "year")
        if who:
            h = retail(D)[d] if who == "retail" else X.held(D, d)
            h = np.where(ok, h, np.nan)
            ok = ok & (h > np.nanmedian(h))
        return (X.ends(np.where(ok, r, np.nan)) == -1).astype(float)

    return X.place(D, X.by_day(D, days, pick))


def moc(n, exit="close"):
    return Spec(entry="moc", exit=exit, days=n, early=True, hedge="IWM")


VARIANTS = [
    Variant("FL58", "main: 4 sessions before the year's end to the 5th of January", losers, moc(9)),
    Variant("FL58", "from 6 sessions before", partial(losers, back=6), moc(11)),
    Variant("FL58", "from 2 sessions before", partial(losers, back=2), moc(7)),
    Variant("FL58", "from the year's last close, 5 sessions", partial(losers, back=0), moc(5)),
    Variant("FL58", "main: nights of the last 10 sessions", partial(losers, nights=10), moc(1, "open")),
    Variant("FL58", "nights of November's last 10 (control)", partial(losers, nights=10, mon=11), moc(1, "open")),
    Variant("FL58", "any retail share", partial(losers, who=None), moc(9)),
    Variant("FL58", "far under the high", partial(losers, by="high"), moc(9)),
    Variant("FL58", "October, held by funds", partial(losers, mon=10, who="inst"), moc(9)),
    Variant("FL58", "end of November (control)", partial(losers, mon=11), moc(9)),
]  # fmt: skip
