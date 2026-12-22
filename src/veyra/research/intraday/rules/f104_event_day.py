"""F104: the move since a day's event goes on overnight and into the next session."""

import numpy as np
import polars as pl

from . import Spec, Variant, extremes, partial, sector, sides
from . import _events as E

ALL = ("story", "8-K", "release", "rating", "insider", "13D", "offering")


def book(D, kinds=("story", "8-K"), night=False, hi=325, full=False, q=1 / 3, top=1000, lo=0, t=360,
         rest=False):  # fmt: skip
    """At 15:30, names with an event (stories: the first in 24 hours) in the session up to ``hi``
    (``night``: since the previous 15:30, measured from the previous close) by the residual
    move since the minute before it (``full``: of the whole day), over its normal size: the top and
    bottom ``q``. ``rest``: the names without any event instead, faded."""
    e = D.events(*kinds).filter((pl.col("kind") != "story") | pl.col("flag"))
    if night:
        late = e.filter(pl.col("t") > t).with_columns(pl.col("d") + 1, t=-9000)
        e = pl.concat([e.filter(pl.col("t") <= t - 5), late.filter(pl.col("d") < D.D)])
    else:
        e = e.filter(pl.col("t").is_between(10, hi))
    d, j, t0 = E.cols(E.once(e), "d", "j", "t")
    x = np.full((D.D, D.N), np.nan)
    if rest:
        x = D.resid(D.ret(None, t)) / D.vol(None, t, resid=True)
        x[d, j] = np.nan
    else:
        a = -1 if full else np.where(t0 < 5, -1, (t0 - 1) // 5 * 5)
        x[d, j] = E.move(D, d, j, a, t)[1]
    x = np.where(D.top(top, lo), x, np.nan)
    return sides(D, extremes(x, q, 10) * (-1 if rest else 1), t, z=x)


day2 = sector(book)
pooled = partial(book, kinds=ALL, night=True, q=0.2, hi=355)


def moc(exit, **kw):
    return Spec(entry="moc", exit=exit, days=1, **kw)


VARIANTS = [
    Variant("EV19", "main: news of the session, close to 10:30", day2, moc("minute", at=60)),
    Variant("EV19", "close to open", day2, moc("open")),
    Variant("EV19", "close to close", day2, moc("close")),
    Variant("EV19", "sorted on the whole day (control), to 10:30", sector(partial(book, full=True)),
            moc("minute", at=60)),
    Variant("EV19", "events before 12:00, to 10:30", sector(partial(book, hi=150)), moc("minute", at=60)),
    Variant("EV156", "main: every event, close to close", sector(pooled), moc("close")),
    Variant("EV156", "close to open", sector(pooled), moc("open")),
    Variant("EV156", "sorted on the whole day (control)", sector(partial(pooled, full=True)), moc("close")),
    Variant("EV156", "without earnings", sector(partial(pooled, kinds=tuple(k for k in ALL if k != "release"))),
            moc("close")),
    Variant("EV156", "ranks 1001-2000", sector(partial(pooled, top=2000, lo=1000)), moc("close")),
    Variant("EV156", "names without events, faded", sector(partial(pooled, rest=True, q=0.05)), moc("close"),
            "the other half of the book"),
]  # fmt: skip
