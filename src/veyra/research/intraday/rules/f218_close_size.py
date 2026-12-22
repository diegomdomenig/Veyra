"""F218a (round 4: CF23, PF3): what the size of the closing auction, and the prints at its price after it,
say about the next morning.

CF23: late weakness goes on until 10:30 in round 3 (FL63, TS90), yet a giant auction is faded (FL95): the
auction's volume should decide the sign. That idea was taken from the 2012-2021 table. PF3: closing prices
that brokers had guaranteed print after 16:00 at exactly the close; their hedge moved the price before."""

import numpy as np

from veyra.research.intraday.r3_data import _roll

from . import Spec, Variant, at, partial, ratio, sector
from . import _events as E


def _size(D, opening=False):
    """(D, N) the auction's shares over their median of 60 sessions (``opening``: that session's opening)."""
    if opening:
        return ratio(D.at_open["open_vol"], D.trailing("open_vol", 60, "median", 30))
    return ratio(D.after["close_vol"], D.trailing("close_vol", 60, "median", 30))


def _late(D, t0=330):
    """(D, N) residual return from ``t0`` to the closing auction over its normal size."""
    r = ratio(D.after["close"], D.price(t0)) - 1
    return D.resid(r) / D.vol(t0, 390, resid=True)


def _next(D, x, by=None):
    """Signed (D, N) of a session's evening traded the next morning, without results on either day."""
    r = E.mask(D, D.events("release"))
    x = np.where(r | D.early[:, None], 0, np.nan_to_num(x))
    y = np.zeros_like(x)
    y[1:] = x[:-1]
    y = np.where(E.mask(D, E.releases(D)) | ~D.top(2000), 0, y)
    d, j = np.nonzero(y)
    return D.frame(d, j, -5, np.sign(y[d, j]), **({} if by is None else {"weight": by[d - 1, j]}))


def late(D, lo=0.0, hi=np.inf, side=1, z=1.0, by="close", top=2000):
    """After a late move over ``z`` normal sizes with the auction (``by``: ``open`` that morning's, ``share``: the
    share of the day's volume after 15:30 over its norm) between ``lo`` and ``hi`` times normal: with
    it (1) or against it (-1)."""
    s = _late(D)
    if by == "share":
        k = slice(72, 78)
        v, p, n = (np.asarray(a) for a in (D.b.volume, D.b.vwap, D.dv20))
        a = ratio(np.nansum(v[:, k] * p[:, k], axis=1), np.nansum(v * p, axis=1))
        m = ratio(a, ratio(np.nansum(n[:, k], axis=1), np.nansum(n, axis=1)))
    else:
        m = _size(D, by == "open")
    with np.errstate(invalid="ignore"):
        x = np.where((np.abs(s) > z) & (m >= lo) & (m < hi) & D.top(top), side * np.sign(s), 0)
    return _next(D, x)


def score(D, z=0.5):
    """One score: late move x (auction size - 1), size cut to 0..4: against the move after a big auction, with it
    after a small one."""
    s, m = np.clip(_late(D), -4, 4), np.clip(_size(D), 0, 4)
    with np.errstate(invalid="ignore"):
        x = np.where((np.abs(s) > z) & D.top(2000), -s * (m - 1), 0)
    return _next(D, x, np.minimum(np.abs(np.nan_to_num(x)), 8.0))


def after_prints(D, k=5.0, share=0.03, z=1.0, agree=False, side=-1, plain=False, quarter=None, top=1000):
    """Volume between 16:05 and 16:30 in 5-minute buckets whose average price is within 1 bp of the
    close: over ``k`` times its 60-session mean and ``share`` of the day's. Against the residual move
    from 14:00 to 15:55 when over ``z`` sizes. (16:00-16:05 holds Nasdaq's own auction: left out.)
    ``plain``: 0.5 to 1.5 times normal (control)."""
    c = D.after["close"]
    p = np.asarray(D.m.ext_px[:, :, 67:72], np.float64)
    v = np.nan_to_num(np.asarray(D.m.ext_volume[:, :, 67:72], np.float64))
    with np.errstate(invalid="ignore", divide="ignore"):
        g = np.where(np.abs(p / c[:, :, None] - 1) < 1e-4, v, 0).sum(axis=2)
        day = np.nansum(np.asarray(D.b.volume), axis=1)
        m = g / _roll(g, 60, 20)
        r = D.resid(D.price(385) / D.price(270) - 1) / D.vol(270, 385, resid=True)
        x = (m > 0.5) & (m < 1.5) if plain else (m > k) & (g > share * day)
        x &= (np.abs(r) > z) & D.top(top)
        if agree:
            x &= np.sign(ratio(c, D.price(385)) - 1) == np.sign(r)
    if quarter is not None:
        x &= (D.cal["quarter_end"].to_numpy() == quarter)[:, None]
    return _next(D, np.where(x, side * np.sign(r), 0))


P = sector
M = {"entry": "moo"}
T30 = at(60, **M)
VARIANTS = [
    Variant("CF23", "main: late move, auction under 0.7 of normal, followed to 10:30", P(partial(late, hi=0.7)), T30),
    Variant("CF23", "auction over 4 times normal, faded to 10:30", P(partial(late, lo=4.0, side=-1)), T30, "overlaps FL95"),
    Variant("CF23", "auction 0.7 to 1.5 of normal, followed", P(partial(late, lo=0.7, hi=1.5)), T30),
    Variant("CF23", "auction 1.5 to 4 times normal, followed", P(partial(late, lo=1.5, hi=4.0)), T30),
    Variant("CF23", "under 0.7, ranks 1-500", P(partial(late, hi=0.7, top=500)), T30),
    Variant("CF23", "under 0.7, to the close", P(partial(late, hi=0.7)), Spec(**M)),
    Variant("CF23", "late share of volume under 0.7 of normal, followed", P(partial(late, hi=0.7, by="share")), T30),
    Variant("CF23", "one score, open to close", P(score), Spec(**M)),
    Variant("CF23", "one score, open to 10:30", P(score), T30),
    Variant("CF23", "that day's opening auction under 0.7, followed (control)", P(partial(late, hi=0.7, by="open")), T30),
    Variant("CF23", "that day's opening auction over 4, faded (control)", P(partial(late, lo=4.0, by="open", side=-1)), T30),
    Variant("PF3", "main: prints at the close after hours, afternoon move faded, open to close", P(after_prints), Spec(**M)),
    Variant("PF3", "to 10:30", P(after_prints), T30),
    Variant("PF3", "auction moved the same way", P(partial(after_prints, agree=True)), Spec(**M)),
    Variant("PF3", "all 2000", P(partial(after_prints, top=2000)), Spec(**M)),
    Variant("PF3", "normal prints after the close (control)", P(partial(after_prints, plain=True)), Spec(**M)),
]  # fmt: skip
