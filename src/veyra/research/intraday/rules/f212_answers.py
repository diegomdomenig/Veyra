"""F212: two events that belong together: insiders buy after bad news, a second red flag, insiders sell into a
buyback."""

import numpy as np
import polars as pl

from . import (
    Spec,
    Variant,
    _flags,  # noqa: F401 - adds ``+flag``
    partial,
    sector,
)
from . import _events as E
from . import _more as M


def bad(D, offer=True):
    """(D, N) sessions with a bad event: an offering, a lawsuit, a report without the results release, an abrupt
    departure, a late notice, a short seller's report."""
    e = M.ev(D, "offering", "+legal", "+norelease", "+mgmt", "+nt", "+short")
    k = pl.col("kind")
    q = ((k == "+legal") & pl.col("tag").is_in(["solicit", "probe"])) | (k == "+norelease") | (
        (k == "+mgmt") & pl.col("flag")) | (k == "+nt") | (k == "+short")  # fmt: skip
    return E.mask(D, e.filter(q | (k == "offering") if offer else q))


def answer(D, after=True, cxo=False, offer=True, usd=25_000, top=2000, lo=0):
    """A purchase over ``usd`` reported since the last close, one to ten sessions after a bad event: long.
    ``after`` False: none in 40 sessions (control; from the year's 41st session on)."""
    e = M.ev(D, "insider", q=pl.col("tag") == "cxo") if cxo else M.ev(D, "+buy", q=pl.col("value") >= usd)
    d, j = E.cols(E.once(e.filter(pl.col("t") <= -5)), "d", "j")
    m = bad(D, offer)
    k = E.member(D, d, j, top, lo)
    if after:
        k &= E.lately(m, 10)[d, j]
    else:
        k &= ~E.lately(m, 40)[d, j] & ~m[d, j] & (d >= 40)
    return D.frame(d[k], j[k], -5, np.ones(k.sum()))


def second(D, how="second", harmless=False, top=2000, lo=0):
    """A red flag within 180 days of a different one (``first``: of none): short in the next auction."""
    e = M.ev(D, "+flag", q=(pl.col("flag") == harmless) & (pl.col("t") <= -5))
    near = (pl.col("x") <= 180).fill_null(False)
    e = E.once(e.filter(near if how == "second" else ~near))
    d, j = E.cols(e, "d", "j")
    k = E.member(D, d, j, top, lo)
    return D.frame(d[k], j[k], -5, -np.ones(k.sum()))


def both(D, near=True, two=False):
    """A discretionary sale over $1m and a fifth of the holding by an officer (the table's floor) within ten sessions of
    a buyback story: short. ``near`` False: no buyback in 60 sessions (control)."""
    e = M.ev(D, "+sale", q=(pl.col("tag") == "free") & (pl.col("t") <= -5))
    if two:
        e = e.filter(pl.col("flag"))
    d, j = E.cols(E.once(e), "d", "j")
    m = E.mask(D, M.ev(D, "+buyback"))
    k = E.member(D, d, j)
    k &= E.lately(m, 10)[d, j] if near else ~E.lately(m, 60)[d, j] & (d >= 60)
    return D.frame(d[k], j[k], -5, -np.ones(k.sum()))


def moo(n):
    return Spec(entry="moo", exit="close", days=n - 1)


def P(fn, **kw):
    return sector(partial(fn, **kw))


R3 = "side known from the round-3 table"
VARIANTS = [
    Variant("NE38", "main: insider buys within 10 sessions of a bad event, 5 sessions", sector(answer), moo(5), R3),
    Variant("NE38", "to the next close", sector(answer), moo(2), R3),
    Variant("NE38", "offerings left out", P(answer, offer=False), moo(5), R3),
    Variant("NE38", "chief executive or finance chief", P(answer, cxo=True), moo(5), R3),
    Variant("NE38", "no bad event in 40 sessions (control)", P(answer, after=False), moo(5), R3),
    Variant("NE39", "main: second red flag in 180 days, short 10 sessions", sector(second), moo(10), R3),
    Variant("NE39", "5 sessions", sector(second), moo(5), R3),
    Variant("NE39", "ranks 1001-2000", P(second, lo=1000), moo(10), R3),
    Variant("NE39", "first flag", P(second, how="first"), moo(10), R3),
    Variant("NE39", "two harmless items (control)", P(second, harmless=True), moo(10), R3),
    Variant("NE40", "main: officers sell within 10 sessions of a buyback, short 10 sessions", sector(both), moo(10), R3),
    Variant("NE40", "5 sessions", sector(both), moo(5), R3),
    Variant("NE40", "two sellers", P(both, two=True), moo(10), R3),
    Variant("NE40", "no buyback in 60 sessions (control)", P(both, near=False), moo(10), R3),
]  # fmt: skip
