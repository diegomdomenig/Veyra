"""F145: price-target changes, ranked each day, and targets that cross the price.

A change is against the same broker's previous target on the name in the last two years, split-adjusted; targets come
from headlines (31-87% of items a year)."""

import numpy as np
import polars as pl

from . import Spec, Variant, extremes, partial, ratio, sector, sides
from . import _events as E
from . import _ratings as A


def changes(D):
    e = A.items(D).filter(
        pl.col("pt_new").is_not_null() & (pl.col("pt0") > 0) & (pl.col("broker") != "")
    )
    d, j, new, old, ref0 = E.cols(e, "d", "j", "pt_new", "pt0", "ref0")
    now = D.pre["ref"][d, j]
    up = ratio(new, now) - 1
    ch = np.clip(ratio(new, old) - 1, -0.6, 1.5)
    mv = np.clip(ratio(now, ref0) - 1, -0.8, 3.0)
    return e.with_columns(ch=pl.Series(ch), mv=pl.Series(mv), up=pl.Series(up), up0=pl.Series(ratio(old, ref0) - 1),
                          raise_=pl.Series(ratio(new, old) - 1)).filter(pl.col("up").is_between(-0.9, 3.0))  # fmt: skip


def rank(D, t=-5, surprise=False, q=0.2, results=False, top=1000):
    """The average change of target per name since the previous close (at 15:40: up to then), its top against its bottom
    fifth, at least ten names, none with results in the last 2 sessions. ``surprise``: less the stock's own return
    since the broker's previous target."""
    e = changes(D).filter(pl.col("t") <= min(t, 365) if t > 0 else pl.col("t") <= -5)
    v = pl.col("ch") - pl.col("mv") if surprise else pl.col("ch")
    g = e.group_by("d", "j").agg(v.sort().mean().alias("v")).sort("d", "j")
    d, j, v = E.cols(g, "d", "j", "v")
    x = np.full((D.D, D.N), np.nan)
    x[d, j] = v
    ok = D.top(top)
    if not results:
        ok = ok & ~A.after_results(D)
    return sides(D, extremes(np.where(ok, x, np.nan), q, 10), t)


def cross(D, side=0, when="open", low=-0.05, buy=False, top=1000):
    """No rating change, and the new target is ``low`` or more under the previous close after having been over the price
    then: short. Over 40% above it and raised by 15%: long. ``buy``: only names still rated buy (shorts)."""
    e = changes(D).filter(pl.col("side") == 0).filter(pl.col("action").fill_null(0) == 0)
    e = e.filter(pl.col("t") <= -5 if when == "open" else pl.col("t").is_between(1, 330))
    s = pl.when((pl.col("up") <= low) & (pl.col("up0") >= 0)).then(-1).when(
        (pl.col("up") >= 0.4) & (pl.col("raise_") >= 0.15)).then(1).otherwise(0)  # fmt: skip
    e = e.with_columns(g=s).filter(pl.col("g") != 0)
    if side:
        e = e.filter(pl.col("g") == side)
    if buy:
        e = e.filter(pl.coalesce("lev", "lev0") == 1)
    e = E.once(e)
    d, j, t, g = E.cols(e, "d", "j", "t", "g")
    k = E.member(D, d, j, top)
    at = np.full(d.size, -5) if when == "open" else -(-(t + 5) // 5) * 5
    return D.frame(d[k], j[k], at[k], g[k])


def P(fn, **kw):
    return sector(partial(fn, **kw))


def moo(n):
    return Spec(entry="moo", exit="close", days=n)


moc = Spec(entry="moc", exit="close", days=1)
VARIANTS = [
    Variant("EV127", "main: 09:35, raises against cuts, close", P(rank, t=5), Spec()),
    Variant("EV127", "at the open, close", P(rank), moo(0)),
    Variant("EV127", "at the open, 3 sessions", P(rank), moo(3)),
    Variant("EV127", "less the stock's return, open to close", P(rank, surprise=True), moo(0)),
    Variant("EV127", "less the stock's return, 3 sessions", P(rank, surprise=True), moo(3)),
    Variant("EV127", "at the close, next close", P(rank, t=370), moc),
    Variant(
        "EV127",
        "at the close, less the stock's return, next close",
        P(rank, t=370, surprise=True),
        moc,
    ),
    Variant("EV127", "just after results too, open to close", P(rank, results=True), moo(0)),
    Variant("EV128", "main: hidden changes, open, 3 sessions", P(cross), moo(3)),
    Variant("EV128", "same day", P(cross), moo(0)),
    Variant("EV128", "target under the price, short, 3 sessions", P(cross, side=-1), moo(3)),
    Variant("EV128", "target 40% over it and raised, long, 3 sessions", P(cross, side=1), moo(3)),
    Variant(
        "EV128",
        "still rated buy, target under the price, 3 sessions",
        P(cross, side=-1, buy=True),
        moo(3),
    ),
    Variant(
        "EV128",
        "during the session, 5 minutes later, 3 sessions",
        P(cross, when="day"),
        Spec(exit="close", days=3),
    ),
]
