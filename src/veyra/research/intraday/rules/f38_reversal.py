"""F38: which part of the day pays the five-day reversal, and buying a loser only once buyers
are back."""

import numpy as np

from . import Spec, Variant, demean, extremes, partial, sides
from . import _events as E
from . import _levels as L


def _sum(D, what, n, skip=0):
    """(D, N) sum of ``what`` over the ``n`` sessions ending ``skip`` + 1 before this one."""
    x = L.hist(D, what, n + skip)
    c = np.vstack([np.zeros((1, D.N)), np.cumsum(np.nan_to_num(x), axis=0)])
    i = np.arange(D.D)
    bad = np.vstack([np.zeros((1, D.N)), np.cumsum(~np.isfinite(x), axis=0)])
    return np.where(bad[i + n] == bad[i], c[i + n] - c[i], np.nan)


def leg(D, n=5, when="night", losers=False, made=None, news=None, t=370):
    """Deciles of the last ``n`` sessions' return against the industry, ranks 1-1000: losers bought,
    winners sold. ``night``: today's return to 15:40 is the last of them, in at the close. ``day``:
    through yesterday, in at the open. ``made``: losers whose loss came by ``day`` or by ``night``."""
    if when == "night":
        r, on = _sum(D, "ret", n - 1) if n > 1 else 0.0, _sum(D, "r_on", n - 1) if n > 1 else 0.0
        r, on = r + D.ret(None, t), on + D.opening("r_on", t)
    else:
        r, on, t = _sum(D, "ret", n), _sum(D, "r_on", n), -5
    s = demean(np.where(D.top(1000), r, np.nan), D.pre["sic2"])
    x = -extremes(s, 0.1)
    if losers or made:
        x = np.where(x > 0, x, 0)
    if made:
        o = demean(np.where(D.top(1000), on, np.nan), D.pre["sic2"])
        with np.errstate(invalid="ignore"):
            x = np.where((o > s - o) if made == "day" else (o < s - o), x, 0)
    d, j = np.nonzero(x)
    k = L.split_news(D, d, j, t, news)
    return D.frame(d[k], j[k], t, x[d[k], j[k]])


def _beaten(D, q, side):
    """(D, N) the bottom (``side`` 1) ``q`` by five-day residual return through yesterday, without an
    earnings release in it or this morning."""
    b = np.nan_to_num(D.pre["beta"], nan=1.0)
    r = L.hist(D, "ret", 5)
    c = np.vstack([np.zeros((1, D.N)), np.cumsum(np.nan_to_num(r), axis=0)])
    e = c[5:-1] - c[: D.D]
    e = e - b * e[:, [D.etf["SPY"]]]
    ok = D.top(1000) & np.isfinite(r[4:-1])
    x = extremes(np.where(ok, e, np.nan), q) == -side
    m = E.mask(D, D.events("release"))
    return x & ~E.lately(m, 5) & ~E.mask(D, D.events("release").filter(L.pl.col("t") <= 5))


def turned(D, how="reclaim", side=1, q=0.05):
    """Beaten names (``side`` -1: overbought ones, sold): the first 5-minute close after 10:30 (to 15:00)
    above both the VWAP and yesterday's close (``reclaim``), after a rising first half hour
    (``first30``), or at the open whatever happens (``blind``)."""
    x, s = _beaten(D, q, side), side
    if how == "blind":
        return sides(D, s * x.astype(float), -5)
    if how == "first30":
        with np.errstate(invalid="ignore"):
            return sides(D, s * (x & (s * D.ret(0, 30) > 0)).astype(float), 30)
    seen, out = np.zeros((D.D, D.N), bool), []
    for b in L.walk(D, 12, 65):
        with np.errstate(invalid="ignore"):
            hit = (
                x
                & ~seen
                & (s * (b.c - b.vwap) > 0)
                & (s * (b.c - D.pre["pc"]) > 0)
                & ~D.early[:, None]
            )
        d, j = np.nonzero(hit)
        seen[d, j] = True
        out.append(D.frame(d, j, b.t, np.full(d.size, s)))
    return L.concat(D, out)


N = Spec(entry="moc", exit="open", days=1, hedge=None)
DAY = Spec(entry="moo", hedge=None)
NS, DS = Spec(entry="moc", exit="open", days=1), Spec(entry="moo")


def C(n, **kw):
    return Spec(exit="close", days=n, **kw)


VARIANTS = [
    Variant("TS95", "main: 5 days, close to open", leg, N),
    Variant("TS95", "main: 5 days, open to close", partial(leg, when="day"), DAY),
    Variant("TS95", "1 day, close to open", partial(leg, n=1), N),
    Variant("TS95", "1 day, open to close", partial(leg, n=1, when="day"), DAY),
    Variant("TS95", "3 days, close to open", partial(leg, n=3), N),
    Variant("TS95", "3 days, open to close", partial(leg, n=3, when="day"), DAY),
    Variant("TS95", "losers that fell by day, close to open", partial(leg, made="day"), NS),
    Variant("TS95", "losers that fell by night, close to open", partial(leg, made="night"), NS),
    Variant("TS95", "losers that fell by day, open to close", partial(leg, when="day", made="day"), DS),
    Variant("TS95", "losers that fell by night, open to close", partial(leg, when="day", made="night"), DS),
    Variant("TS95", "losers without news today, close to open", partial(leg, losers=True, news=False), NS),
    Variant("TS97", "main: reclaims the VWAP and yesterday's close, 3 sessions", turned, C(3)),
    Variant("TS97", "bought at the open whatever happens", partial(turned, how="blind"), C(3, entry="moo")),
    Variant("TS97", "first half hour up", partial(turned, how="first30"), C(3)),
    Variant("TS97", "1 session", turned, C(1)),
    Variant("TS97", "5 sessions", turned, C(5)),
    Variant("TS97", "overbought names that lose both, sold", partial(turned, side=-1), C(3)),
]  # fmt: skip
