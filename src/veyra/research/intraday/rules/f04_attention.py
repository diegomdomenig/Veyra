"""F4: yesterday's attention brings retail orders to today's open, which starts too high."""

import numpy as np
import polars as pl

from . import Spec, Variant, at, extremes, partial, sector, sides
from . import _events as E


def ranks(x, ok):
    """(D, N) share of the session's names (``ok``) below, 0-1."""
    y = np.where(ok & np.isfinite(x), x, np.inf)
    r = np.argsort(np.argsort(y, axis=1, kind="stable"), axis=1).astype(float)
    return np.where(
        np.isfinite(y), r / np.maximum(np.isfinite(y).sum(axis=1, keepdims=True), 1), np.nan
    )


def yesterday(x):
    return np.concatenate([np.full((1, x.shape[1]), np.nan), x[:-1]]).astype(np.float64)


def articles(D):
    """Items of any kind on the name in the previous session and since, up to 09:25."""
    key = "_articles"
    if key not in D.__dict__:
        e = D.events("story", "list")
        n = np.zeros((D.D + 1, D.N))
        d, j, t = E.cols(e, "d", "j", "t")
        np.add.at(n, (d + 1, j), 1)
        n = n[:-1]
        k = t <= -5
        np.add.at(n, (d[k], j[k]), 1)
        D.__dict__[key] = n
    return D.__dict__[key]


def attention(D, top=2000, only_news=False):
    ok = D.top(top)
    n = ranks(articles(D), ok)
    if only_news:
        return n
    r = yesterday(D.after["ret"])
    r = np.abs(r - D.pre["beta"] * r[:, [D.etf["SPY"]]]) / D.pre["sigma"]
    return (n + ranks(r, ok) + ranks(yesterday(D.rvol(0, 390)), ok)) / 3


def fade(
    D,
    q=0.05,
    t=-5,
    gap=None,
    up=False,
    retail=False,
    only_news=False,
    fresh=True,
    side=-1,
    top=2000,
):
    """Short the ``q`` most noticed names. ``gap``: whose gap (at 09:25 the one to expect) is over this
    many normal nights (negative: under it). ``up``: that rose the day before. ``retail``: in the
    top third by yesterday's share of retail prints. ``fresh=False``: without a story of their own
    or an 8-K since the close."""
    x = extremes(attention(D, top, only_news), q) == 1
    with np.errstate(invalid="ignore", divide="ignore"):
        if gap is not None:
            g = E.gap_seen(D)[1] if t < 0 else D.resid(D.opening("r_on", t)) / D.pre["sig_on"]
            x &= (g > gap) if gap >= 0 else (g < gap)
        if up:
            r = yesterday(D.after["ret"])
            x &= r - r[:, [D.etf["SPY"]]] > 0
        if retail:
            f = [np.asarray(D.flow[k]).sum(axis=1, dtype=np.float64) for k in ("rbuy", "rsell")]
            s = yesterday((f[0] + f[1]) / np.nansum(np.asarray(D.b.volume), axis=1))
            x &= ranks(s, D.top(top)) > 2 / 3
    if not fresh:
        d, j = np.nonzero(x)
        has = E.own_news(D, d, j, t)
        x[d[has], j[has]] = False
    return sides(D, side * x, t)


def movers(D, least=0.03, side=0, own=None, top=2000):
    """Names in a list article from 04:00 to 09:25: gainers (last pre-market price over 3% up) short,
    losers long. ``side``: 1 gainers, -1 losers only; ``own``: with / without an event of its own."""
    e = E.once(D.events("list").filter(pl.col("t").is_between(-330, -5)))
    d, j = E.cols(e, "d", "j")
    with np.errstate(invalid="ignore", divide="ignore"):
        r = (E.premarket(D) / D.pre["pc"] - 1)[d, j]
        k = (np.abs(r) >= least) & E.member(D, d, j, top)
        if side:
            k &= np.sign(r) == side
    if own is not None:
        k &= E.own_news(D, d, j, -5) == own
    return D.frame(d[k], j[k], -5, -np.sign(r[k]), gap=r[k])


def moo(m=None):
    return Spec(entry="moo") if m is None else Spec(entry="moo", exit="minute", at=m)


ev = sector(partial(fade, gap=1.0, fresh=False))
VARIANTS = [
    Variant("FL26", "main: top 5%, open to close", fade, moo()),
    Variant("FL26", "to 11:00", fade, moo(90)),
    Variant("FL26", "to 13:00", fade, moo(210)),
    Variant("FL26", "09:35 after a higher open, close", partial(fade, t=5, gap=0.0), Spec()),
    Variant("FL26", "09:35 after a higher open, 11:00", partial(fade, t=5, gap=0.0), at(90)),
    Variant("FL26", "after an up day", partial(fade, up=True), moo()),
    Variant("FL26", "many retail prints", partial(fade, retail=True), moo()),
    Variant("FL26", "09:35 after a higher open, many retail prints", partial(fade, t=5, gap=0.0, retail=True), Spec()),
    Variant("EV21", "main: gap over 1 unit, no fresh event, close", ev, moo()),
    Variant("EV21", "to 10:30", ev, moo(60)),
    Variant("EV21", "to 12:00", ev, moo(150)),
    Variant("EV21", "articles only", sector(partial(fade, gap=1.0, fresh=False, only_news=True)), moo()),
    Variant("EV21", "gap down, bought", sector(partial(fade, gap=-1.0, fresh=False, side=1)), moo()),
    Variant("EV44", "main: listed movers, 11:00", sector(movers), moo(90)),
    Variant("EV44", "10:00", sector(movers), moo(30)),
    Variant("EV44", "close", sector(movers), moo()),
    Variant("EV44", "gainers only, 11:00", sector(partial(movers, side=1)), moo(90)),
    Variant("EV44", "losers only, 11:00", sector(partial(movers, side=-1)), moo(90)),
    Variant("EV44", "gainers without an event of their own", sector(partial(movers, side=1, own=False)), moo(90)),
    Variant("EV44", "gainers with an event (control)", sector(partial(movers, side=1, own=True)), moo(90)),
]  # fmt: skip
