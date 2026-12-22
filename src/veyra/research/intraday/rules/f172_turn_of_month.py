"""F172: in which part of the day the turn-of-the-month return is earned. Sessions are counted -1 (the
month's last), +1, +2, +3; the averages are per leg."""

import numpy as np

from . import Spec, Variant, partial
from . import _calx as X
from ._macro import only

ETF = ("SPY", "IWM", "MDY")


def turn(D, part="nights", names=ETF, t=None, side=1, other=False, quarter=False, mid=False):
    """Long on the sessions of the turn. ``nights``: from the closes of -2, -1, +1 and +2; ``days``: -1 to +3;
    ``ends``: -1 and +1; ``whole``: at the close of -2; ``before``: at the close 8 sessions before -1. ``other``:
    all the others. ``mid``: around the first session from the 15th on instead of the 1st."""
    i, k = X.into(D), X.left(D)
    if mid:
        s = X.sessions()
        day = (s - s.astype("datetime64[M]")).astype(int) + 1
        first = np.flatnonzero((day >= 15) & (np.append(0, day[:-1]) < 15))
        w = X.where(D)
        n = np.searchsorted(first, w, side="right")
        i = w - first[np.maximum(n - 1, 0)]
        k = first[np.minimum(n, first.size - 1)] - w - 1
    on = {"nights": (k <= 1) | (i <= 1), "days": (k == 0) | (i <= 2), "ends": (k == 0) | (i == 0),
          "whole": k == 1, "before": k == 8}[part]  # fmt: skip
    if quarter:
        on = on & ((X.left(D, "quarter") <= 1) | (X.into(D, "quarter") <= 2))
    on = ~on if other else on
    return X.place(D, np.where(on[:, None] & only(D, names), side, 0), t)


N = Spec(entry="moc", exit="open", days=1, early=True, hedge=None)
O = Spec(entry="moo", early=True, hedge=None)  # noqa: E741
H = Spec(hedge=None)
VARIANTS = [
    Variant("FL53", "main: four nights", turn, N),
    Variant("FL53", "main: last hour of -1 and +1", partial(turn, part="ends", t=330), H),
    Variant("FL53", "whole turn, close of -2 to close of +3", partial(turn, part="whole"), Spec(entry="moc", exit="close", days=4, early=True, hedge=None)),
    Variant("FL53", "open to close, -1 to +3", partial(turn, part="days", t=-5), O),
    Variant("FL53", "last hour, -1 to +3", partial(turn, part="days", t=330), H),
    Variant("FL53", "other nights (control)", partial(turn, other=True), N),
    Variant("FL53", "other sessions, open to close (control)", partial(turn, part="days", t=-5, other=True), O),
    Variant("FL53", "other last hours (control)", partial(turn, part="days", t=330, other=True), H),
    Variant("FL53", "8 to 4 sessions before the end, short", partial(turn, part="before", side=-1), Spec(entry="moc", exit="close", days=4, early=True, hedge=None)),
    Variant("FL53", "quarter turns, nights", partial(turn, quarter=True), N),
    Variant("FL53", "small less large, whole turn", partial(turn, part="whole", names=("IWM",)), Spec(entry="moc", exit="close", days=4, early=True)),
    Variant("FL53", "nights around the 15th", partial(turn, mid=True), N),
]  # fmt: skip
