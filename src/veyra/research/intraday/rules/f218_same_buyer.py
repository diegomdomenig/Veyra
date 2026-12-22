"""F218c (round 4, PF13): a buyer who comes to every closing auction would make last half hours repeat
themselves (FL7, t 22). If so, the past auctions' side and size should find the names better than the past
half hours do, and FL7 should be strongest where the auction is large."""

import numpy as np

from veyra.research.intraday.r3_data import _roll

from . import Spec, Variant, extremes, partial, ratio, sector_rel, sides
from .f157_same_half_hour import K


def _event_near(D, w=10):
    """(D,) a quarterly expiry or Russell day among the previous ``w`` sessions or this one."""
    x = (D.cal["quad"] | D.cal["russell"]).to_numpy().astype(float)
    c = np.concatenate([[0.0], np.cumsum(x)])
    i = np.arange(D.D)
    return c[i + 1] - c[np.maximum(i - w, 0)] > 0


def _daily(D, col, w):
    """(D, N) mean of the previous ``w`` sessions' values, at least half of them."""
    return _roll(col, w, max(w // 2, 1))


def auctions(D, w=10):
    """Mean of sign(auction over the 15:50 price) x relative auction size (cut at 5)."""
    e = ratio(D.after["close"], D.price(380)) - 1
    m = np.clip(ratio(D.after["close_vol"], D.pre["close_vol20"]), 0, 5)
    return _daily(D, np.where(np.isfinite(e), np.sign(e) * m, np.nan), w)


def noon(D, w=10):
    """The same for 12:00-12:30: sign of its return x its relative volume."""
    e = D.price(180) / D.price(150) - 1
    return _daily(D, np.where(np.isfinite(e), np.sign(e) * np.clip(D.rvol(150, 180), 0, 5), np.nan), w)


def half_hour(D, w=20):
    """FL7's signal: mean return of the last half hour (15:30 to 16:00) over ``w`` sessions."""
    c = D.back("close", K)
    r = np.clip(ratio(c[:, 77], c[:, 71]).astype(np.float64) - 1, -0.1, 0.1)
    return _roll(r, w, w // 2)[K:]


def big_share(D, big=True):
    s = ratio(D.pre["close_vol20"] * D.pre["pc"], D.pre["adv"])
    m = np.nanmedian(np.where(D.top(1000), s, np.nan), axis=1, keepdims=True)
    with np.errstate(invalid="ignore"):
        return s > m if big else s <= m


def book(D, sig=auctions, q=0.05, t=360, top=1000, calm=True, share=None, both=False):
    """At ``t``: the ``q`` of ranks 1-``top`` with the highest signal (relative to the sector) long, the
    lowest short. ``both``: also in the outer fifth of FL7's own signal, same side."""
    ok = D.top(top) & ~D.early[:, None]
    if share is not None:
        ok &= big_share(D, share)
    x = extremes(sector_rel(D, sig(D), ok), q)
    if both:
        y = extremes(sector_rel(D, half_hour(D), ok), 0.2)
        x = np.where(x == y, x, 0)
    if calm:
        x = np.where(_event_near(D)[:, None], 0, x)
    return sides(D, x, t)


S = Spec(hedge=None)
VARIANTS = [
    Variant("PF13", "main: past auctions' side and size, 15:30 to close", book, S),
    Variant("PF13", "FL7's own signal, same names and days", partial(book, sig=half_hour), S),
    Variant("PF13", "both agree", partial(book, both=True), S),
    Variant("PF13", "from 15:00", partial(book, t=330), S),
    Variant("PF13", "ranks 1-500", partial(book, top=500), S),
    Variant("PF13", "FL7's signal, large usual auctions", partial(book, sig=half_hour, share=True), S),
    Variant("PF13", "FL7's signal, small usual auctions", partial(book, sig=half_hour, share=False), S),
    Variant("PF13", "every day, no index filter", partial(book, calm=False), S),
    Variant("PF13", "the same average for 12:00-12:30 (control)", partial(book, sig=noon), S),
]  # fmt: skip
