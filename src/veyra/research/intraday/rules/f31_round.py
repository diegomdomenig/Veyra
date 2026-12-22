"""F31: a round price stalls the first approach; broken on volume, it is left behind.

Levels are multiples of $5 under $50, $10 to $200 and $50 above (TS52: $10, $5 under $50), judged on the
previous close. Minutes have no open or close: TS52 reads a cross from their average prices."""

import numpy as np

from veyra.research.intraday.calendar import third_friday

from . import Variant, hold, partial, ratio
from . import _levels as L


def level(D, side, fresh=10, away=0.01, step="wide", only=None, off=0.0):
    """(D, N) the first round level at least ``away`` above the previous close (``side`` 1; below: -1)
    that the last ``fresh`` sessions did not reach. ``off``: moved by so many dollars (placebo)."""
    p = D.pre["ref"]
    if only:
        st = np.full(p.shape, float(only))
    elif step == "wide":
        st = np.where(p < 50, 5.0, np.where(p <= 200, 10.0, 50.0))
    else:
        st = np.where(p < 50, 5.0, 10.0)
    with np.errstate(invalid="ignore"):
        q = (p * (1 + side * away) - off) / st
        x = (np.ceil(q) if side > 0 else np.floor(q)) * st + off
        far = (
            L.past(D, "high", fresh, "max") < x if side > 0 else L.past(D, "low", fresh, "min") > x
        )
        return np.where(far & (x > 0), x, np.nan)


def reach(D, x, side, ok, near=0.0):
    """Names (d, j) whose session comes within ``near`` of ``x`` from the other side, having opened there,
    with their levels. (Only to know which minutes to read.)"""
    m = np.fmax.reduce(D.b.high, axis=1) if side > 0 else np.fmin.reduce(D.b.low, axis=1)
    with np.errstate(invalid="ignore"):
        o = side * (x - D.at_open["open"]) > 0
        d, j = np.nonzero(ok & o & (side * (m - x * (1 - side * near)) >= -1e-4 * x))
    return d, j, x[d, j]


def stall(D, near=0.0005, wait=30, limit=True, expiry=False, stop=0.005, **kw):
    """The first minute that comes within 0.05% of the level without news, on under twice the normal
    volume: against it with a limit at the level, or at that minute's extreme when it went through (so
    that the order rests)."""
    ok = D.top(1000) & ~D.early[:, None]
    if expiry:
        day = [d.astype(object) for d in D.dates]  # the week of the third Friday
        ok = (
            ok
            & np.array([0 <= (third_friday(d.year, d.month) - d).days <= 4 for d in day])[:, None]
        )
    out = []
    for s in (1, -1):
        d, j, x = reach(D, level(D, s, **kw), s, ok, near)
        m = np.asarray((D.m.high if s > 0 else D.m.low)[d, j], np.float64)
        with np.errstate(invalid="ignore"):
            hit = s * (m - x[:, None] * (1 - s * near)) >= -1e-6 * x[:, None]
        k = hit.argmax(axis=1)
        t = k + 1
        q = hit.any(axis=1) & (t >= 5) & (t <= 330) & (D.at_open["open_t"][d, j] <= t)
        d, j, x, t = d[q], j[q], x[q], t[q]
        far = m[q][np.arange(d.size), t - 1]
        with np.errstate(invalid="ignore"):
            q = L.quiet(D, d, j, t) & (L.rvol_at(D, d, j, t, 15) < 2)
        d, j, x, t = d[q], j[q], x[q], t[q]
        if limit:
            x = s * np.maximum(s * x, s * far[q])
        c = {"stop": x * (1 + s * stop)}
        if limit:
            c |= {"limit": x, "expire": t + wait}
        out.append(D.frame(d, j, t, np.full(d.size, -s), **c))
    return L.concat(D, out)


def broken(D, by=0.002, vol=3.0, **kw):
    """The first 5-minute close 0.2% beyond the level, on over three times the volume: with it."""
    out = []
    lv = {s: level(D, s, **kw) for s in (1, -1)}
    seen = {s: np.zeros((D.D, D.N), bool) for s in (1, -1)}
    for b in L.walk(D, 0, 65):
        for s, x in lv.items():
            with np.errstate(invalid="ignore"):
                hit = D.top(1000) & ~seen[s] & (s * (b.c - x * (1 + s * by)) > 0)
                go = hit & (b.rv > vol) & (s * (x - D.opening("open", b.t)) > 0)
            seen[s] |= hit
            d, j = np.nonzero(go)
            out.append(D.frame(d, j, b.t, np.full(d.size, s)))
    return L.concat(D, out)


def crossed(D, vol=2.0, reject=False, **kw):
    """The first minute whose average price is beyond the level after one before it, on twice the
    bucket's normal volume a minute: with it. ``reject``: the price came within 3 cents and the next
    two minutes are lower: against it."""
    ok = D.top(300) & (D.pre["ref"] > 20)
    out = []
    for s in (1, -1):
        kw0 = {"fresh": 5, "away": 0.0005, "step": "ten"} | kw
        d, j, x = reach(D, level(D, s, **kw0), s, ok, 0.0 if not reject else 0.0015)
        p = np.asarray(D.m.px[d, j], np.float64)
        v = np.asarray(D.m.volume[d, j], np.float64)
        n = np.repeat(np.asarray(D.dv20[d, :, j], np.float64), 5, axis=1) / 5
        with np.errstate(invalid="ignore"):
            if reject:
                h = np.asarray((D.m.high if s > 0 else D.m.low)[d, j], np.float64)
                gone = np.maximum.accumulate(s * (h - x[:, None]) >= 0, axis=1)
                near = (s * (x[:, None] - h) <= 0.03) & ~gone
                hit = np.zeros(p.shape, bool)
                a, b, c = p[:, :-2], p[:, 1:-1], p[:, 2:]
                hit[:, 2:] = near[:, :-2] & ~gone[:, 2:] & (s * (b - a) < 0) & (s * (c - b) < 0)
                first = hit
            else:
                above = s * (p - x[:, None]) > 0
                hit = np.zeros(p.shape, bool)
                hit[:, 1:] = above[:, 1:] & (s * (x[:, None] - p[:, :-1]) > 0)
                first = above  # the first minute beyond, crossed or not
        k = first.argmax(axis=1)
        r = np.arange(d.size)
        q = first.any(axis=1) & hit[r, k] & (k >= 5) & (k < 370)
        if not reject:
            q &= ratio(v * p, n)[r, k] > vol
        d, j, k = d[q], j[q], k[q]
        out.append(D.frame(d, j, k + 1, np.full(d.size, -s if reject else s)))
    return L.concat(D, out)


def W1(m):
    return hold(m, width=1)


LIM = hold(30, entry="limit")


def V(thesis, name, fn, spec, minutes=True, note=""):
    return Variant(thesis, name, fn, spec, note, minutes=minutes)


VARIANTS = [
    V("FL80", "main: first touch, limit at the level, 30 minutes", stall, LIM),
    V("FL80", "first touch, 60 minutes", stall, hold(60, entry="limit")),
    V("FL80", "first touch, 15 minutes", stall, hold(15, entry="limit")),
    V("FL80", "first touch, at the market", partial(stall, limit=False), hold(30)),
    V("FL80", "first touch, expiry weeks", partial(stall, expiry=True), LIM),
    V("FL80", "placebo: levels moved by $2", partial(stall, off=2.0), LIM),
    V("FL80", "break on volume, 60 minutes", broken, hold(60), False),
    V("FL80", "break on volume, placebo levels", partial(broken, off=2.0), hold(60), False),
    V("TS52", "main: cross on volume, 15 minutes", crossed, W1(15)),
    V("TS52", "5 minutes", crossed, W1(5)),
    V("TS52", "30 minutes", crossed, W1(30)),
    V("TS52", "$100 levels", partial(crossed, only=100), W1(15)),
    V("TS52", "not reached for 20 sessions", partial(crossed, fresh=20), W1(15)),
    V("TS52", "placebo: levels ending in $3", partial(crossed, off=3.0), W1(15)),
    V("TS52", "within 3 cents and turned, against it", partial(crossed, reject=True), W1(15)),
]  # fmt: skip
