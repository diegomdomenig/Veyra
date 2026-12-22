"""F171: funds with fixed weights sell whichever of stocks and bonds has won, late on the last session
of the month (FL52) or in the days after a large relative move (FL56). SPY against TLT, equal amounts;
the averages are per leg."""

import numpy as np

from . import Spec, Variant, partial
from . import _calx as X


def _pair(D, sign, stock="SPY", bond="TLT", t=330):
    x = np.zeros((D.D, D.N))
    x[:, D.etf[stock]] = sign
    if bond:
        x[:, D.etf[bond]] = -sign
    return X.place(D, x, t)


def month_end(D, over=0.03, last=1, side=-1, t=330, quarter=False, **kw):
    """On the ``last`` sessions of the month, against the month's return of ``stock`` less ``bond`` to
    15:00 when over ``over``. ``side`` 1: with it, from that close."""
    i, b = D.etf[kw.get("stock", "SPY")], D.etf["TLT"]
    days = X.left(D) < last
    if quarter:
        days &= X.left(D, "quarter") < last
    now = D.ret(None, 330)  # early closes have no price then
    sign = np.zeros(D.D)
    for d in np.flatnonzero(days):
        r = (1 + X.period(D, d, "month")) * (1 + now[d]) - 1
        g = r[i] - r[b]
        if abs(g) > over:
            sign[d] = side * np.sign(g)
    return _pair(D, sign, t=t, **kw)


def after_move(D, over=0.04, days=3, side=-1, t=330, **kw):
    """On each of the ``days`` sessions after a 5-session return of SPY less TLT over ``over``."""
    sig = np.zeros(D.D)
    for d in range(D.D):
        r = X.grown(D, d, int(X.where(D)[d]) - 6)
        g = r[D.etf["SPY"]] - r[D.etf["TLT"]]
        sig[d] = np.sign(g) if abs(g) > over else 0
    sign = np.zeros(D.D)
    for k in range(days):  # the latest signal counts
        old = np.concatenate([np.zeros(k), sig[: D.D - k]])
        sign = np.where(sign == 0, old, sign)
    return _pair(D, side * sign, t=t, **kw)


C = Spec(hedge=None)
back = partial(month_end, side=1, t=370)
B2 = Spec(entry="moc", exit="close", days=2, hedge=None)
VARIANTS = [
    Variant("FL52", "main: last session, 15:00 to close", month_end, C),
    Variant("FL52", "reversal: from that close, 2 sessions", back, B2),
    Variant("FL52", "last 3 sessions", partial(month_end, last=3), C),
    Variant("FL52", "quarter ends", partial(month_end, quarter=True), C),
    Variant("FL52", "over 2%", partial(month_end, over=0.02), C),
    Variant("FL52", "over 5%", partial(month_end, over=0.05), C),
    Variant("FL52", "SPY alone", partial(month_end, bond=None), C),
    Variant("FL52", "IWM", partial(month_end, stock="IWM"), C),
    Variant("FL52", "quarter ends, reversal", partial(back, quarter=True), B2),
    Variant("FL56", "main: 4% in 5 sessions, next 3 sessions", after_move, C),
    Variant("FL56", "over 3%", partial(after_move, over=0.03), C),
    Variant("FL56", "over 6%", partial(after_move, over=0.06), C),
    Variant("FL56", "next session only", partial(after_move, days=1), C),
    Variant("FL56", "next 5 sessions", partial(after_move, days=5), C),
    Variant("FL56", "SPY alone", partial(after_move, bond=None), C),
    Variant("FL56", "to the next close", after_move, Spec(exit="close", days=1, hedge=None)),
]  # fmt: skip
