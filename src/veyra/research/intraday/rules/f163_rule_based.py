"""F163: changes of low-volatility and momentum indices, predicted from their own rules.

SPLV: the 100 least volatile S&P 500 members over 252 sessions to the end of January, April, July and
October, traded at the close of the third Friday after (``calendar.lowvol_schedule``). MTUM: MSCI's
momentum score (6- and 12-month returns to a month before, over their volatility) of the 600 largest
names, data to the end of April and October, traded at the last close of May and November. The old
set is rebuilt with the same formula one rebalance earlier; the real index buffers are only
approximated. The entry is 10 sessions before the trade, always after the data date."""

from functools import lru_cache

import numpy as np

from veyra.research.intraday import calendar as CAL

from . import Spec, Variant, partial
from . import _calx as X


@lru_cache(maxsize=2)
def dates(index: str) -> tuple[np.ndarray, np.ndarray]:
    """Session numbers of the data dates and of the trades."""
    s = X.sessions()
    if index == "SPLV":
        c = CAL.lowvol_schedule(s)
        return tuple(
            np.searchsorted(s, c[k].to_numpy().astype(s.dtype)) for k in ("ref", "effective")
        )
    m = s.astype("datetime64[M]")
    end = np.flatnonzero(np.append(m[1:] != m[:-1], True))
    k = m[end].astype(int) % 12 + 1
    ref, eff = end[np.isin(k, (4, 10))], end[np.isin(k, (5, 11))]
    return ref, eff[eff > ref[0]]


def rank_at(D, d: int, ref: int, index: str) -> np.ndarray:
    """(N,) rank in the index's order with data to the close of session number ``ref`` (0: first)."""
    gap = int(X.where(D)[d]) - ref - 1  # sessions after ref known by d
    if gap < 0:
        raise ValueError("the data date is not over yet")
    x = X.daily(D, d, gap + (252 if index == "SPLV" else 273))
    x = np.asarray(x[: len(x) - gap], np.float64)
    ok = np.isfinite(x).sum(axis=0) >= 0.8 * min(len(x), 252)
    with np.errstate(invalid="ignore", divide="ignore"):
        sd = np.nanstd(x, axis=0)
        if index == "SPLV":
            v, use = sd, X.sp500(D)[d]
        else:
            z = []
            for w in (126, 252):
                r = np.log1p(np.nan_to_num(x[-w - 21 : -21])).sum(axis=0) / sd
                r = np.where(ok & (X.caprank(D)[d] < 600), r, np.nan)
                z.append((r - np.nanmean(r)) / np.nanstd(r))
            v, use = -(z[0] + z[1]), X.caprank(D)[d] < 600
        v = np.where(ok & use & np.isfinite(v), v, np.inf)
    r = np.argsort(np.argsort(v, kind="stable"))
    return np.where(np.isfinite(v), r, 10**6)


def changes(D, index="SPLV", ahead=10, side=1, t=None, only=0):
    """``ahead`` sessions before the trade: names entering the set long, leaving it short, 10 ranks
    (MTUM: 15) beyond the line."""
    ref, eff = dates(index)
    i = X.where(D)
    size, buf = (100, 10) if index == "SPLV" else (125, 15)

    def pick(d):
        k = int(np.searchsorted(eff, i[d]))
        if k == 0:
            return np.zeros(D.N)
        now, old = (rank_at(D, d, int(ref[k - q]), index) for q in (0, 1))
        known = (now < 10**6) & (old < 10**6)
        x = np.where(known & (now < size - buf) & (old >= size), 1, 0)
        x = np.where(known & (now >= size + buf) & (old < size), -1, x)
        return side * (np.where(x == only, x, 0) if only else x)

    return X.place(D, X.by_day(D, np.isin(i + ahead, eff), pick), t)


def moc(n):
    return Spec(entry="moc", exit="close", days=n, early=True, hedge=None)


M = partial(changes, index="MTUM")
VARIANTS = [
    Variant("FL47", "main: low volatility, 10 sessions to the trade", changes, moc(10)),
    Variant("FL47", "low volatility, 5 sessions", partial(changes, ahead=5), moc(5)),
    Variant("FL47", "low volatility, 2 sessions", partial(changes, ahead=2), moc(2)),
    Variant("FL47", "low volatility, the day, 14:00 to close", partial(changes, ahead=0, t=270), Spec(hedge=None)),
    Variant("FL47", "low volatility, reversal, 5 sessions", partial(changes, ahead=0, side=-1), moc(5)),
    Variant("FL47", "momentum, 10 sessions", M, moc(10)),
    Variant("FL47", "momentum, 5 sessions", partial(M, ahead=5), moc(5)),
    Variant("FL47", "momentum, the day, 14:00 to close", partial(M, ahead=0, t=270), Spec(hedge=None)),
    Variant("FL47", "momentum, reversal, 5 sessions", partial(M, ahead=0, side=-1), moc(5)),
]  # fmt: skip
