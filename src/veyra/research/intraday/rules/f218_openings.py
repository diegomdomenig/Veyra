"""F218e (round 4: CF39, PF21): opening auctions that were too large, too late or too far from the
pre-market price. The sign (against the gap) comes from round 3's table on 2012-2021 (TS28, FL30), so
2018-2021 is not a clean judge of CF39; the split by where the first minutes' volume trades (PF21) is new."""

import numpy as np

from . import Spec, Variant, at, partial, ratio, sector
from . import _events as E


def _gap(D, t):
    with np.errstate(invalid="ignore", divide="ignore"):
        g = D.resid(D.opening("r_on", t))
        return g, g / D.pre["sig_on"]


def heavy(D, k=4.0, late=0, z=1.0, t=30, order="market", news=False, top=1000, either=False):
    """Names whose opening auction was over ``k`` times normal, or printed over ``late`` minutes late (both,
    unless ``either``), gap over ``z`` normal nights, without an item of their own: against the gap at ``t``
    (``limit``: resting at the opening print from ``t`` = 5 to 10:00)."""
    g, s = _gap(D, t)
    with np.errstate(invalid="ignore"):
        big = ratio(D.opening("open_vol", t), D.pre["open_vol20"]) > k if k else np.ones_like(g, bool)
        slow = (D.at_open["open_t"] > late) & (D.at_open["open_t"] <= t) if late else np.ones_like(big)
        x = (big | slow if either else big & slow) & (np.abs(s) > z) & D.top(top) & D.opening("open_ok", t)
    c = D.cal
    x &= ~(c["opex"] | c["russell"] | c["msci"]).to_numpy()[:, None]
    d, j = np.nonzero(x)
    own = E.own_news(D, d, j, t)
    d, j = d[own == news], j[own == news]
    sd = -np.sign(g[d, j])
    if order == "limit":
        return D.frame(d, j, t, sd, limit=D.opening("open", t)[d, j], expire=np.full(d.size, 30, np.int32))
    return D.frame(d, j, t, sd)


def doubted(D, lo=0.0, hi=0.2, z=1.5, k=3.0, side=-1, top=1000, quiet=False):
    """At 09:45: the opening print lies over ``z`` units (half a normal night) from the last price between
    09:20 and 09:30, on ``k`` times the normal auction, and the share of the volume of 09:30-09:45 in minutes
    that averaged within a quarter unit of the print is in [lo, hi): against the print's jump."""
    a, b = (np.asarray(D.m.ext_close[:, :, q], np.float64) for q in (64, 65))
    pre = np.where(np.isfinite(b), b, a)
    o, u = D.opening("open", 5), 0.5 * D.pre["sig_on"]
    with np.errstate(invalid="ignore", divide="ignore"):
        s = (o / pre - 1) / u
        x = (np.abs(s) > z) & (D.opening("open_vol", 5) / D.pre["open_vol20"] > k)
        x &= D.top(top) & D.opening("open_ok", 5)
    d, j = np.nonzero(x)
    p, v = (np.asarray(f[d, j, :15], np.float64) for f in (D.m.px, D.m.volume))
    v = np.nan_to_num(v)
    with np.errstate(invalid="ignore", divide="ignore"):
        near = np.abs(p / o[d, j][:, None] - 1) < 0.25 * u[d, j][:, None]
        share = np.where(near, v, 0).sum(axis=1) / v.sum(axis=1)
        ok = (share >= lo) & (share < hi)
    if quiet:
        ok &= ~E.own_news(D, d, j, 15)
    d, j = d[ok], j[ok]
    return D.frame(d, j, 15, side * np.sign(s[d, j]))


P = sector


def V(name, fn, spec):
    return Variant("PF21", name, fn, spec, minutes=True)


R = Spec(entry="limit")
VARIANTS = [
    Variant("CF39", "main: auction over 4x, limit at the print to 10:00, out at the close", P(partial(heavy, t=5, order="limit")), R),
    Variant("CF39", "auction over 4x, market at 10:00", P(heavy), Spec()),
    Variant("CF39", "over 5 minutes late, market at 10:00", P(partial(heavy, k=0, late=5)), Spec()),
    Variant("CF39", "large and late, market at 10:00", P(partial(heavy, late=2)), Spec()),
    Variant("CF39", "auction over 4x, ranks 1-500, market at 10:00", P(partial(heavy, top=500)), Spec()),
    Variant("CF39", "news of its own, auction over 4x, market at 10:00 (control)", P(partial(heavy, news=True)), Spec()),
    Variant("CF39", "normal auction, same gap, market at 10:00 (control)", P(partial(heavy, k=0)), Spec()),
    V("main: under 20% near the print, against it to 11:00", P(doubted), at(90)),
    V("to the close", P(doubted), Spec()),
    V("no news of its own", P(partial(doubted, quiet=True)), at(90)),
    V("all 2000", P(partial(doubted, top=2000)), at(90)),
    V("over 50% near the print, with it", P(partial(doubted, lo=0.5, hi=1.1, side=1)), at(90)),
    V("20 to 50% near the print, against it (control)", P(partial(doubted, lo=0.2, hi=0.5)), at(90)),
]  # fmt: skip
