"""F19: the "smart money" index: last hours less first half hours over the past sessions."""

import numpy as np

from veyra.research.intraday.r3_data import _roll

from . import Spec, Variant, extremes, partial, ratio, sector_rel, sides
from ._macro import only

K = 120
IDX = ("SPY", "QQQ", "IWM")
SECT = (*IDX, "XLB", "XLE", "XLF", "XLI", "XLK", "XLP", "XLU", "XLV", "XLY")


def index(D, w=10, last_only=False):
    """(D, N) the sum over the last ``w`` sessions, through yesterday."""
    c = D.back("close", K)
    a = c[:, 5] / D.back("open", K)[:, 0] - 1
    b = c[:, 77] / c[:, 65] - 1
    x = b if last_only else b - a
    x = np.where(np.isfinite(x), x, np.nan).astype(np.float64)
    s = _roll(x, w, w // 2) * w
    m = _roll(s, 100, 40)
    sd = np.sqrt(np.maximum(_roll(s * s, 100, 40) - m * m, 0))
    return s[K:], ratio(s - m, sd)[K:]


def etf(D, z=1.5, names=SECT, side=0, **kw):
    s = index(D, **kw)[1]
    x = np.where(np.abs(s) > z, np.sign(s), 0)
    if side:
        x = np.where(x == side, x, 0)
    return sides(D, np.where(only(D, names), x, 0), 370, z=s)


def stocks(D, **kw):
    ok = D.top(1000)
    return sides(
        D,
        extremes(sector_rel(D, np.where(ok, index(D, **kw)[0] / D.pre["sigma"], np.nan), ok)),
        370,
    )


def to(n, **kw):
    return Spec(entry="moc", exit="close", days=n, **kw)


VARIANTS = [
    Variant("FL93", "main: stock deciles, 5 sessions", stocks, to(5)),
    Variant("FL93", "stock deciles, 1 session", stocks, to(1)),
    Variant("FL93", "last hour alone", partial(stocks, last_only=True), to(5)),
    Variant("FL93", "20 sessions back", partial(stocks, w=20), to(5)),
    Variant("TS20", "main: 12 ETFs, 1.5 units, 5 sessions", etf, to(5, hedge=None)),
    Variant("TS20", "index ETFs", partial(etf, names=IDX), to(5, hedge=None)),
    Variant("TS20", "5 sessions back", partial(etf, w=5), to(5, hedge=None)),
    Variant("TS20", "20 sessions back", partial(etf, w=20), to(5, hedge=None)),
    Variant("TS20", "longs only", partial(etf, side=1), to(5, hedge=None)),
    Variant("TS20", "overnight only", etf, Spec(entry="moc", exit="open", days=1, hedge=None)),
]
