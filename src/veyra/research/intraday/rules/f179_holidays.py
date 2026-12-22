"""F179: the session before a market holiday, and the sessions that close at 13:00.

Closures nobody had scheduled (the 2012 storm, the 2018 day of mourning) are left out. On early closes
the engine's clock is three hours shorter: the auction cut-off, the 13:00 auction as the exit, and
decisions at 10:30 and 12:30 are all inside the session."""

from functools import lru_cache

import numpy as np

from . import MAD, Spec, Variant, partial, ratio
from . import _calx as X
from ._macro import only

IDX = ("SPY", "QQQ", "IWM")
SI = ("SPY", "IWM")


@lru_cache(maxsize=1)
def eves() -> np.ndarray:
    """Numbers of the sessions followed by a scheduled holiday."""
    s = X.sessions()
    d = np.arange(s[0], s[-1])
    work = d[np.is_busday(d)]
    nxt = work[np.minimum(np.searchsorted(work, s[:-1], side="right"), work.size - 1)]
    i = np.flatnonzero(nxt < s[1:])
    return i[~np.isin(s[i], np.array(X.UNPLANNED, s.dtype))]


def eve(D, back=0, big=False):
    """(D,) the session ``back`` before the last one before a holiday (-1: the first after it).
    ``big``: Independence Day, Thanksgiving and Christmas."""
    e = eves()
    if big:
        m = X.sessions()[e].astype("datetime64[M]")
        day = (X.sessions()[e] - m).astype(int) + 1
        m = m.astype(int) % 12 + 1
        e = e[(m == 11) | (m == 7) | ((m == 12) & (day < 27))]
    return np.isin(X.where(D) + back, e)


def hold(D, back=0, names=SI, t=None, side=1, big=False):
    return X.place(D, np.where(eve(D, back, big)[:, None] & only(D, names), side, 0), t)


def year_end(D):
    return X.place(D, np.where((X.left(D, "year") == 5)[:, None] & only(D, SI), 1, 0))


def not_eve(D, t=-5):
    return X.place(D, np.where(~eve(D)[:, None] & only(D, SI), 1, 0), t)


def half_day(D, t=60, start=60, z=0.5, side=1, names=IDX, full=False):
    """Early closes, at ``t``: with the return from the previous close to ``start`` when over ``z``
    volatilities. ``full``: full sessions before a holiday instead."""
    r = D.ret(None, start)
    s = ratio(r, D.vol(None, start))
    on = eve(D) & ~D.early if full else D.early
    with np.errstate(invalid="ignore"):
        x = np.where((np.abs(s) > z) & on[:, None] & only(D, names), side * np.sign(r), 0)
    return X.place(D, x, t)


def half_stocks(D, t=60, z=0.5, side=1):
    """The 300 most traded names on early closes, with their residual move of the first hour."""
    s = ratio(D.resid(D.ret(None, t)), D.vol(None, t, resid=True))
    with np.errstate(invalid="ignore"):
        x = np.where((np.abs(s) > z) & D.top(300) & D.early[:, None], side * np.sign(s), 0)
    return X.place(D, x, t)


def half_always(D):
    return X.place(D, np.where(D.early[:, None] & only(D, IDX), 1, 0), -5)


C1 = Spec(entry="moc", exit="close", days=1, early=True, hedge=None)
O = Spec(entry="moo", early=True, hedge=None)  # noqa: E741
E = Spec(early=True, hedge=None)
VARIANTS = [
    Variant("FL86", "main: the pre-holiday session, close to close", partial(hold, back=1), C1),
    Variant("FL86", "the night into it", partial(hold, back=1), Spec(entry="moc", exit="open", days=1, early=True, hedge=None)),
    Variant("FL86", "its open to close", partial(hold, t=-5), O),
    Variant("FL86", "its last hour, full sessions", partial(hold, t=330), Spec(hedge=None)),
    Variant("FL86", "July 4, Thanksgiving, Christmas", partial(hold, back=1, big=True), C1),
    Variant("FL86", "small less large", partial(hold, back=1, names=("IWM",)), Spec(entry="moc", exit="close", days=1, early=True)),
    Variant("FL86", "the session after the holiday, short", partial(hold, side=-1), C1),
    Variant("FL86", "the year's last 5 sessions", year_end, Spec(entry="moc", exit="close", days=5, early=True, hedge=None)),
    Variant("FL86", "other sessions, open to close (control)", not_eve, O),
    Variant("FL86", "main: early closes, 12:30 with the first half hour", partial(half_day, t=180, start=30, z=0.25 * MAD), E),
    Variant("TS106", "main: early closes, with the first hour", half_day, E),
    Variant("TS106", "early closes, long open to close", half_always, O),
    Variant("TS106", "full sessions before a holiday, first hour", partial(half_day, full=True), Spec(hedge=None)),
    Variant("TS106", "early closes, stocks' residual first hour", half_stocks, Spec(early=True)),
    Variant("TS106", "early closes, faded", partial(half_day, side=-1), E),
]  # fmt: skip
