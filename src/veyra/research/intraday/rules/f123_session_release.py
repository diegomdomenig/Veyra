"""F123: results that come out during the session meet no extended hours to absorb them: the first reaction
goes on to the close. The tape times the event: the first minute of heavy volume and a big move from
half an hour before the filing or story to half an hour after it."""

import numpy as np
import polars as pl

from . import Spec, Variant, hold, partial, sector
from . import _events as E


def wave(D, z=2.0, burst=True, early=None, side=1, top=2000, lo=0):
    """Results known between 09:35 and 15:15. ``burst``: the first minute with 10 times the normal volume and
    a return of 3 normal sizes; five minutes after the later of the two, its direction if it is beyond
    ``z``. Without it: five minutes after the results, the move since then. ``early``: only bursts more
    (True) or less than half an hour before the results, looked for from two hours before."""
    e = D.events("release", "8-K").filter((pl.col("kind") == "release") | pl.col("flag"))
    e = E.once(e.filter(pl.col("t") > -5)).filter(pl.col("t").is_between(5, 345))
    d, j, t = E.cols(e, "d", "j", "t")
    n = E.member(D, d, j, top, lo)
    d, j, t = d[n], j[n], t[n].astype(np.int64)
    if not d.size:
        return D.frame([], [], 0, [], z=[])
    px, vol = np.asarray(D.m.px[d, j], np.float64), np.asarray(D.m.volume[d, j], np.float64)
    spy = np.asarray(D.m.px[d, np.full(d.size, D.etf["SPY"])], np.float64)
    fill = np.maximum.accumulate(np.where(np.isfinite(px), np.arange(390), 0), axis=1)
    r, i = np.arange(d.size), np.arange(390)
    p = px[r[:, None], fill]
    q = spy[r[:, None], np.maximum.accumulate(np.where(np.isfinite(spy), i, 0), axis=1)]
    norm = np.repeat(np.asarray(D.dv20, np.float64)[d, :, j], 5, axis=1) / 5
    var = np.repeat(np.asarray(D.rvr, np.float64)[d, :, j], 30, axis=1) / 5
    b = t - 1
    if burst:
        with np.errstate(invalid="ignore", divide="ignore"):
            m = np.zeros_like(p)
            m[:, 1:] = p[:, 1:] / p[:, :-1] - 1
            hit = (np.nan_to_num(px * vol) >= 10 * norm) & (np.abs(m) >= 3 * np.sqrt(var))
        a = np.maximum(t - (30 if early is None else 120), 1)
        hit &= (i >= a[:, None]) & (i <= np.minimum(t + 30, 379)[:, None])
        b = np.where(hit.any(axis=1), hit.argmax(axis=1), -1)
    at = np.maximum(b + 1, t) + 5
    ok = (b >= 1) & (at <= 380)
    if early is not None:
        ok &= (t - b > 30) == early
    d, j, b, at, r = (x[ok] for x in (d, j, b, at, r))
    with np.errstate(invalid="ignore", divide="ignore"):
        beta = np.nan_to_num(D.pre["beta"][d, j], nan=1.0)
        x = p[r, at - 1] / p[r, b - 1] - 1 - beta * (q[r, at - 1] / q[r, b - 1] - 1)
        s = x / np.sqrt(var[r, b] * (at - b))
        k = np.abs(s) >= z
    return D.frame(d[k], j[k], at[k], side * np.sign(s[k]), z=s[k])


def P(**kw):
    return sector(partial(wave, **kw))


main = P()
VARIANTS = [
    Variant("EV62", "main: burst, 2 sigma, close", main, Spec(), minutes=True),
    Variant("EV62", "30 minutes", main, hold(30), minutes=True),
    Variant("EV62", "60 minutes", main, hold(60), minutes=True),
    Variant("EV62", "next close", main, Spec(exit="close", days=1), minutes=True),
    Variant("EV62", "timed by the filing alone", P(burst=False), Spec(), minutes=True),
    Variant("EV62", "burst over 30 minutes before the filing, faded", P(early=True, side=-1), Spec(), minutes=True),
    Variant("EV62", "ranks 1-1000", P(top=1000), Spec(), minutes=True),
]  # fmt: skip
