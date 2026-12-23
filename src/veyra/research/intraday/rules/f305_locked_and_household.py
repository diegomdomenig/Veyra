"""F305 (round 5, pair p2_moves; M-01 and M-02): big falls, by whether shorts could get in and by who trades the
stock. Both are decided at 09:25, sold in the opening auction and covered in the closing auction, sector ETF at
the name's beta to it.

M-01, the gate. A stock that trades 10% down is under Rule 201 until the end of the next session. If the short
share of the locked session's off-exchange volume is at or over its norm, more shorts want in than can get in;
the rest sell in the first free opening auction. Forecast 25-35 gross later, cost 5.6; net of the never-locked
control about 34 in 2012-2017. Refuted if names as far down that were never locked earn the same, or if a short
share under the norm does.

M-02, households. After news that takes a stock down 4-8% before the open, the third of the members that retail
trades most goes on falling until the close, the third it trades least comes back. Forecast 35-50 gross later,
cost 5.5. Refuted if the gap between the thirds drops under 40 inside a rank group, or if size, price,
volatility or short selling sorts the same falls as well.

Bars for 2018-2021, fixed on 2012-2017. M-01: 25 gross, and at least 15 over both the never-locked names and
the locked names with a short share under the norm. M-02: 35 gross, and at least 40 between the thirds, over
all ranks and at equal size and volatility.

The pair's versions kept locked sessions in the retail norm and every name's retail marks ("as the pair ran it")."""

import numpy as np

from . import Spec, Variant, partial, ratio, sides
from . import _events as E
from . import _levels as L
from . import _moves5 as W
from . import _r4night as N
from .f35_residual_reversion import own
from .f224_borrow import failing

# --------------------------------------------------------------------------- M-01


def back2(D, x):
    """The value two sessions ago of ``x`` (2 + D, N)."""
    return x[: D.D]


def fell_twice(D):
    """(D, N) close to close over the two sessions that end two sessions ago, neither with a low of -10%."""
    r, lo = L.hist(D, "ret", 3), W.lows(D, 3)
    with np.errstate(invalid="ignore"):
        free = (lo[: D.D] > -0.10) & (lo[1 : D.D + 1] > -0.10)
    return np.where(free, (1 + r[: D.D]) * (1 + r[1 : D.D + 1]) - 1, np.nan)


def free_again(D):
    """(D, N) members over $5 that didn't trade 10% down yesterday: they may be sold short today."""
    with np.errstate(invalid="ignore"):
        return (
            D.top(2000)
            & (D.pre["pc"] > 5)
            & ~(D.pre["ssr_prev"] > 0)
            & (W.lows(D, 2)[1:-1] > -0.10)
        )


def gate(D, lo=-0.60, hi=-0.10, short="over", never=False, third=None, five=False, t=-5):
    """Names whose low the day before yesterday was between ``lo`` and ``hi`` under the close before and that
    are free today, sold. ``short``: short share of yesterday's off-exchange volume at or ``over`` its norm, or
    ``under``. ``never``: not locked on that day from the one before either. ``third``: of members by retail
    share. ``five``: the five most liquid of a session."""
    low, gap = back2(D, W.lows(D, 2)), W.short_gap(D)
    with np.errstate(invalid="ignore"):
        ok = (
            free_again(D) & (low > lo) & (low <= hi)
            if never
            else free_again(D) & (low >= lo) & (low < hi)
        )
        if short:
            ok &= gap >= 0 if short == "over" else gap < 0
    if never:
        ok &= ~(back2(D, L.hist(D, "ssr_prev", 2)) > 0)
    return _sold(D, ok, third, five, t)


def slow_fall(D, short="over", t=-5):
    """Control: 10% or more down over two sessions without a low of -10% in either."""
    with np.errstate(invalid="ignore"):
        ok = (
            free_again(D)
            & (fell_twice(D) <= -0.10)
            & (W.short_gap(D) >= 0 if short == "over" else True)
        )
    return _sold(D, ok, None, False, t)


def _sold(D, ok, third, five, t):
    if third is not None:
        ok = ok & (W.group(W.household(D), 3) == third)
    if five:
        r = np.where(ok, D.pre["rank"], np.inf)
        ok = ok & (np.argsort(np.argsort(r, axis=1, kind="stable"), axis=1) < 5)
    return sides(D, np.where(ok, -1, 0), t)


# --------------------------------------------------------------------------- M-02


def down(D, lo=0.04, hi=0.08, news=True):
    """(D, N) members over $5 that news has taken ``lo`` to ``hi`` down by the last pre-market price at 09:25."""
    r = ratio(E.premarket(D), D.pre["pc"]) - 1
    with np.errstate(invalid="ignore"):
        ok = D.top(2000) & (D.pre["pc"] > 5) & (r <= -lo) & (r > -hi)
    return ok & (N.news(D, -5) == news)


def trait(D, by):
    """(D, N) 0..1 the rank among members by what is known of a name before the session."""
    if by == "retail":
        return W.household(D)
    if by == "retail as the pair ran it":
        return W.household(D, clean=False)
    if by == "retail long before":  # nothing of the last month
        return W.household(D, w=120, skip=20)
    if by == "retail at equal size and volatility":
        return W.rank_within(W.retail_share(D), W.equal_cells(D))
    if by == "short":
        return L.crowding(D)
    x = {"size": -D.pre["mcap"], "price": -D.pre["pc"], "volatility": D.pre["sigma"]}[by]
    return L.pct_rank(np.where(D.top(2000), x, np.nan))


def household(D, third, by="retail", ranks=(0, 2000), t=-5, fails=None, **kw):
    """The fallers of one third (0, 1, 2 the highest) by the trait ``by``, sold. ``fails``: only names under
    this rank by fails to deliver over shares (dear to borrow)."""
    ok = down(D, **kw) & (W.group(trait(D, by), 3) == third) & D.top(ranks[1], ranks[0])
    if fails:
        with np.errstate(invalid="ignore"):
            ok &= L.pct_rank(np.where(D.top(2000), failing(D), np.nan)) < fails
    return sides(D, np.where(ok, -1, 0), t)


OC = Spec(entry="moo")


def V(thesis, name, fn, spec=OC, **kw):
    return Variant(thesis, name, partial(own, fn=partial(fn, **kw)), spec)


GATE = "main: locked, short share at or over norm, sold in the first free opening auction"
FREE = "control: lows of -8 to -10%, never locked, short share over norm"
UNDER = "control: locked, short share under norm"
SLOW = "control: 10% down over two sessions without a lock, short share over norm"
HOUSE, INST = "main: households, 4-8% down", "control: institutional names, 4-8% down"


def split(what, by, **kw):
    """The top and the bottom third by another trait or in another group of the same falls."""
    return [
        V("M-02", f"{what}, {n} third", household, third=k, by=by, **kw)
        for n, k in (("top", 2), ("bottom", 0))
    ]


SPLITS = {
    "ranks 1-500": ("retail", {"ranks": (0, 500)}),
    "ranks 501-1000": ("retail", {"ranks": (500, 1000)}),
    "ranks 1001-2000": ("retail", {"ranks": (1000, 2000)}),
    "retail at equal size and volatility": ("retail at equal size and volatility", {}),
    "retail share without the last month": ("retail long before", {}),
    "retail as the pair ran it": ("retail as the pair ran it", {}),
    "over 8% down, retail": ("retail", {"lo": 0.08, "hi": 1.0}),
    "control: small size": ("size", {}),
    "control: low price": ("price", {}),
    "control: volatility": ("volatility", {}),
    "control: short selling": ("short", {}),
}  # fmt: skip
VARIANTS = [
    V("M-01", GATE, gate),
    V("M-01", FREE, gate, lo=-0.10, hi=-0.08, never=True),
    V("M-01", UNDER, gate, short="under"),
    V("M-01", SLOW, slow_fall),
    V("M-01", "sold at 09:45", gate, Spec(), t=15),
    V("M-01", "the five most liquid names of a session", gate, five=True),
    V("M-01", "household names", gate, third=2),
    V("M-02", HOUSE, household, third=2),
    V("M-02", INST, household, third=0),
    V("M-02", "households, sold at 09:35", household, Spec(), third=2, t=5),
    V("M-02", "households, sold at 10:00", household, Spec(), third=2, t=30),
    V("M-02", "households without the top quarter by fails to deliver", household, third=2, fails=0.75),
    *[v for k, (by, kw) in SPLITS.items() for v in split(k, by, **kw)],
]  # fmt: skip
DIFFS = [
    *[(f"M-01 {GATE}", f"M-01 {k}") for k in (FREE, UNDER, SLOW)],
    (f"M-02 {HOUSE}", f"M-02 {INST}"),
    *[(f"M-02 {k}, top third", f"M-02 {k}, bottom third") for k in SPLITS],
]
