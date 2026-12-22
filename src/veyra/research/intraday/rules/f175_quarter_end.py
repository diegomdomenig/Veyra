"""F175: at quarter ends funds push their large holdings into the close (FL21) and sell the quarter's
losers before the holdings date (FL57). Ownership is from 13F filings public 61 days or more after
their quarter end; concentration is the share of the five largest holders that are not index managers."""

import numpy as np

from . import Spec, Variant, partial, ratio, sector
from . import _calx as X


def _days(D, when, back=0):
    """Sessions ``back`` before the last one of a quarter, of other months, or of the year."""
    k = X.left(D) == back
    q = X.left(D, "quarter") == back
    return {"quarter": q, "month": k, "other": k & ~q, "year": X.left(D, "year") == back}[when]


def winners(D, d, freq, lo=0, hi=2000):
    """(N,) the tenth of names with the highest product of the ranks of the period's return less the
    sector's and of concentration."""
    ok = D.top(hi, lo)[d]
    r = np.where(ok, X.less_sector(D, d, X.period(D, d, freq)), np.nan)
    h = np.where(ok, X.held(D, d, "top5"), np.nan)
    return X.ends(X.pct(r) * X.pct(h)) == 1


def push(D, when="quarter", lo=0, hi=2000):
    """15:30 of the last session: those names long."""
    f = "month" if when in ("month", "other") else "quarter"
    return X.place(D, X.by_day(D, _days(D, when), partial(winners, D, freq=f, lo=lo, hi=hi)), 360)


def undo(D, when="quarter", pushed=True):
    """At that close, those that rose from 15:30 to 15:40 more than their sector ETF, short."""
    f = "month" if when in ("month", "other") else "quarter"
    r = ratio(D.price(370), D.price(360)) - 1

    def pick(d):
        x = winners(D, d, f)
        return -(x & (X.less_sector(D, d, r[d]) > 0)).astype(float) if pushed else -x.astype(float)

    return X.place(D, X.by_day(D, _days(D, when), pick))


def losers(D, when="quarter", back=0, side=1, t=None, first=False, owned=True, months=None):
    """``back`` sessions before the end of the quarter: the quarter's bottom tenth against its sector long
    and the top tenth short, among ranks 1-1,000 with above-median institutional ownership. ``first``: at
    the first open after it."""
    days = _days(D, when, back)
    if first:
        days = X.into(D, "quarter") == 0
    if months:
        days &= np.isin(X.month(D), months)

    def pick(d):
        if first:
            r = X.grown(
                D, d, int(X.where(D)[d] - 1 - X._places("quarter")[0][X.where(D)[d] - 1]) - 1
            )
        else:
            r = X.period(D, d, "quarter" if when in ("quarter", "year") else "month")
        ok = D.top(1000)[d]
        if owned:
            h = np.where(ok, X.held(D, d), np.nan)
            ok = h > np.nanmedian(h)
        return -side * X.ends(np.where(ok, X.less_sector(D, d, r), np.nan))

    return X.place(D, X.by_day(D, days, pick), t)


P = sector
NO, NC = (
    Spec(entry="moc", exit="open", days=1, early=True),
    Spec(entry="moc", exit="close", days=1, early=True),
)
C3 = Spec(entry="moc", exit="close", days=3, early=True, hedge=None)
VARIANTS = [
    Variant("FL21", "main: quarter's last 30 minutes", P(push), Spec()),
    Variant("FL21", "year ends", P(partial(push, when="year")), Spec()),
    Variant("FL21", "other month ends", P(partial(push, when="other")), Spec()),
    Variant("FL21", "ranks 1-500", P(partial(push, hi=500)), Spec()),
    Variant("FL21", "ranks 1001-2000", P(partial(push, lo=1000)), Spec()),
    Variant("FL21", "main: pushed names short, next open", P(undo), NO),
    Variant("FL21", "pushed names short, next close", P(undo), NC),
    Variant("FL21", "all those names short, next close", P(partial(undo, pushed=False)), NC),
    Variant("FL21", "pushed names short, other month ends, next open", P(partial(undo, when="other")), NO),
    Variant("FL57", "main: bounce of losers, 3 sessions into the quarter", losers, C3),
    Variant("FL57", "pressure: last 3 sessions, losers short", partial(losers, back=3, side=-1), C3),
    Variant("FL57", "bounce, year ends", partial(losers, when="year"), C3),
    Variant("FL57", "bounce, first session, open to close", partial(losers, first=True, t=-5), Spec(entry="moo", early=True, hedge=None)),
    Variant("FL57", "bounce, other month ends (control)", partial(losers, when="other"), C3),
    Variant("FL57", "bounce, end of October", partial(losers, when="other", months=(10,)), C3),
    Variant("FL57", "bounce, any ownership", partial(losers, owned=False), C3),
]  # fmt: skip
