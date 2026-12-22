"""F223 (PF44, NE58): breaks that go on. An opening range breaks for good only where volume is extreme in
absolute terms (PF44: the size cell was seen in the round-3 table, the absolute threshold was not); after
news the orders swept away from the last price are the ones that lose, so the sweeper wins (NE58: the
reverse of F118, whose loss was seen on 2012-2021)."""

import numpy as np
import polars as pl

from . import Spec, Variant, hold, partial, sector
from . import _events as E
from . import _r4f as R  # noqa: F401 - adds its events to each year


def orb(D, least=10.0, most=1e9, news=True, until=60, m=5, lo=0, hi=500, wait=None):
    """Names over $20 whose first ``m`` minutes traded ``least`` to ``most`` times their normal dollars, with news (or
    without) since the previous close: in the direction of that first move at the first break of its range
    by ``until``; ``wait``: at that minute whatever the break."""
    v = np.where(D.top(hi, lo) & (D.pre["pc"] > 20), D.rvol(0, m), np.nan)
    p, o = D.price(m), D.opening("open", m)
    side = np.sign(p - o)
    with np.errstate(invalid="ignore"):
        ok = (v >= least) & (v < most) & np.isfinite(side) & (side != 0)
    d, j = np.nonzero(ok)
    k = (D.news_count(d, j, None, m) > 0) == news
    d, j = d[k], j[k]
    sd = side[d, j]
    if wait:
        return D.frame(d, j, wait, sd)
    top = np.nanmax(D.b.high[:, : m // 5], axis=1)[d, j]
    bot = np.nanmin(D.b.low[:, : m // 5], axis=1)[d, j]
    H, L = np.asarray(D.m.high[d, j, m:until]), np.asarray(D.m.low[d, j, m:until])
    with np.errstate(invalid="ignore"):
        hit = np.where(sd[:, None] > 0, top[:, None] < H, bot[:, None] > L)
    q = hit.any(axis=1)
    t = m + hit.argmax(axis=1) + 1
    return D.frame(d[q], j[q], t[q], sd[q])


def sweep(D, k=3.0, thin=True, lo=0, hi=1000, last=360, control=False):
    """First story or 8-K of 09:40-15:30: within 10 minutes a price ``k`` normal 20-minute moves away from the last
    one before the news was known: that way in the next minute. ``thin``: the minute before traded under 0.5% of
    a normal day's dollars. ``control``: the same clock time and name 5 sessions later, when it had no news
    for two hours."""
    e = D.events("story", "8-K").filter(pl.col("flag") | (pl.col("kind") == "8-K"))
    e = E.once(e.filter(pl.col("t").is_between(10, last)))
    d, j, t = E.cols(e, "d", "j", "t")
    if control:
        d = d + 5
        q = d < D.D
        d, j, t = d[q], j[q], t[q]
        q = D.news_count(d, j, t - 120, t) == 0
        d, j, t = d[q], j[q], t[q]
    q = E.member(D, d, j, hi, lo)
    d, j, t = d[q], j[q], t[q].astype(np.int64)
    if not d.size:
        return D.frame([], [], 0, [])
    px, vol = np.asarray(D.m.px[d, j], np.float64), np.asarray(D.m.volume[d, j], np.float64)
    i, r = np.arange(390), np.arange(d.size)
    seen = np.isfinite(px) & (i < t[:, None])
    p0 = np.where(seen.any(axis=1), px[r, 389 - np.argmax(seen[:, ::-1], axis=1)], np.nan)
    w = k * np.sqrt(4 * np.asarray(D.rv, np.float64)[d, np.minimum(t // 30, 12), j])
    ok = np.isfinite(p0) & (w > 0) & (w < 0.5)
    if thin:
        ok &= np.nan_to_num(px[r, t - 1] * vol[r, t - 1]) < 0.005 * D.pre["adv"][d, j]
    win = (i >= t[:, None]) & (i < t[:, None] + 10)
    H, L = np.asarray(D.m.high[d, j]), np.asarray(D.m.low[d, j])
    with np.errstate(invalid="ignore"):
        up = win & ((p0 * (1 + w))[:, None] < H)
        dn = win & ((p0 * (1 - w))[:, None] > L)
    a, b = (np.where(x.any(axis=1), x.argmax(axis=1), 999) for x in (up, dn))
    ok &= a != b  # neither side, or both in one minute
    at = np.minimum(a, b) + 1
    if control:  # still none when it trades
        ok &= D.news_count(d, j, t, np.minimum(at, 390)) == 0
    return D.frame(d[ok], j[ok], at[ok], np.where(a < b, 1, -1)[ok])


W = Spec(width=1)


def V(thesis, name, fn, spec=W, note=""):
    return Variant(thesis, name, sector(fn), spec, note, minutes=True)


N = "spreads just after news are wider than the model's half-hour average: the cost is too low"
VARIANTS = [
    V("PF44", "main: first 5 minutes over 10 times normal, news, first break, close", orb),
    V("PF44", "3 to 5 times normal (control)", partial(orb, least=3.0, most=5.0)),
    V("PF44", "over 5 times", partial(orb, least=5.0)),
    V("PF44", "over 10 times, without news", partial(orb, news=False)),
    V("PF44", "over 10 times, at 09:45 whatever the break", partial(orb, wait=15)),
    V("PF44", "over 10 times, out at 12:00", orb, Spec(width=1, exit="minute", at=150)),
    V("PF44", "over 10 times, ranks 501-1000", partial(orb, lo=500, hi=1000)),
    V("NE58", "main: swept 3 units after news, thin minute, close", sweep, W, N),
    V("NE58", "same break without news (control)", partial(sweep, control=True), W, N),
    V("NE58", "out after 30 minutes", sweep, hold(30, width=1), N),
    V("NE58", "ranks 501-1000, close", partial(sweep, lo=500), W, N),
    V("NE58", "next close", sweep, Spec(width=1, exit="close", days=1), N),
    V("NE58", "any first minute, close", partial(sweep, thin=False), W, N),
]
