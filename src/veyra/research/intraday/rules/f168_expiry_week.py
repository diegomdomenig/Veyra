"""F168: large stocks rise in the week of the monthly expiry; in which part of the day?"""

import numpy as np

from . import Spec, Variant, partial
from . import _calx as X
from ._macro import only


def held(D, days, t=None, what="book", side=1):
    """On the sessions ``days(D)``: the 100 largest names long, ranks 500-1,000 by value short for the same
    amount (``book``), the 100 alone (``large``) or SPY (``spy``)."""
    on = days(D)[:, None]
    if what == "spy":
        return X.place(D, np.where(on & only(D, ("SPY",)), side, 0), t)
    c = X.caprank(D)
    x = np.where(c < 100, side, 0)
    if what == "book":
        x = np.where((c >= 500) & (c < 1000), -side, x)
    return X.place(D, np.where(on, x, 0), t, weight=np.where(c < 100, 1.0, 0.2))


def before(D):  # the close of the Friday before
    return X.until(D, "opex") == 5


def nights(D):
    u = X.until(D, "opex")
    return (u >= 1) & (u <= 5)


def day_legs(D):
    u = X.until(D, "opex")
    return (u >= 1) & (u <= 4)


def expiry(D):
    return D.cal["opex"].to_numpy()


def other_weeks(D):
    return D.cal["fri"].to_numpy() & (X.until(D, "opex") != 5)


def other_nights(D):
    return ~nights(D)


def other_days(D):
    return ~day_legs(D)


WEEK = Spec(entry="moc", exit="open", days=5, early=True, hedge=None)
NIGHT = Spec(entry="moc", exit="open", days=1, early=True, hedge=None)
DAY = Spec(entry="moo", early=True, hedge=None)
VARIANTS = [
    Variant("FL78", "main: large less mid caps, Friday close to Friday open", partial(held, days=before), WEEK),
    Variant("FL78", "large caps alone", partial(held, days=before, what="large"), WEEK),
    Variant("FL78", "SPY", partial(held, days=before, what="spy"), WEEK),
    Variant("FL78", "nights", partial(held, days=nights), NIGHT),
    Variant("FL78", "open to close", partial(held, days=day_legs, t=-5), DAY),
    Variant("FL78", "last hour", partial(held, days=day_legs, t=330), Spec(hedge=None)),
    Variant("FL78", "the week after, reversed", partial(held, days=expiry, side=-1), Spec(entry="moc", exit="close", days=5, early=True, hedge=None)),
    Variant("FL78", "other weeks (control)", partial(held, days=other_weeks), WEEK),
    Variant("FL78", "other nights (control)", partial(held, days=other_nights), NIGHT),
    Variant("FL78", "other sessions, open to close (control)", partial(held, days=other_days, t=-5), DAY),
]  # fmt: skip
