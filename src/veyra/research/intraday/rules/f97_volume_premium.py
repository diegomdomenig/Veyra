"""F97: a stock that trades several times its normal volume in the first hour without moving much has
been noticed by more buyers than sellers, and rises over the next days."""

import numpy as np

from . import Spec, Variant, partial, sides
from . import _more as M


def shock(D, rvol=4.0, size=1.0, moved=0, late=False, top=2000, lo=0):
    """At 10:30: volume over ``rvol`` times normal since the open, a residual move since the previous
    close under ``size`` daily volatilities, no results this session or the last, no index or
    expiry day: long. ``moved``: any move of that sign instead. ``late``: decided then, bought at the
    close."""
    r = D.resid(D.ret(None, 60), "SPY") / D.pre["sigma"]
    with np.errstate(invalid="ignore"):
        ok = D.top(top, lo) & (D.rvol(0, 60) > rvol)
        ok &= (np.abs(r) < size) if not moved else (r * moved > 0)
    busy = D.cal.select("quad", "msci", "russell").to_numpy().astype(bool).any(axis=1)
    ok[busy] = False
    d, j = np.nonzero(ok)
    ok[d, j] = ~M.results(D, d, j, 60)
    return sides(D, 1.0 * ok, 370 if late else 60, move=r)


five = M.to(5)
VARIANTS = [
    Variant("TS84", "main: 4x, no move, 5 sessions", shock, five),
    Variant("TS84", "1 session", shock, M.to(1)),
    Variant("TS84", "10 sessions", shock, M.to(10)),
    Variant("TS84", "20 sessions", shock, M.to(20)),
    Variant("TS84", "bought at the close, 5 sessions", partial(shock, late=True), Spec(entry="moc", exit="close", days=5)),
    Variant("TS84", "3x", partial(shock, rvol=3.0), five),
    Variant("TS84", "6x", partial(shock, rvol=6.0), five),
    Variant("TS84", "with a rise", partial(shock, moved=1), five),
    Variant("TS84", "with a fall", partial(shock, moved=-1), five),
    Variant("TS84", "ranks 1-1000", partial(shock, top=1000), five),
]  # fmt: skip
