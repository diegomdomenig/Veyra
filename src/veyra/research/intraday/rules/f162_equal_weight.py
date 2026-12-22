"""F162: equal-weight indices sell the quarter's winners and buy its losers at the close of the third
Friday of the quarter's last month. Members are estimated: industries by SIC code for the Select
Industry indices (XBI, KRE, XOP, XRT, XHB; KBE overlaps KRE), the point-in-time estimate for the S&P
500. Fund assets are taken as constant: the demand is the lag behind the group, over dollar volume."""

import numpy as np

from . import Spec, Variant, partial
from . import _calx as X

GROUPS = {
    "XBI": ((2834, 2834), (2836, 2836), (8731, 8731)),
    "KRE": ((6021, 6022),),
    "XOP": ((1311, 1311), (2911, 2911)),
    "XRT": ((5200, 5799), (5813, 5999)),
    "XHB": ((1520, 1531), (2430, 2452), (2510, 2520), (3430, 3433), (5030, 5031), (5211, 5211)),
}


def rebalance(D, what="industry", ahead=3, side=1, t=None, flag="quad", scaled=True):
    """``ahead`` sessions before the rebalance: the tenth of each group's names with most to be bought
    long, most to be sold short, by the return since the last rebalance."""
    u, i, f = X.until(D, flag), X.where(D), X.flagged("quad")
    days = u == ahead
    if flag == "opex":
        days &= ~np.isin(i + u, f)
    sic = D.pre["sic"]

    def pick(d):
        base = f[np.searchsorted(f, i[d]) - 1]
        r, out = X.grown(D, d, int(base)), np.zeros(D.N)
        if what == "sp500":
            groups = [X.sp500(D)[d] & D.top(1000)[d]]
        else:
            names = GROUPS if what == "industry" else {k: GROUPS[k] for k in what}
            groups = [np.any([(sic[d] >= a) & (sic[d] <= b) for a, b in v], axis=0) & D.top(2000)[d]
                      for v in names.values()]  # fmt: skip
        for g in groups:
            q = np.where(g, r, np.nan)
            if np.isfinite(q).sum() < 20:
                continue
            q = np.nanmean(q) - q
            if scaled:
                q = q / D.pre["adv"][d]
            out += X.ends(q)
        return side * np.sign(out)

    return X.place(D, X.by_day(D, days, pick), t)


def moc(n):
    return Spec(entry="moc", exit="close", days=n, early=True, hedge=None)


SP = partial(rebalance, what="sp500")
VARIANTS = [
    Variant("FL46", "main: industries, 3 sessions to the rebalance close", rebalance, moc(3)),
    Variant("FL46", "industries, 1 session", partial(rebalance, ahead=1), moc(1)),
    Variant("FL46", "industries, 5 sessions", partial(rebalance, ahead=5), moc(5)),
    Variant("FL46", "industries, not over dollar volume", partial(rebalance, scaled=False), moc(3)),
    Variant("FL46", "biotech and regional banks", partial(rebalance, what=("XBI", "KRE")), moc(3)),
    Variant("FL46", "industries, the day, 14:00 to close", partial(rebalance, ahead=0, t=270), Spec(hedge=None)),
    Variant("FL46", "industries, reversal from that close, 3 sessions", partial(rebalance, ahead=0, side=-1), moc(3)),
    Variant("FL46", "S&P 500 equal weight, 3 sessions", SP, moc(3)),
    Variant("FL46", "S&P 500, the day, 14:00 to close", partial(SP, ahead=0, t=270), Spec(hedge=None)),
    Variant("FL46", "S&P 500, reversal, 3 sessions", partial(SP, ahead=0, side=-1), moc(3)),
    Variant("FL46", "industries, other expiries (control)", partial(rebalance, flag="opex"), moc(3)),
]  # fmt: skip
