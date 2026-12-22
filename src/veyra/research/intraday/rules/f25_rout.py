"""F25: the morning after a rout, forced sellers finish and the price recovers; a violent, falling
morning of its own keeps falling (TS9).

TS9 measures the first hour's volatility from 5-minute returns (1-minute bars don't exist for the
look-back of early 2012). The stock basket of FL34 ranks the 3-day loss and yesterday's retail share."""

import numpy as np
import polars as pl

from . import MAD, Spec, Variant, at, partial, ratio, sides
from . import _events as E
from . import _levels as L
from ._macro import only

IDX = ("SPY", "QQQ", "IWM")
SECT = ("XLB", "XLC", "XLE", "XLF", "XLI", "XLK", "XLP", "XLRE", "XLU", "XLV", "XLY")


def _slide(D, drop=0.04, n=3):
    """(D,) SPY's return over the last ``n`` sessions is below -``drop``."""
    r = L.hist(D, "ret", n)[:, D.etf["SPY"]]
    c = np.array([np.prod(1 + r[d : d + n]) for d in range(D.D)])
    return c - 1 < -drop


def slide(D, t=60, down=0.5, vol=0.0, names=("SPY", "IWM")):
    """After a 4% three-day fall of SPY: bought at ``t`` if SPY is down again by ``down`` daily
    volatilities (None: whatever the morning)."""
    i = D.etf["SPY"]
    on = _slide(D)
    if down is not None:
        on = on & (D.ret(None, t)[:, i] < -down * D.pre["sigma"][:, i])
    if vol:
        on = on & (D.rvol(0, t)[:, i] > vol)
    return sides(D, 1.0 * (on[:, None] & only(D, names)), t)


def basket(D, t=60, q=0.1):
    """The same mornings: the members with the worst three days and the most retail trading."""
    on = _slide(D)
    r = L.hist(D, "ret", 3)
    f = np.asarray(D.flow["rbuy"]).sum(axis=1) + np.asarray(D.flow["rsell"]).sum(axis=1)
    f = np.vstack(
        [np.full((1, D.N), np.nan), ratio(f, np.nansum(np.asarray(D.b.volume), axis=1))[:-1]]
    )
    x = np.zeros((D.D, D.N))
    for d in np.flatnonzero(
        on & (D.ret(None, t)[:, D.etf["SPY"]] < -0.5 * D.pre["sigma"][:, D.etf["SPY"]])
    ):
        loss = np.prod(1 + r[d : d + 3], axis=0) - 1
        ok = D.top(2000)[d] & np.isfinite(loss + f[d])
        s = (
            L.pct_rank(np.where(ok, -loss, np.nan)[None])[0]
            * L.pct_rank(np.where(ok, f[d], np.nan)[None])[0]
        )
        if ok.sum() > 100:
            x[d] = np.nan_to_num(s, nan=-1) >= np.nanquantile(s, 1 - q)
    return sides(D, x, t)


def morning_after(D, t=30, more=True, two=False, up=False, z=1.5, loc=0.2):
    """ETFs that lost over 1.5 daily volatilities yesterday and closed near the low; bought at 10:00
    when the first half hour sold on (``more``). ``two``: the day before was down too. ``up``: the
    mirror after a melt-up."""
    y, s = L.yesterday(D), -1 if up else 1
    x = (s * y.z < -z) & ((y.loc < loc) if not up else (y.loc > 1 - loc)) & only(D, IDX + SECT)
    if two:
        x &= L.hist(D, "ret", 2)[:-2] < 0
    if more:
        x &= s * D.ret(0, t) < 0
    return sides(D, s * x, t)


def _collapsed(D, z=3.0):
    y = L.yesterday(D)
    return D.top(2000) & (y.z < -z) & (y.rvol > 3) & (y.loc < 0.1)


def _news_yesterday(D, kinds):
    """(D, N) an event of these kinds in yesterday's session window or since; the first session of the
    data: unknown, so True."""
    m = E.mask(D, D.events(*kinds).filter(pl.col("t") <= 390))
    return np.vstack([np.ones((1, D.N), bool), m[:-1]])


def capitulation(D, pause=True, why=None):
    """Stocks that fell 3 volatilities on 3 times the volume to the low: still down at 10:00 and no
    longer falling, bought. ``why``: ``earnings`` yesterday, ``news`` of its own, or ``none``."""
    t = 30
    x = _collapsed(D) & (D.ret(None, t) < 0)
    if pause:
        x &= D.ret(15, t) >= 0
    if why:
        e = _news_yesterday(D, ("release",))
        n = _news_yesterday(D, ("story", "8-K", "rating", "offering", "13D"))
        x &= {"earnings": e, "news": n & ~e, "none": ~n & ~e}[why]
    low = np.fmin.reduce(np.asarray(D.b.low[:, : t // 5]), axis=1).astype(float)
    return sides(D, 1.0 * x, t, stop=low)


def gap_down(D):
    """The same stocks bought in the opening auction when the pre-market shows a gap below -1."""
    return sides(D, 1.0 * (_collapsed(D) & (E.gap_seen(D, "SPY")[1] < -1)), -5)


def violent(D, over=2.5, move=0.5, names=IDX, prev=False, up=False):
    """At 10:30: the first hour's realised variance over ``over`` times its median of 20 sessions, and
    the price down: short. ``up``: the same with the price up (control), also short."""
    c = D.back("close", 20)[:, :12].astype(np.float64)
    o = np.concatenate([L._front(D, L._year(D.year - 1, "open"), 20), D.opening("open", 60)])
    r = ratio(c, np.concatenate([o[:, None], c[:, :-1]], axis=1)) - 1
    v = np.nansum(r * r, axis=1)
    v = np.where(v > 0, v, np.nan)
    med = np.array([np.nanmedian(v[d : d + 20], axis=0) for d in range(D.D)])
    s = ratio(D.ret(None if prev else 0, 60), MAD * D.vol(None if prev else 0, 60))
    x = (ratio(v[20:], med) > over) & ((s > move) if up else (s < -move)) & only(D, names)
    return sides(D, -1.0 * x, 60)


U = Spec(hedge=None)
ON = Spec(exit="open", days=1, hedge=None)
VARIANTS = [
    Variant("FL34", "main: SPY and IWM, 10:30 to close", slide, U),
    Variant("FL34", "10:00", partial(slide, t=30), U),
    Variant("FL34", "11:30", partial(slide, t=120), U),
    Variant("FL34", "whatever the morning", partial(slide, down=None), U),
    Variant("FL34", "first-hour volume over 1.5x", partial(slide, vol=1.5), U),
    Variant("FL34", "to the next open", slide, ON),
    Variant("FL34", "worst and most retail-held stocks", basket, Spec()),
    Variant("TS18", "main: sold on in the first half hour, 10:00 to close", morning_after, U),
    Variant("TS18", "whatever the first half hour", partial(morning_after, more=False), U),
    Variant("TS18", "exit 13:00", morning_after, at(210, hedge=None)),
    Variant("TS18", "to the next open", morning_after, ON),
    Variant("TS18", "two down days", partial(morning_after, two=True), U),
    Variant("TS18", "mirror after a melt-up", partial(morning_after, up=True), U),
    Variant("TS96", "main: paused at 10:00, to close", capitulation, Spec()),
    Variant("TS96", "no pause needed", partial(capitulation, pause=False), Spec()),
    Variant("TS96", "gap down, open to close", gap_down, Spec(entry="moo")),
    Variant("TS96", "earnings yesterday (control)", partial(capitulation, why="earnings"), Spec()),
    Variant("TS96", "other news yesterday", partial(capitulation, why="news"), Spec()),
    Variant("TS96", "no news yesterday", partial(capitulation, why="none"), Spec()),
    Variant("TS9", "main: short 10:30 to 15:00", violent, at(330, hedge=None)),
    Variant("TS9", "to the close", violent, U),
    Variant("TS9", "variance over 2x", partial(violent, over=2.0), at(330, hedge=None)),
    Variant("TS9", "variance over 4x", partial(violent, over=4.0), at(330, hedge=None)),
    Variant("TS9", "from the previous close", partial(violent, prev=True), at(330, hedge=None)),
    Variant("TS9", "sector ETFs", partial(violent, names=SECT), at(330, hedge=None)),
    Variant("TS9", "price up (control), short too", partial(violent, up=True), at(330, hedge=None)),
]  # fmt: skip
