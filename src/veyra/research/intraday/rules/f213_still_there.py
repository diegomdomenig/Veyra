"""F213: evening events whose move still stands before the open, and what the morning did with it."""

import numpy as np
import polars as pl

from . import Spec, Variant, partial, sector
from . import _events as E
from . import _more as M
from . import _night as N

EVENTS = ("8-K", "rating", "+deal", "+contract", "+fda", "+buyback", "+legal", "+mgmt", "+rumor", "+short", "13D")


def quiet(D):
    """Evening events (16:00-19:30) that are not results, of names without results since the last close:
    d, j, t."""
    e = M.ev(D, "story", *EVENTS).filter(
        (pl.col("t") < E.NIGHT) & (pl.col("d") > 0) & (pl.col("t") % 1440).is_between(390, 600)
        & ~((pl.col("kind") == "8-K") & pl.col("flag"))
        & ~((pl.col("kind") == "story") & (pl.col("tag") == "earnings")))  # fmt: skip
    e = E.once(e)
    r = D.events("release", "8-K").filter((pl.col("kind") == "release") | pl.col("flag"))
    m = E.mask(D, r.filter(pl.col("t") <= -5))
    d, j, t = E.cols(e, "d", "j", "t")
    k = ~m[d, j]
    return d[k], j[k], t[k]


def dollars(D, d, j, a, z):
    """Extended-hours dollars in buckets [a, z) of :mod:`_night` over a normal day's."""
    p, v = D.m.data["ext_px"], D.m.data["ext_volume"]
    out = np.zeros(d.size)
    if a < N.NEVE:
        s = slice(66 + a, 66 + min(z, N.NEVE))
        out += np.nansum(np.asarray(p[d - 1, j, s], np.float64) * np.asarray(v[d - 1, j, s]), axis=1)
    if z > N.NEVE:
        s = slice(max(a, N.NEVE) - N.NEVE, z - N.NEVE)
        out += np.nansum(np.asarray(p[d, j, s], np.float64) * np.asarray(v[d, j, s]), axis=1)
    with np.errstate(invalid="ignore", divide="ignore"):
        return out / D.pre["adv"][d, j]


def held(D, least=0.5, most=np.inf, z=2.0, busy=0.0, top=2000, lo=0):
    """The move in the half hour after the event, over ``z`` normal nights, of which a share between ``least`` and
    ``most`` stands at 09:25: with it."""
    d, j, t = quiet(D)
    b = N.bucket(t)
    r, p0, _ = N.move(D, d, j, b, b + 7)
    now = E.premarket(D)[d, j] / p0 - 1
    with np.errstate(invalid="ignore", divide="ignore"):
        left = now / r
        k = E.member(D, d, j, top, lo) & (np.abs(r) >= z * D.pre["sig_on"][d, j])
        k &= (left >= least) & (left < most)
        if busy:
            k &= dollars(D, d, j, 0, N.NALL) >= busy
    return D.frame(d[k], j[k], -5, np.sign(r[k]), left=left[k])


def undone(D, thin=True, event=True, z=2.0, only=0):
    """An event of the evening (results too) and a move over ``z`` normal nights by 20:00; between 07:00 and
    09:25 a quarter to three quarters of it is given back on less than half of the evening's dollars: with the
    evening. ``thin=False``: on more dollars than the evening's, with the morning. ``event=False``: names
    without any news since the close (control)."""
    if event:
        e = M.ev(D, "story", "release", *EVENTS).filter((pl.col("t") < E.NIGHT) & (pl.col("d") > 0))
        d, j = E.cols(E.once(e), "d", "j")
    else:
        d, j = np.nonzero(D.top(2000))
        k = (d > 0) & (D.news_count(d, j, None, -5) == 0)
        # only names that traded in the last evening hours can qualify
        d, j = d[k], j[k]
        k = np.isfinite(np.asarray(D.m.ext_close[d - 1, j, 66:114])).any(axis=1)
        d, j = d[k], j[k]
    x, c = N.rows(D, d, j), N.close_before(D, d, j)
    eve, _ = N.last(x, 0, N.NEVE)
    old, _ = N.last(x, 0, N.NEVE + 36, c)  # the last price before 07:00
    now, n = N.last(x, N.NEVE + 36, N.NALL)
    with np.errstate(invalid="ignore", divide="ignore"):
        r = eve / c - 1
        back = -(now / old - 1) / r
        a, b = dollars(D, d, j, 0, N.NEVE), dollars(D, d, j, N.NEVE + 36, N.NALL)
        k = E.member(D, d, j) & (np.abs(r) >= z * D.pre["sig_on"][d, j]) & (n > 0)
        k &= (back >= 0.25) & (back <= 0.75) & ((b < a / 2) if thin else (b > a))
        if only:
            k &= np.sign(r) == only
    return D.frame(d[k], j[k], -5, np.sign(r[k]) * (1 if thin else -1))


def window(D, a, z):
    """(D, N) average price and dollars of the pre-market buckets [a, z), volume weighted."""
    p, v = (np.asarray(D.m.data[f][:, :, a:z], np.float64) for f in ("ext_px", "ext_volume"))
    usd, sh = np.nansum(p * v, axis=2), np.nansum(np.where(np.isfinite(p), v, 0), axis=2)
    with np.errstate(invalid="ignore", divide="ignore"):
        return usd / sh, usd / D.pre["adv"]


def away(D, busy=(0.005, np.inf), far=0.5, top=2000, rest=False):
    """Names with news since the close, whose auction prints over ``far`` normal half hours after the open away
    from the average price of 09:10-09:29, traded on ``busy`` of a normal day's dollars then: back towards it.
    ``rest``: limit-on-open orders that far from the average of 09:10-09:25 instead."""
    avg, usd = window(D, 62, 65 if rest else 66)
    w = far * D.vol(0, 30)
    with np.errstate(invalid="ignore", divide="ignore"):
        ok = D.top(top) & (usd >= busy[0]) & (usd < busy[1]) & np.isfinite(avg) & (w > 0)
        if not rest:
            g = D.opening("open", 5) / avg - 1
            ok &= np.abs(g) > w
    d, j = np.nonzero(ok)
    k = E.own_news(D, d, j, -5)
    d, j = d[k], j[k]
    if rest:
        dd, jj, s = np.tile(d, 2), np.tile(j, 2), np.repeat([1, -1], d.size)
        return D.frame(dd, jj, -5, s, limit=avg[dd, jj] * (1 - s * w[dd, jj]))
    t = np.maximum(D.at_open["open_t"][d, j], 1)
    return D.frame(d, j, t, -np.sign(g[d, j]))


def bell(D, lo=370, hi=388, by="price", calm=0.5, busy=1.5):
    """First stories and filings at 15:40-15:58 with heavy last quarter hours; the price at 09:25 is within
    ``calm`` normal nights of the close: in the next auction, on the side of the event (``by`` ``kind``:
    ratings, drug news, contracts, buybacks and the like) or of the move from before it to the close."""
    e = M.ev(D, "story", *EVENTS).filter(pl.col("t").is_between(lo, hi))
    e = e.filter((pl.col("kind") != "story") | pl.col("flag"))
    if by == "kind":
        e = e.filter(pl.col("side") != 0)
    d, j, t, s = E.cols(E.once(e).filter(pl.col("d") < D.D - 1), "d", "j", "t", "side")
    k = ~D.early[d]
    d, j, t, s = d[k], j[k], t[k], s[k]
    if by != "kind":
        r, u, _ = E.move(D, d, j, (t - 1) // 5 * 5, np.full(d.size, 390) if lo >= 370 else -(-(t + 5) // 5) * 5)
        s = np.where(np.abs(np.nan_to_num(u)) >= 1, np.sign(np.nan_to_num(r)), 0)
    v = D.rvol(375, 390)[d, j]
    d1 = d + 1
    z = E.gap_seen(D)[1][d1, j]
    with np.errstate(invalid="ignore"):
        k = (s != 0) & (v >= busy) & ~(np.abs(z) >= calm) & E.member(D, d1, j)
    return D.frame(d1[k], j[k], -5, s[k])


F, FT, DAY = Spec(entry="moo", exit="minute", at=30), Spec(entry="moo", exit="minute", at=60), Spec(entry="moo")
VARIANTS = [
    Variant("NE42", "main: other evening news, half the move held at 09:25, to 10:00", sector(held), F),
    Variant("NE42", "to the close", sector(held), DAY),
    Variant("NE42", "nine tenths held", sector(partial(held, least=0.9)), F),
    Variant("NE42", "half held and over 1% of a day traded", sector(partial(held, busy=0.01)), F),
    Variant("NE42", "shrunk below half, same side (control)", sector(partial(held, least=-np.inf, most=0.5)), F),
    Variant("NE42", "shrunk below half, same side, to the close (control)", sector(partial(held, least=-np.inf, most=0.5)), DAY,
            "added after the first run: the control of the result to the close"),
    Variant("NE43", "main: morning undoes part of the evening on few dollars, open to close", sector(undone), DAY),
    Variant("NE43", "to 10:30", sector(undone), FT),
    Variant("NE43", "on more dollars than the evening, with the morning", sector(partial(undone, thin=False)), DAY),
    Variant("NE43", "same without news (control)", sector(partial(undone, event=False)), DAY),
    Variant("NE44", "main: auction away from a busy last quarter hour, back by 09:50", sector(away), Spec(exit="minute", at=20)),
    Variant("NE44", "to 10:15", sector(away), Spec(exit="minute", at=45)),
    Variant("NE44", "limit-on-open that far away, to 09:50", sector(partial(away, rest=True)), Spec(entry="loo", exit="minute", at=20)),
    Variant("NE44", "ranks 1-500", sector(partial(away, top=500)), Spec(exit="minute", at=20)),
    Variant("NE44", "under 0.05% traded (control)", sector(partial(away, busy=(1e-9, 0.0005))), Spec(exit="minute", at=20)),
    Variant("NE45", "main: news under the closing bell, side of the kind, next open to close", sector(partial(bell, by="kind")), DAY),
    Variant("NE45", "side of the move to the close", sector(bell), DAY),
    Variant("NE45", "news at 14:00-14:15, side of its first move (control)", sector(partial(bell, lo=270, hi=285)), DAY),
]  # fmt: skip
