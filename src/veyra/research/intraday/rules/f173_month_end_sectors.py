"""F173: funds that reset sector weights sell the month's best sectors into its last close."""

import numpy as np

from . import Spec, Variant, partial
from . import _calx as X

SPDR = ("XLB", "XLC", "XLE", "XLF", "XLI", "XLK", "XLP", "XLRE", "XLU", "XLV", "XLY")
INDUSTRY = ("SMH", "KRE", "XBI", "XHB", "XRT", "ITB", "IYR", "GDX", "XOP", "OIH", "KBE", "IBB")


def rotate(D, n=3, side=-1, t=330, last=1, names=SPDR + INDUSTRY, quarter=False):
    """On the ``last`` sessions of the month the ``n`` best ETFs of the month to 15:00 short, the ``n``
    worst long (``side`` 1: the opposite)."""
    days = X.left(D) < last
    if quarter:
        days &= X.left(D, "quarter") < last
    now, use = D.ret(None, 330), D.etfs(*names)

    def pick(d):
        r = ((1 + X.period(D, d, "month")) * (1 + now[d]))[use]
        x, out = np.zeros(D.N), np.argsort(np.where(np.isfinite(r), r, np.nan))
        m = int(np.isfinite(r).sum())
        if m >= 2 * n:
            x[use[out[:n]]], x[use[out[m - n : m]]] = -side, side
        return x

    return X.place(D, X.by_day(D, days, pick), t)


C = Spec(hedge=None)
VARIANTS = [
    Variant("FL54", "main: 3 best and 3 worst, 15:00 to close", rotate, C),
    Variant("FL54", "reversal: from that close, 2 sessions", partial(rotate, side=1, t=370), Spec(entry="moc", exit="close", days=2, hedge=None)),
    Variant("FL54", "sector SPDRs only", partial(rotate, names=SPDR), C),
    Variant("FL54", "2 and 2", partial(rotate, n=2), C),
    Variant("FL54", "4 and 4", partial(rotate, n=4), C),
    Variant("FL54", "last 2 sessions", partial(rotate, last=2), C),
    Variant("FL54", "quarter ends", partial(rotate, quarter=True), C),
]  # fmt: skip
