"""F23: an ETF further from its open than is normal for the time of day keeps going."""

import numpy as np
import polars as pl

from veyra.research.intraday.r3_data import _roll

from . import Spec, Variant, partial, ratio

CORE = ("SPY", "QQQ", "IWM")


def band(D, names=CORE, k=1.0, gap=False, every=30, vix=0.0, most=2):
    """Half-hourly checks from 10:00 to 15:30: beyond the open by ``k`` times the mean absolute
    move at that time over 14 sessions. ``gap``: longs measured from the higher of the open and
    the previous close, shorts from the lower. At most ``most`` entries a day, on a new side."""
    c = D.etfs(*names)
    o, pc = D.opening("open", 30)[:, c], D.pre["pc"][:, c]
    hi, lo = (np.fmax(o, pc), np.fmin(o, pc)) if gap else (o, o)
    pos, n = np.zeros(o.shape), np.zeros(o.shape, int)
    out = []
    for t in range(30, 361, every):
        p = D.price(t)[:, c]
        w = k * _roll(np.abs(ratio(p, o) - 1), 14, 7)
        with np.errstate(invalid="ignore"):
            s = np.where(p > hi * (1 + w), 1, np.where(p < lo * (1 - w), -1, 0))
        new = (s != 0) & (s != pos) & (n < most) & (D.vix > vix)[:, None]
        pos, n = np.where(new, s, pos), n + new
        d, i = np.nonzero(new)
        out.append(D.frame(d, c[i], t, s[d, i]))
    return pl.concat(out)


own = Spec(hedge=None)
VARIANTS = [
    Variant("TS6", "main: SPY QQQ IWM to the close", band, own,
            "held to the close: the exit at a cross of the session VWAP is not modelled"),
    Variant("TS6", "band x0.75", partial(band, k=0.75), own),
    Variant("TS6", "band x1.5", partial(band, k=1.5), own),
    Variant("TS6", "gap is not a move", partial(band, gap=True), own),
    Variant("TS6", "checks every 5 minutes", partial(band, every=5), own),
    Variant("TS6", "VIX over 15", partial(band, vix=15.0), own),
    Variant("TS6", "all 33 ETFs", partial(band, names=()), own),
    Variant("TS6", "stop at 1%", band, Spec(hedge=None, stop_bps=100)),
]  # fmt: skip
