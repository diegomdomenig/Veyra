"""F212 NE65: the morning's broker actions in one score per name, with each broker's record of 2012-2017."""

import numpy as np

from . import Spec, Variant, partial, sector, sides
from . import _brokers as K
from . import _ratings as A


def book(D, least=10e-4, lo=0, calm=False, **kw):
    """Score over ``least`` (the expected return) either way. ``calm``: no results in this or the last two sessions."""
    s = K.score(D, **kw)
    if calm:
        s = np.where(A.after_results(D), 0.0, s)
    return sides(D, np.where((np.abs(s) >= least) & D.top(2000, lo), s, 0.0), -5)


NEXT, DAY = Spec(entry="moo", exit="close", days=1), Spec(entry="moo")
F = "records of 2012-2017"
VARIANTS = [
    Variant("NE65", "main: score over 10 bp, open to next close", sector(book), NEXT, F),
    Variant("NE65", "to the close", sector(book), DAY, F),
    Variant("NE65", "ranks 1001-2000", sector(partial(book, lo=1000)), NEXT, F),
    Variant("NE65", "target changes over 15% without a rating change", sector(partial(book, only=("raise", "cut"), change=0.15)), NEXT, F),
    Variant("NE65", "no results in the last two sessions", sector(partial(book, calm=True)), NEXT, F + "; added after the first run"),
    Variant("NE65", "rating changes only (the kind behind EV122)", sector(partial(book, only=("up", "down"))), NEXT, F + "; added after the first run"),
    Variant("NE65", "target changes over 10% only", sector(partial(book, only=("raise", "cut"))), NEXT, F + "; added after the first run"),
    Variant("NE65", "records shuffled between brokers (control)", sector(partial(book, shuffle=True)), NEXT, F),
]  # fmt: skip
