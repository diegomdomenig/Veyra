"""F118: in the first minutes after an event books are thin and orders sweep past where the price
settles: limits away from it are filled there and earn the way back (EV160). After hours the same
cannot be tested (no after-hours fills), so EV60 trades what is left of it at the next open."""

import numpy as np
import polars as pl

from . import Spec, Variant, hold, partial
from . import _events as E
from ._macro import last_ext


def rest(D, k=2.0, still=False, small=False, top=1000):
    """First stories and 8-Ks between 09:40 and 15:30: a minute after, a buy ``k`` normal 20-minute
    moves under the last price and a sell as far above, for 10 minutes; the other limit is the target.
    ``still``: the price had moved under one normal size in the 30 minutes before; ``small``: the
    minute's dollar volume is under 0.5% of a normal day's."""
    e = D.events("story", "8-K").filter(pl.col("flag") | (pl.col("kind") == "8-K"))
    e = E.once(e.filter(pl.col("t").is_between(10, 360)))
    d, j, t = E.cols(e, "d", "j", "t")
    n = E.member(D, d, j, top)
    d, j, t = d[n], j[n], t[n].astype(np.int64)
    px, vol = np.asarray(D.m.px[d, j], np.float64), np.asarray(D.m.volume[d, j], np.float64)
    i = np.arange(390)
    seen = np.isfinite(px) & (i < t[:, None])
    last = np.where(
        seen.any(axis=1), px[np.arange(d.size), 389 - np.argmax(seen[:, ::-1], axis=1)], np.nan
    )
    v = np.asarray(D.rv, np.float64)[d, np.minimum(t // 30, 12), j]
    w = k * np.sqrt(4 * v)
    ok = np.isfinite(last) & (w > 0) & (w < 0.5)
    if still:
        z = E.move(
            D, d, j, np.maximum((t - 1) // 5 * 5 - 30, 0), np.maximum((t - 1) // 5 * 5, 5), "SPY"
        )[1]
        with np.errstate(invalid="ignore"):
            ok &= np.abs(z) < 1
    if small:
        r = np.arange(d.size)
        ok &= np.nan_to_num(px[r, t - 1] * vol[r, t - 1]) < 0.005 * D.pre["adv"][d, j]
    d, j, t, last, w = (x[ok] for x in (d, j, t, last, w))
    lo, hi = last * (1 - w), last * (1 + w)
    o = np.ones(d.size)
    return pl.concat([
        D.frame(d, j, t, o, limit=lo, target=hi, expire=t + 10),
        D.frame(d, j, t, -o, limit=hi, target=lo, expire=t + 10),
    ])  # fmt: skip


def evening(D, k=2.0, share=0.002, top=2000, side=-1):
    """At 09:25: companies with results since the last close whose price moved over ``k`` daily volatilities
    in the 10 minutes after them on little volume (under ``share`` of a normal day's), and still show
    half of it: against it (``side`` 1: with it)."""
    e = E.once(D.events("release")).filter(pl.col("t").is_between(-1050, -811))
    d, j, t = E.cols(e, "d", "j", "t")
    n = (d > 0) & E.member(D, d, j, top)
    d, j, t = d[n], j[n], t[n].astype(np.int64)
    b = 66 + (t + 1050) // 5  # the after-hours bucket of the release, the evening before
    c, px, vol = (
        np.asarray(D.m.data[f][d - 1, j], np.float64) for f in ("ext_close", "ext_px", "ext_volume")
    )
    r = np.arange(d.size)
    x, usd = np.full(d.size, np.nan), np.zeros(d.size)
    for q in range(3):
        g = np.minimum(b + q, 113)
        x = np.where(np.isfinite(c[r, g]), c[r, g], x)
        usd += np.nan_to_num(px[r, g] * vol[r, g])
    with np.errstate(invalid="ignore", divide="ignore"):
        m = x / D.after["close"][d - 1, j] - 1
        gap = last_ext(D, 0, 65)[d, j] / D.pre["pc"][d, j] - 1
        ok = (
            (np.abs(m) >= k * D.pre["sigma"][d, j])
            & (usd < share * D.pre["adv"][d, j])
            & (gap * np.sign(m) > np.abs(m) / 2)
        )
    return D.frame(d[ok], j[ok], -5, side * np.sign(m[ok]), move=m[ok])


def L(m):
    return hold(m, entry="limit", hedge=None)


N = "after-hours limits cannot be filled in our data: entry in the next opening auction"
VARIANTS = [
    Variant("EV160", "main: 2 sigma, out 5 minutes after the fill", rest, L(5), minutes=True),
    Variant("EV160", "out after 15 minutes", rest, L(15), minutes=True),
    Variant("EV160", "out after 30 minutes", rest, L(30), minutes=True),
    Variant("EV160", "1.5 sigma", partial(rest, k=1.5), L(5), minutes=True),
    Variant("EV160", "3 sigma", partial(rest, k=3.0), L(5), minutes=True),
    Variant("EV160", "no move before", partial(rest, still=True), L(5), minutes=True),
    Variant("EV160", "little volume in the first minute", partial(rest, small=True), L(5), minutes=True),
    Variant("EV60", "main: thin first 10 minutes, faded from the open to 10:00", evening, Spec(entry="moo", exit="minute", at=30), N),
    Variant("EV60", "to the close", evening, Spec(entry="moo"), N),
    Variant("EV60", "any volume", partial(evening, share=9.0), Spec(entry="moo", exit="minute", at=30), N),
    Variant("EV60", "any volume, followed to 10:00", partial(evening, share=9.0, side=1), Spec(entry="moo", exit="minute", at=30),
            "the reverse of the thesis, added after its result on 2012-2021"),
]  # fmt: skip
