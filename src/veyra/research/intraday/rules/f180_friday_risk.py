"""F180: in stressed markets risk is cut on Friday afternoon and bought back on Monday."""

import numpy as np

from veyra.research.intraday.r3_data import _vix

from . import Spec, Variant, partial
from . import _calx as X
from ._macro import only


def vix_ratio(D) -> np.ndarray:
    """(D,) the VIX's previous close over its median of 252 sessions."""
    v = _vix()
    x = v["close"].to_numpy()
    i = np.searchsorted(v["date"].to_numpy().astype("datetime64[D]"), D.dates) - 1
    return np.array([x[k] / np.median(x[max(k - 251, 0) : k + 1]) for k in i])


def derisk(D, side=-1, t=270, names=("SPY",), over=1.3, day="fri", down=True, long=None):
    """Fridays (the week's last session) with the VIX over ``over`` times its median and a loss in the
    week to 14:00. ``day="thu"``: the session before. ``long``: before a long weekend, or not."""
    k = X.left(D, "week")
    on = (k == (0 if day == "fri" else 1)) & (vix_ratio(D) > over)
    if long is not None:
        s = np.append(X.sessions(), np.datetime64("2100-01-01"))
        i = X.where(D)
        on &= ((s[i + 1] - s[i]).astype(int) > 3) == long
    if down:
        spy, now = D.etf["SPY"], D.ret(None, 270)
        for d in np.flatnonzero(on):
            r = (1 + X.period(D, d, "week")[spy]) * (1 + now[d, spy]) - 1
            on[d] = r < 0
    return X.place(D, np.where(on[:, None] & only(D, names), side, 0), t)


C, N = Spec(hedge=None), Spec(entry="moc", exit="open", days=1, hedge=None)
wk = partial(derisk, side=1, t=370)
VARIANTS = [
    Variant("FL94", "main: SPY short, Friday 14:00 to close", derisk, C),
    Variant("FL94", "main: SPY long, Friday's close to Monday's open", wk, N),
    Variant("FL94", "SPY, IWM and HYG, afternoon", partial(derisk, names=("SPY", "IWM", "HYG")), C),
    Variant("FL94", "SPY, IWM and HYG, weekend", partial(wk, names=("SPY", "IWM", "HYG")), N),
    Variant("FL94", "VIX over 1.2 times, afternoon", partial(derisk, over=1.2), C),
    Variant("FL94", "VIX over 1.5 times, afternoon", partial(derisk, over=1.5), C),
    Variant("FL94", "long weekends, held", partial(wk, long=True), N, "very few"),
    Variant("FL94", "Thursdays, afternoon (control)", partial(derisk, day="thu"), C),
    Variant("FL94", "Thursdays, overnight (control)", partial(wk, day="thu"), N),
    Variant("FL94", "any VIX, falling weeks, afternoon (control)", partial(derisk, over=0.0), C),
    Variant("FL94", "any VIX, falling weeks, weekend (control)", partial(wk, over=0.0), N),
]  # fmt: skip
