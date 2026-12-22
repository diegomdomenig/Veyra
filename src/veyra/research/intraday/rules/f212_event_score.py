"""F212: one score for everything that happened to a name lately, traded once a day in an auction.

Signs and strengths are those of 2012-2017 (``_score``): judge the results by 2018-2021."""

import numpy as np

from . import Spec, Variant, extremes, partial, sector, sides
from . import _score as S


def book(D, cut=370, q=0.02, two=False, **kw):
    """The top ``q`` of the score long, the bottom short, on the day a name gets there. ``two``: only with two
    live events."""
    s, n = S.score(D, cut, **kw)
    x = extremes(np.where(D.top(2000), s, np.nan), q).astype(float)
    x[np.abs(np.nan_to_num(s)) < 1e-6] = 0
    new = x.copy()
    new[1:][x[1:] == x[:-1]] = 0
    new[0] = 0
    if two:
        new[n < 2] = 0
    return sides(D, new, cut)


def votes(D, need=2.0, least=2, one=False, top=2000, lo=0):
    """At 09:25 each source of events (results, brokers, filings, owners, news) votes with the sign of its last event,
    halved every three sessions: the sum first reaches ``need``, from ``least`` sources. ``one``: two events
    that day from one source and none alive elsewhere (control)."""
    s, n = S.by_source(D, -5)
    tot = s.sum(axis=0)
    k = np.abs(tot) >= need - 1e-9
    k &= (np.abs(s) > 0.2).sum(axis=0) >= least
    if one:
        k = ((n >= 2) & (np.abs(s) == 1)).any(axis=0) & ((np.abs(s) > 0.2).sum(axis=0) == 1)
    x = np.where(k & D.top(top, lo), np.sign(tot), 0.0)
    new = x.copy()
    new[1:][x[1:] == x[:-1]] = 0
    new[0] = 0
    return sides(D, new, -5)


MOC4, MOO4 = Spec(entry="moc", exit="close", days=4), Spec(entry="moo", exit="close", days=3)
MOO5 = Spec(entry="moo", exit="close", days=4)


def P(fn, **kw):
    return sector(partial(fn, **kw))


F = "signs and strengths from 2012-2017"
VARIANTS = [
    Variant("NE37", "main: score's top and bottom 2%, closing auction, 4 sessions", sector(book), MOC4, F),
    Variant("NE37", "opening auction, events to 09:20", P(book, cut=-5), MOO4, F),
    Variant("NE37", "two live events or more", P(book, two=True), MOC4, F),
    Variant("NE37", "equal weights", P(book, equal=True), MOC4, F),
    Variant("NE37", "without the kinds behind checked trades", P(book, skip=S.SPENT), MOC4, F),
    Variant("NE37", "event dates moved 30-90 sessions later (control)", P(book, late=1), MOC4, F),
    Variant("FT40", "main: votes of sources reach 2, opening auction, 5 sessions", sector(votes), MOO5, F),
    Variant("FT40", "three sources", P(votes, need=2.0, least=3), MOO5, F),
    Variant("FT40", "ranks 501-2000", P(votes, lo=500), MOO5, F),
    Variant("FT40", "two events of one source (control)", P(votes, one=True), MOO5, F),
]  # fmt: skip
