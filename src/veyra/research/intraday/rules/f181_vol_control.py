"""F181: funds that target a volatility sell near the close of the session after a shock."""

import numpy as np

from . import Spec, Variant, partial
from . import _calx as X
from ._macro import only

IDX = ("SPY", "QQQ", "IWM")


def shocks(D, w=20, jump=0.15, z=2.0) -> np.ndarray:
    """(D,) sign of the previous session's SPY return when it was over ``z`` volatilities of the 60
    before and the ``w``-session realised volatility rose by over ``jump`` that day; else 0."""
    r = np.asarray(D.history(np.arange(D.D), np.full(D.D, D.etf["SPY"]), 62, "ret"), np.float64)
    with np.errstate(invalid="ignore", divide="ignore"):
        big = np.abs(r[:, -1]) > z * np.nanstd(r[:, -61:-1], axis=1)
        up = np.nanstd(r[:, -w:], axis=1) / np.nanstd(r[:, -w - 1 : -1], axis=1) - 1 > jump
    ok = np.isfinite(r[:, -61:]).all(axis=1)
    return np.where(big & up & ok, np.sign(r[:, -1]), 0)


def sell(D, t=330, side=-1, names=IDX, only_after=0, days=1, **kw):
    """``only_after``: 1 up shocks, -1 down shocks; ``days``: also on the sessions after."""
    s = shocks(D, **kw)
    on = (s == only_after) if only_after else s != 0
    on = np.any([np.concatenate([np.zeros(k, bool), on[: D.D - k]]) for k in range(days)], axis=0)
    return X.place(D, np.where(on[:, None] & only(D, names), side, 0), t)


C, N = Spec(hedge=None), Spec(entry="moc", exit="open", days=1, hedge=None)
VARIANTS = [
    Variant("FL22", "main: short, 15:00 to close", sell, C),
    Variant("FL22", "15:30 to close", partial(sell, t=360), C),
    Variant("FL22", "after falls", partial(sell, only_after=-1), C),
    Variant("FL22", "after rises", partial(sell, only_after=1), C),
    Variant("FL22", "the next 2 sessions", partial(sell, days=2), C),
    Variant("FL22", "a jump in the 5-session volatility", partial(sell, w=5), C),
    Variant("FL22", "SPY alone", partial(sell, names=("SPY",)), C),
    Variant("FL22", "bought at that close, next open", partial(sell, t=370, side=1), N),
]  # fmt: skip
