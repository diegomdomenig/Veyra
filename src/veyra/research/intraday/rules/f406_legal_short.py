"""F406 (round 6, family "locks": PX-02, FH-03, TR-05, MS-03): the shorts that Rule 201 still allows.

Story. A stock that news opens far down goes on falling to the close (NE68: sold in the opening auction 70.0, of
which 37.7 by 10:30). Once it has traded 10% down, shorts may only be offered above the bid until the next
evening: the fast form of the trade is forbidden, the slow form remains. Whoever wants to sell must wait to be
lifted, so bad news arrives slowly. Buyers are bargain hunters and shorts who take profit.

PX-02, the rule. Ranks 1-2000, over $5, news since the last close known by the open, opening print 8% or more under
the close that Rule 201 counts from, not on the threshold list. From 10:15 to 15:15, only while the name is locked:
an offer at the average price of the last 30 minutes (moved with the sector ETF) plus one normal residual
deviation of 30 minutes, widened by the square root of today's variance since 09:45 over normal (never narrowed).
Renewed every five minutes, live in the four minutes after the posting minute, always above the last price and
above the last minute's high, whole cents rounded up; filled only when a minute trades through it; first fill
of a name-day. Out in the closing auction, sector ETF at the name's beta.
FH-03: ranks 1-1000, opened 10% down, 10:00-10:45, the offer one cent above the last price and last high.
TR-05: ranks 1-1000 over $10, 0.5% or more under the day's average price at 10:00: the offer rests at that average
to 13:00.
MS-03: a name locked since yesterday that has set no new trigger by 15:30, the short share of the trigger day's
off-exchange volume at or over its norm (out the evening before): an offer from 15:31 to 15:59 a cent above the
last price and last high, bought back in the next closing auction. The critics are right that M-01's gain needs that
condition. The thesis's limit-on-close order can't be priced: the engine refuses every auction short under Rule
201. It returned no trade in the first run, so nothing had been seen when the offer took its place.

Controls. (1) The same offers in names that opened 8% down or more and aren't locked at that minute: the reason
is the law only if locked names 10-12% down earn more than free ones 8-10% down (column ``gap``). (2) The yardstick,
not a legal trade: the same names sold at the market at 10:15. (3) The same without news. (4) Bids one deviation
under the average in the same names. TR-05: an offer as far above the price as the average lay in the event
before, so not at the average. MS-03: a short share under the norm; names 8-10% down that never locked.

Forecast before pricing. PX-02 12-15 gross at 4 of cost, 400-500 fills a year; FH-03 18 at 3; TR-05 12 at 3; MS-03
12-18 at 6. Dead: PX-02 and FH-03 under 10 on fills, or under half of what the yardstick has left; TR-05 if the
control offer does as well or fills earn under 5; MS-03 under 15, or no better than its controls.

Known flaw of the test: an order that the price passes in its posting minute is filled by the engine at the next
minute's average, above the offer. Such a fill is legal but would have been made at the offer; their share is
counted apart (``px_e`` over ``limit``).

Seen on 2012-2017: nothing here goes on to 2018-2021, so there is no bar. PX-02 9.9 at 4.6 (t 1.2; 8.2 with every fill
booked at the offer) against 26.3 for the yardstick: under 10 and under half of it. The law matters (free names -29.2,
no news -33.4, bids -46.9 with t -5.1), but a fill picks the names that bounce. FH-03 20.8 at 5.8 (t 1.1), 13.2 booked
at the offer, 3.3 without the six best days. TR-05 19.9 (t 0.8), its control 22.6: the average is no special place.
MS-03 12.4 at 5.2 (t 1.4), of which the night is -10.8 (t -2.7): the gate is sold in the opening auction (M-01)."""

import numpy as np

from . import Spec, Variant, partial, ratio
from . import _levels as L
from . import _locks6 as K
from . import _moves5 as W
from . import _r4night as N
from .f35_residual_reversion import own

FIRST, LAST = 45, 345


def names(D, lo=0.08, hi=1.0, news=True, top=2000, price=5, t=FIRST):
    """Name-days that opened ``lo`` to ``hi`` down with (without) news known by the open."""
    g = K.opened(D, t)
    with np.errstate(invalid="ignore"):
        ok = D.top(top) & (D.pre["pc"] > price) & (g <= -lo) & (g > -hi) & ~D.early[:, None]
    ok &= K.lendable(D) & (N.news(D, 0) == news)
    return (*np.nonzero(ok), g)


def fair(D, d, j):
    """``f(t)``: the name's average price of the 30 minutes before t, moved with its sector ETF since."""
    s, b = np.maximum(D.sector[d, j], 0), np.nan_to_num(D.pre["beta_sec"][d, j], nan=1.0)
    b = np.where(D.sector[d, j] >= 0, b, 0)

    def sums(c):
        p, v = K.rows(D, "px", d, c), np.nan_to_num(K.rows(D, "volume", d, c))
        z = np.zeros((d.size, 1))
        a = np.concatenate([z, np.cumsum(np.nan_to_num(p) * v, axis=1)], axis=1)
        return a, np.concatenate([z, np.cumsum(v, axis=1)], axis=1), K.carried(p)

    (a, v, _), (sa, sv, sp) = sums(j), sums(s)

    def at(t):
        o = max(t - 30, 0)
        etf = ratio(sp[:, t - 1], ratio(sa[:, t] - sa[:, o], sv[:, t] - sv[:, o])) - 1
        return ratio(a[:, t] - a[:, o], v[:, t] - v[:, o]) * (1 + b * np.nan_to_num(etf))

    return at, lambda t: ratio(a[:, t], v[:, t])  # and the average since the open


def wild(D, d, j):
    """``f(t)``: root of today's variance of five-minute returns since 09:45 over normal, at least 1."""
    p = D.px[d, :, j].astype(np.float64)
    r = np.zeros(p.shape)
    r[:, 1:] = np.nan_to_num(ratio(p[:, 1:], p[:, :-1]) - 1)
    n = np.nan_to_num(np.asarray(D.rv, np.float64)[d, :, j])[:, np.arange(78) // 6]
    r[:, :3], n[:, :3] = 0, 0
    a, b = np.cumsum(r * r, axis=1), np.cumsum(n, axis=1)
    return lambda t: np.sqrt(np.fmax(ratio(a[:, t // 5 - 1], b[:, t // 5 - 1]), 1))


def _frame(D, d, j, g, i, t, exp, lim, slot, side=-1):
    d, j = d[i], j[i]
    return D.frame(d, j, t, np.full(i.size, side), limit=lim, expire=exp.astype(float), gap=g[d, j],
                   what=K.results_or_offering(D, d, j, 0), slot=slot)  # fmt: skip


def rest(D, locked=True, side=-1, k=1.0, lo=0.08, hi=1.0, news=True):
    """PX-02's orders. ``locked=False``: only while the name is free."""
    d, j, g = names(D, lo, hi, news)
    if not d.size:
        return D.frame([], [], 0, [], limit=np.zeros(0))
    lock = K.locked_by(K.rows(D, "low", d, j), D.pre["ref"][d, j], D.pre["ssr_prev"][d, j] > 0)
    f, w = fair(D, d, j)[0], wild(D, d, j)

    def limit(t):
        u = D.vol(t - 30, t, resid=True)[d, j]
        return f(t) * (1 - side * k * u * w(t))

    o = K.offers(D, d, j, range(FIRST, LAST + 1, 5), limit, lambda t: lock[:, t] == locked, side)
    return _frame(D, d, j, g, *o, side)


def yardstick(D, t=FIRST, **kw):
    """Not legal: every locked name of the list sold at the market at ``t`` (an offer far under the price)."""
    d, j, g = names(D, **kw)
    lock = K.locked_by(K.rows(D, "low", d, j), D.pre["ref"][d, j], D.pre["ssr_prev"][d, j] > 0)
    p = K.carried(K.rows(D, "px", d, j))[:, t - 1]
    q = np.flatnonzero(lock[:, t] & np.isfinite(p))
    return _frame(D, d, j, g, q, np.full(q.size, t), np.full(q.size, t + 5), 0.9 * p[q],
                  np.zeros(q.size, int))  # fmt: skip


def touch(D):
    """FH-03: one cent above the last price and the last minute's high, 10:00-10:45."""
    d, j, g = names(D, lo=0.10, top=1000, t=30)
    lock = K.locked_by(K.rows(D, "low", d, j), D.pre["ref"][d, j], D.pre["ssr_prev"][d, j] > 0)
    p, h = (K.carried(K.rows(D, x, d, j)) for x in ("px", "high"))
    o = K.offers(D, d, j, range(30, 75, 5), lambda t: np.fmax(p[:, t - 1], h[:, t - 1]) + 0.01,
                 lambda t: lock[:, t])  # fmt: skip
    return _frame(D, d, j, g, *o)


def average(D, elsewhere=False):
    """TR-05: at the average price since the open, 10:00-13:00. ``elsewhere``: as far above the 10:00 price as
    that average lay in the event before."""
    d, j, g = names(D, top=1000, price=10, t=30)
    lock = K.locked_by(K.rows(D, "low", d, j), D.pre["ref"][d, j], D.pre["ssr_prev"][d, j] > 0)
    mean = fair(D, d, j)[1]
    p = K.carried(K.rows(D, "px", d, j))[:, 29]
    far = ratio(mean(30), p) - 1
    with np.errstate(invalid="ignore"):
        q = np.flatnonzero(far >= 0.005)
    d, j, p, far, lock = d[q], j[q], p[q], far[q], lock[q]
    mean = fair(D, d, j)[1]
    other = np.concatenate([[np.nan], far[:-1]])[: far.size]

    def limit(t):
        return p * (1 + other) if elsewhere else mean(t)

    o = K.offers(D, d, j, range(30, 210, 5), limit, lambda t: np.ones(d.size, bool))
    x = _frame(D, d, j, g, *o)
    return x.with_columns(L.pl.Series("lock", lock[o[0], o[1]].astype(int)))


def evening(D, over=True, never=False, t=360):
    """MS-03, on the last locked session: one offer from 15:31 to 15:59, a cent above the last price and high."""
    low, gap = W.lows(D, 1)[:-1], W.short_gap(D)
    seen = np.fmin.reduce(np.asarray(D.b.low[:, : t // 5], np.float64), axis=1)
    with np.errstate(invalid="ignore"):
        ok = D.top(2000) & (D.pre["pc"] > 5) & ~D.early[:, None] & K.lendable(D)
        ok &= (ratio(seen, D.pre["ref"]) > 0.90) & (gap >= 0 if over else gap < 0)
        free = ~(D.pre["ssr_prev"] > 0)
        ok &= free & (low <= -0.08) & (low > -0.10) if never else ~free
    d, j = np.nonzero(ok)
    p, h = (K.carried(K.rows(D, x, d, j))[:, t - 1] for x in ("px", "high"))
    lim = K.cents(np.fmax(p, h) + 0.01, True)
    q = np.isfinite(lim)
    d, j, lim = d[q], j[q], lim[q]
    return D.frame(d, j, t, np.full(d.size, -1), limit=lim, expire=np.full(d.size, 388.0))


REST = Spec(entry="limit")
NEXT, NIGHT = Spec(entry="limit", days=1), Spec(entry="limit", exit="open", days=1)


def V(thesis, name, fn, spec=REST, **kw):
    return Variant(thesis, name, partial(own, fn=partial(fn, **kw)), spec, minutes=True)


MAIN = "main: offers in locked names that opened 8% down on news"
FREE = "control: the same offers while the name is not locked"
QUIET, BIDS = "control: locked, no news", "control: bids in the same locked names"
PHANTOM = "yardstick, not legal: sold at the market at 10:15"
AVG = "main: offer at the day's average price"
ELSE = "control: offer as far away, not at the average"
EVE = "main: last locked evening, short share over norm, to the next close"
UNDER, NEVER = (
    "control: short share under norm",
    "control: 8-10% down, never locked, short share over norm",
)
VARIANTS = [
    V("PX-02", MAIN, rest),
    V("PX-02", FREE, rest, locked=False),
    V("PX-02", QUIET, rest, news=False),
    V("PX-02", BIDS, rest, side=1),
    V("PX-02", PHANTOM, yardstick),
    V("FH-03", "main: a cent above the market, 10:00-10:45", touch),
    V("TR-05", AVG, average),
    V("TR-05", ELSE, average, elsewhere=True),
    V("MS-03", EVE, evening, NEXT),
    V("MS-03", "the night alone, to the next open", evening, NIGHT),
    V("MS-03", UNDER, evening, NEXT, over=False),
    V("MS-03", NEVER, evening, NEXT, never=True),
]
DIFFS = [
    *[(f"PX-02 {MAIN}", f"PX-02 {k}") for k in (FREE, QUIET, PHANTOM)],
    (f"TR-05 {AVG}", f"TR-05 {ELSE}"),
    (f"MS-03 {EVE}", f"MS-03 {UNDER}"),
    (f"MS-03 {EVE}", f"MS-03 {NEVER}"),
]
