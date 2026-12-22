"""F156: high-beta stocks earn more than low-beta ones on days with a scheduled announcement."""

import numpy as np

from . import Spec, Variant, extremes, partial, sides
from . import _cross as X
from ._fed import ahead, statement
from ._macro import CPI, JOBS, PPI, release_day


def announce(D, what="all"):
    """(D,) jobs report, CPI, PPI or FOMC statement (``fomc``, ``data``: only those)."""
    f = statement(D) > 0
    r = release_day(D, (JOBS, CPI, PPI))
    return {"all": f | r, "fomc": f, "data": r & ~f, "none": ~(f | r)}[what]


def book(D, what="all", day=False, q=0.2):
    """At 15:40 the session before (``day``: at 09:25 on the day): the highest against the lowest fifth of beta, ranks 1-1,000."""
    on = announce(D, what)
    on = on if day else ahead(on)
    x = extremes(np.where(D.top(1000), D.pre["beta"], np.nan), q)
    return sides(D, x * on[:, None], -5 if day else 370)


def index(D, name="SPY", what="all", hedge=None):
    return X.signal(D, name, ahead(announce(D, what)).astype(int), 370, hedge)


N = {"hedge": None}
full = Spec(entry="moc", exit="close", days=1, **N)
night = Spec(entry="moc", exit="open", days=1, **N)
VARIANTS = [
    Variant("EV141", "main: beta fifths, close before to the day's close", book, full),
    Variant("EV141", "the night", book, night),
    Variant("EV141", "the day session", partial(book, day=True), Spec(entry="moo", **N)),
    Variant("EV141", "FOMC days", partial(book, what="fomc"), full),
    Variant("EV141", "jobs, CPI and PPI days", partial(book, what="data"), full),
    Variant("EV141", "days without one (control)", partial(book, what="none"), full),
    Variant("EV141", "SPY alone", index, full),
    Variant("EV141", "SPY alone, days without one (control)", partial(index, what="none"), full),
    Variant(
        "EV141",
        "IWM against SPY",
        partial(index, name="IWM", hedge="SPY"),
        Spec(entry="moc", exit="close", days=1),
    ),
]
