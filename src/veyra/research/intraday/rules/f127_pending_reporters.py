"""F127: what a company will report is best guessed from its peers that already have. If the market makes
too little of them the company drifts their way into its own results; if too much, its results undo the
borrowed move. Expected dates are last year's plus 364 days, known then (``+due``), or the morning list
of that day's results; there is no history of scheduled dates."""

import numpy as np

from . import Spec, Variant, extremes, partial, sector, sides
from . import _events as E
from . import _more as M

T = 370


def pending(D, how="under", k=0, q=1 / 3, by="rule", least=1, top=1000):
    """At 15:40, names expected to report after the close ``k`` sessions on (or before the next open), sorted
    into the top and bottom ``q``: ``under``: by their peers' reactions, long high, if they have moved less
    than half as much themselves; ``net``: by the reactions less their own move on those days; ``over``:
    by their own move on those days, short high."""
    d, j = np.nonzero(M.due(D, k, by) & D.top(top))
    sig, own = M.peers(D, d, j, least=least)
    x = np.full((D.D, D.N), np.nan)
    with np.errstate(invalid="ignore"):
        x[d, j] = {"under": sig, "net": sig - own, "over": -own}[how]
        y = extremes(x, q, 6)
        if how == "under":
            y[d, j] = np.where(own * np.sign(sig) < np.abs(sig) / 2, y[d, j], 0)
    return sides(D, y, T, signal=x)


def second(D, t=T, z=2.0, by="either", similar=False, top=1000):
    """At ``t``: names expected to report tonight, one of whose three closest peers reported this morning and
    has moved over ``z`` daily volatilities: the peer's way."""
    e = E.releases(D, "pre")
    d, j = E.cols(e, "d", "j")
    r = D.resid(D.ret(None, t), "SPY")
    with np.errstate(invalid="ignore", divide="ignore"):
        s = r / D.pre["sigma"]
        ok = np.abs(s[d, j]) >= z
    first = np.zeros((D.D, D.N))
    first[d[ok], j[ok]] = s[d[ok], j[ok]]
    d, j = np.nonzero(M.due(D, 0, by, slot="post", t=min(t, T)) & D.top(top))
    a, o, w = D.linked(d, j, "tnic3", 3)
    if not a.size:
        return D.frame([], [], 0, [])
    v = first[d[a], o]
    if similar:
        cap = D.pre["mcap"]
        with np.errstate(invalid="ignore", divide="ignore"):
            v = np.where(np.abs(np.log(cap[d[a], o] / cap[d[a], j[a]])) < np.log(3), v, 0)
    x = np.bincount(a, np.nan_to_num(v) * np.maximum(w, 1e-6), d.size)
    k = x != 0
    return D.frame(d[k], j[k], t, np.sign(x[k]))


def P(fn=pending, **kw):
    return sector(partial(fn, **kw))


def moc(n=1, **kw):
    return Spec(entry="moc", exit="close", days=n, **kw)


OPEN = Spec(entry="moc", exit="open", days=1)
net, over = P(how="net", least=3), P(how="over", q=0.2)
N = "expected dates: last year's plus 364 days"
VARIANTS = [
    Variant("LL27", "main: with the peers, 5 sessions up to the last close before", P(k=5), moc(5), N),
    Variant("LL27", "with the peers, 3 sessions", P(k=3), moc(3), N),
    Variant("LL27", "with the peers, through the results", P(), moc(), N),
    Variant("LL27", "against the borrowed move, through the results", P(how="over"), moc(), N),
    Variant("EV77", "main: peers less own move, 3 peers, through the results", net, moc(), N),
    Variant("EV77", "to the next open", net, OPEN, N),
    Variant("EV77", "3 sessions", net, moc(3), N),
    Variant("EV77", "dates from the morning list too", P(how="net", least=3, by="either"), moc(), "last year's date or the morning list"),
    Variant("LL118", "main: a peer moved 2 sigma this morning, through the results", P(second), moc(), "last year's date or the morning list"),
    Variant("LL118", "to the next open", P(second), OPEN, "last year's date or the morning list"),
    Variant("LL118", "from 10:00", P(second, t=30), Spec(exit="close", days=1), "last year's date or the morning list"),
    Variant("LL118", "peers of similar size", P(second, similar=True), moc(), "last year's date or the morning list"),
    Variant("EV65", "main: against the move borrowed from peers, outer fifths, through the results", over, moc(), N),
    Variant("EV65", "to the next open", over, OPEN, N),
    Variant("EV65", "dates from the morning list too", P(how="over", q=0.2, by="either"), moc(), "last year's date or the morning list"),
]  # fmt: skip
