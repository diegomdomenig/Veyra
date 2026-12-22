"""F157: a stock's relative return in a half hour repeats at the same half hour on later days."""

import numpy as np

from veyra.research.intraday.r3_data import _roll

from . import Spec, Variant, at, extremes, hold, partial, sector_rel, sides

K = 45


def slot(D, h=12, w=5, t=None):
    """Deciles of the mean relative return of half hour ``h`` (0..12) over the last ``w`` sessions."""
    c = D.back("close", K)
    a = c[:, 6 * h + 5].astype(np.float64)
    b = c[:, 6 * h - 1].astype(np.float64) if h else D.back("open", K)[:, 0].astype(np.float64)
    with np.errstate(invalid="ignore", divide="ignore"):
        r = a / b - 1
    m = np.clip(r, -0.1, 0.1)
    s = _roll(m, w, max(w // 2, 1))[K:]
    x = extremes(sector_rel(D, s, D.top(1000)))
    return sides(D, x, 30 * h if t is None else t)


W2 = {"width": 2}
VARIANTS = [
    Variant("FL7", "main: last half hour, 5 sessions", slot, Spec(**W2)),
    Variant("FL7", "last half hour, 1 session", partial(slot, w=1), Spec(**W2)),
    Variant("FL7", "last half hour, 20 sessions", partial(slot, w=20), Spec(**W2)),
    Variant("FL7", "last half hour, 40 sessions", partial(slot, w=40), Spec(**W2)),
    Variant("FL7", "first half hour, 5 sessions", partial(slot, h=0, t=-5), at(30, entry="moo", **W2)),
    Variant("FL7", "first half hour, 20 sessions", partial(slot, h=0, w=20, t=-5), at(30, entry="moo", **W2)),
    Variant("FL7", "12:00-12:30 (control), 5 sessions", partial(slot, h=5), hold(30, **W2)),
    Variant("FL7", "15:00-15:30, 5 sessions", partial(slot, h=11), hold(30, **W2)),
]  # fmt: skip
