"""F74: funds hurt by a crash sell their other positions, which come back.

Connected names are those with the most holders in common (13F filers with at most 500 positions, the ``own13f``
graph), not the thesis's matrix of concentrated active holders; the crashed stock's own concentration is not
checked."""

import numpy as np

from . import Spec, Variant, partial, sector


def crash(D, t, fall, k):
    """Connections of names down by ``fall`` since the previous close at ``t``: (d, connected name), once."""
    with np.errstate(invalid="ignore"):
        d, j = np.nonzero(D.top(2000) & (D.ret(None, t) <= -fall))
    a, o, _ = D.linked(d, j, "own13f", k)
    x = np.zeros((D.D, D.N), bool)
    x[d[a], o] = True
    x[d, j] = False
    return x


def rebound(D, fall=0.15, k=20, z=1.0, t=370, linked=True):
    """At 15:40: names connected to one that was down by ``fall`` at 14:00, without news, whose day is under -``z``
    residual volatilities: bought. ``z`` None: whatever they did. ``linked`` False: names as
    weak that have no such connection (control)."""
    x = crash(D, 270, fall, k)
    on = x.any(axis=1)[:, None]
    ok = D.top(1000) & (x if linked else ~x & on)
    if z is not None:
        with np.errstate(invalid="ignore", divide="ignore"):
            ok &= D.resid(D.ret(None, t)) / D.pre["sigma"] <= -z
    d, j = np.nonzero(ok)
    q = D.news_count(d, j, None, t) == 0
    return D.frame(d[q], j[q], t, np.ones(q.sum(), np.int8))


def pressure(D, fall=0.15, k=20, t=60):
    """At 10:30: names connected to one already down by ``fall``, without news: sold short."""
    d, j = np.nonzero(crash(D, t, fall, k) & D.top(1000))
    q = D.news_count(d, j, None, t) == 0
    return D.frame(d[q], j[q], t, np.full(q.sum(), -1, np.int8))


def M(n):
    return Spec(entry="moc", exit="close", days=n)


R = sector(rebound)
VARIANTS = [
    Variant("LL39", "main: weak connected names at the close, 3 sessions", R, M(3)),
    Variant("LL39", "1 session", R, M(1)),
    Variant("LL39", "5 sessions", R, M(5)),
    Variant("LL39", "crash of 25%, 3 sessions", sector(partial(rebound, fall=0.25)), M(3)),
    Variant("LL39", "every connected name, 3 sessions", sector(partial(rebound, z=None)), M(3)),
    Variant(
        "LL39",
        "as weak, not connected, same days (control)",
        sector(partial(rebound, linked=False)),
        M(3),
    ),
    Variant("LL39", "pressure: short from 10:30 to the close", sector(pressure), Spec()),
]
