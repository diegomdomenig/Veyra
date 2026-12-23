"""Round 6, F405-F408: what a stock's stop, its lock under Rule 201 and its jump look like on the minute tape.

Everything is read from ``Data`` as of the decision: minute i is known at t = i + 1, bucket k at 5(k + 1).
``reopenings`` is the one table of its own; each row's ``i1`` (first minute after the stop) is known at i1 + 1."""

import numpy as np

from . import _events as E
from . import (
    _flow_more,  # noqa: F401 - puts the reopening prints into ``D.flow``
    ratio,
)
from . import _levels as L
from . import _moves5 as W
from .f45_pauses import pauses
from .f183_threshold_list import days_on

FAULT = np.datetime64("2013-08-22")  # all of Nasdaq stood still for a fault of its own


def rows(D, name, d, j):
    """(n, 390) the minute field ``name`` of name-days."""
    return np.asarray(getattr(D.m, name)[d, j], np.float64)


def carried(x):
    """``x`` (n, 390) with gaps filled by the last value before them."""
    i = np.where(np.isfinite(x), np.arange(x.shape[1]), -1)
    i = np.maximum.accumulate(i, axis=1)
    return np.where(i >= 0, np.take_along_axis(x, np.maximum(i, 0), axis=1), np.nan)


def cents(p, up):
    """Whole cents, away from the market: up for an offer, down for a bid."""
    return np.where(up, np.ceil(np.round(p * 100, 4)), np.floor(np.round(p * 100, 4))) / 100


# --------------------------------------------------------------------------- reopenings


def printed(D):
    """Name-days with a reopening print between 09:35 and 15:20: d, j, i0 (last minute before the stop), i1
    (first minute that trades after it). The bucket says that trading resumed; the longest run of empty
    minutes that ends in it says when. Without an empty minute the time isn't known: left out."""
    x = np.nan_to_num(np.asarray(D.flow["reopen"][:, 1:70])) > 0
    d, k, j = np.nonzero(x & D.top(2000)[:, None])
    v = rows(D, "volume", d, j) > 0
    i = np.arange(390)
    last = np.maximum.accumulate(np.where(v, i, -1), axis=1)
    hole = np.zeros(v.shape, np.int64)
    hole[:, 1:] = np.where(v[:, 1:], i[1:] - last[:, :-1] - 1, 0)
    a = 5 * (k + 1)[:, None]
    hole = np.where((i >= a) & (i < a + 5) & (np.maximum.accumulate(v, axis=1)), hole, 0)
    i1 = hole.argmax(axis=1)
    q = hole.max(axis=1, initial=0) >= 1
    d, j, i1, last = d[q], j[q], i1[q], last[q]
    i0 = last[np.arange(d.size), np.maximum(i1 - 1, 0)]
    q = i0 >= 0
    return d[q], j[q], i0[q], i1[q]


def reopenings(D):
    """Stops that ended, by their print or by four or more empty minutes in a name that trades all the
    time (``f45_pauses``), in order of name-day and time: d, j, i0, i1, ``seen`` (1: with a print)."""
    if "_reopenings" not in D.__dict__:
        a = printed(D)
        b = pauses(D, 0.0, 4)[:4]
        x = np.concatenate([np.stack([*a, np.ones(a[0].size, int)]),
                            np.stack([*b, np.zeros(b[0].size, int)])], axis=1)  # fmt: skip
        x = x[:, np.lexsort((-x[4], x[3], x[1], x[0]))]
        cell = x[0] * D.N + x[1]
        near = np.zeros(cell.size, bool)  # the same stop by both ways: the print is kept
        near[1:] = (cell[1:] == cell[:-1]) & (x[3, 1:] - x[3, :-1] <= 5)
        D.__dict__["_reopenings"] = x[:, ~near].astype(np.int64)
    return D.__dict__["_reopenings"]


# --------------------------------------------------------------------------- locks


def opened(D, t):
    """(D, N) the opening print over the close that Rule 201 counts from, less 1 (NaN until it has printed)."""
    return ratio(D.opening("open", t), D.pre["ref"]) - 1


def locked_by(low, ref, before):
    """(n, 390) row i: the name has traded at 90% of ``ref`` or lower in minutes 0..i-1, or was ``before``."""
    with np.errstate(invalid="ignore"):
        hit = np.logical_or.accumulate(low <= 0.90 * ref[:, None] * (1 + 1e-6), axis=1)
    out = np.zeros(low.shape, bool)
    out[:, 1:] = hit[:, :-1]
    return out | before[:, None]


def lendable(D):
    """(D, N) not on the threshold list and not at the high borrow rate (before 2018 the rate is flat)."""
    with np.errstate(invalid="ignore"):
        return (days_on(D) == 0) & ~(D.pre["borrow"] > 0.05)


def offers(D, d, j, slots, limit_at, ok_at, side=-1, every=5):
    """Resting orders, renewed at each decision minute of ``slots``, live in the ``every`` - 1 minutes after
    the next full one, until the first is filled: one frame row per order.

    ``limit_at(t)`` gives the (n,) limits from what is known at t, ``ok_at(t)`` where one may be placed. An
    offer must lie above the last price and above the last minute's high (a bid below them), or none is
    placed: under Rule 201 a short may never take the bid. Orders that can't fill are left out to save memory,
    except in the look-ahead test."""
    hi, lo, v = rows(D, "high", d, j), rows(D, "low", d, j), rows(D, "volume", d, j) > 0
    px = carried(rows(D, "px", d, j))
    chi, clo = carried(hi), carried(lo)
    r = np.arange(d.size)
    open_, keep = np.ones(d.size, bool), []
    for n, t in enumerate(slots):
        with np.errstate(invalid="ignore"):
            lim = cents(limit_at(t), side < 0)
            edge = (np.maximum if side < 0 else np.minimum)(
                px[:, t - 1], (chi if side < 0 else clo)[:, t - 1]
            )
            q = open_ & ok_at(t) & np.isfinite(lim) & (side * (edge - lim) > 0)
            z = min(t + every, 390)  # live in t + 1 .. z - 1
            x = hi[:, t + 1 : z] > lim[:, None] * (1 + 1e-6) if side < 0 else (
                lo[:, t + 1 : z] < lim[:, None] * (1 - 1e-6))  # fmt: skip
        hit = q & (x & v[:, t + 1 : z]).any(axis=1)
        keep.append((r[q if D.testing else hit], t, z - 1, lim[q if D.testing else hit], n))
        open_ &= ~hit
    i = np.concatenate([k[0] for k in keep])
    t, exp, slot = (np.concatenate([np.full(k[0].size, k[c]) for k in keep]) for c in (1, 2, 4))
    return i, t, exp, np.concatenate([k[3] for k in keep]), slot


# --------------------------------------------------------------------------- small readings


def results_or_offering(D, d, j, t):
    """1: results since the last close, 2: an offering, 0: neither (known by minute ``t``)."""
    e = D.events("release", "8-K", "offering", "story").filter(E.pl.col("t") <= t)
    k, tag = E.pl.col("kind"), E.pl.col("tag")
    a = E.mask(D, e.filter((k == "release") | ((k == "8-K") & E.pl.col("flag"))))
    b = E.mask(D, e.filter((k == "offering") | ((k == "story") & (tag == "offerings"))))
    return np.where(b[d, j], 2, np.where(a[d, j], 1, 0))


def deal(D, d, j, t):
    """Rows whose name has a takeover story since the last close, known by ``t`` (rows)."""
    e = D.events("story").filter(E.pl.col("tag") == "m&a")
    if not e.height:
        return np.zeros(np.size(d), bool)
    dd, jj, tt = E.cols(e, "d", "j", "t")
    first = np.full((D.D, D.N), 10_000)
    np.minimum.at(first, (dd, jj), tt)
    return first[d, j] <= t


def yesterday(x):
    return np.concatenate([np.full((1, x.shape[1]), np.nan), x[:-1]]).astype(np.float64)


__all__ = ["E", "L", "W", "cents", "carried", "deal", "days_on", "lendable", "locked_by", "offers", "opened",
           "printed", "reopenings", "results_or_offering", "rows", "yesterday"]  # fmt: skip
