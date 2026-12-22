"""F14: the closing auction does not fully absorb a market move after the order cut-off. The
after-hours entry cannot be tested (no after-hours fills): this is the 15:58 version."""

import numpy as np

from . import Spec, Variant, extremes, partial, ratio, sides
from ._macro import only


def stale(D, least=0.004, share=1 / 3, cut=(375, 380)):
    """SPY's move from the cut-off to 15:58: high-beta names with large closing auctions go its way."""
    spy = np.asarray(D.m.px[:, D.etf["SPY"], :388], np.float64)
    out = np.zeros((D.D, D.N))
    c = D.pre["cutoff"].astype(np.int64) - 570
    big = ratio(D.pre["close_vol20"] * D.pre["pc"], D.pre["adv"])
    ok = D.top(1000)
    pick = (extremes(np.where(ok, big, np.nan), share) > 0) & (
        extremes(np.where(ok, D.pre["beta"], np.nan), share) > 0)  # fmt: skip
    for k in cut:
        m = spy[:, 387] / spy[:, k - 1] - 1
        on = np.where(np.abs(m) > least, np.sign(m), 0)
        out += np.where(pick & (np.abs(c - k) < 1), on[:, None], 0)
    return sides(D, np.where(D.early[:, None] | only(D, ()), 0, out), 388)


O = Spec(exit="open", days=1, width=1)  # noqa: E741
VARIANTS = [
    Variant("FL99", "main: 0.4%, next open", stale, O, minutes=True),
    Variant("FL99", "0.3%", partial(stale, least=0.003), O, minutes=True),
    Variant("FL99", "0.6%", partial(stale, least=0.006), O, minutes=True),
    Variant(
        "FL99",
        "0.4%, no hedge",
        stale,
        Spec(exit="open", days=1, width=1, hedge=None),
        minutes=True,
    ),
]
