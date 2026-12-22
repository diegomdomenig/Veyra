"""F33: levels left by earlier trading: prices run through an unfilled gap, and holders defend their
average price since the last earnings release.

TS105's stop on a daily close below the level is left out: the engine has no multi-day stops."""

import numpy as np
import polars as pl

from veyra.research.intraday import r3_data as RD

from . import Spec, Variant, partial, ratio
from . import _levels as L

W = 20
AGE = 90  # sessions an earnings release anchors the average price


def _releases(D, w):
    """(w + D, N) a quarterly release that the session is the first to trade on."""
    out = np.zeros((w + D.D, D.N), bool)
    e = D.events("release").filter(pl.col("t") < 390)
    out[w + e["d"].to_numpy(), e["j"].to_numpy()] = True
    p = pl.scan_parquet(RD.EVENTS).filter(
        (pl.col("kind") == "release") & (pl.col("session").dt.year() == D.year - 1)
    ).select("security_id", "session").collect()  # fmt: skip
    b = L.B.load_year(D.year - 1, fields=())
    row = np.searchsorted(b.dates, p["session"].to_numpy().astype(b.dates.dtype)) - len(b.dates) + w
    pos = {s: i for i, s in enumerate(D.ids)}
    col = np.array([pos.get(s, -1) for s in p["security_id"].to_list()], np.int64)
    k = (row >= 0) & (row < w) & (col >= 0)
    out[row[k], col[k]] = True
    return out


def zones(D, side, wide=1.0, earnings=None):
    """(D, N) near and far edge, in the session's shares, of the nearest gap of the last 20 sessions that
    no session since traded in: below the last close (``side`` 1, left by a gap up) or above."""
    key = f"_zones_{side}_{wide}_{earnings}"
    if key in D.__dict__:
        return D.__dict__[key]
    n = W + 1
    c = L.shares(D, n)
    hi, lo = L.hist(D, "high", n) * c, L.hist(D, "low", n) * c
    if side < 0:
        hi, lo = -lo, -hi
    s, px = L.hist(D, "sigma", n), np.abs(L.hist(D, "last", n) * c)
    e = _releases(D, n) if earnings is not None else None
    near, far = (np.full((D.D, D.N), np.nan) for _ in "ab")
    for g in range(1, W + 1):
        i = n + np.arange(D.D) - g  # the session that gapped
        with np.errstate(invalid="ignore"):
            top, bottom = lo[i], hi[i - 1]
            ok = top - bottom > wide * s[i] * px[i - 1]
            if e is not None:
                ok &= e[i] == earnings
            for h in range(1, g):
                ok &= ~(lo[i + h] <= top)
            better = ok & ~(near >= top)
        near, far = np.where(better, top, near), np.where(better, bottom, far)
    k = side / c[n:]
    D.__dict__[key] = near * k, far * k
    return D.__dict__[key]


def fill(D, stop=True, **kw):
    """The first 5-minute close inside such a zone in a stock that opened outside: towards its far
    edge (the target), stop at a move back out."""
    out = []
    for s in (1, -1):
        near, far = zones(D, s, **kw)
        seen = np.zeros((D.D, D.N), bool)
        for b in L.walk(D, 0, 71):
            o = D.opening("open", b.t)
            with np.errstate(invalid="ignore"):
                hit = ~seen & (s * (b.c - near) < 0)
                go = hit & D.top(1000) & (s * (o - near) > 0) & (s * (b.c - far) > 0)
            seen |= hit
            d, j = np.nonzero(go)
            c = {"target": far[d, j]} if stop is not None else {}
            if stop:
                c["stop"] = near[d, j]
            out.append(D.frame(d, j, b.t, np.full(d.size, -s), **c))
    return L.concat(D, out)


def anchored(D, side=1, stretch=3.0, wait=10):
    """The average price since the last release (at most 90 sessions old, ``wait`` at least), after the
    price was ``stretch`` daily volatilities above it, on the first session that comes back: a limit
    order at the average, from 09:35. ``side`` -1: from below, sold."""
    c = L.shares(D, AGE)
    v = L.hist(D, "dv", AGE)
    q = ratio(v, L.hist(D, "last", AGE) * c)  # shares at the day's last price, about its average
    p, lo = L.hist(D, "last", AGE) * c, L.hist(D, "low" if side > 0 else "high", AGE) * c
    s = L.hist(D, "sigma", AGE)
    e = _releases(D, AGE)
    cv, cq, age = np.zeros(D.N), np.zeros(D.N), np.full(D.N, -1)
    far, back = np.zeros(D.N, bool), np.zeros(D.N, bool)
    out = np.full((D.D, D.N), np.nan)
    known = np.zeros((D.D, D.N), bool)
    k = D.events("release").filter(pl.col("t") <= 5)
    known[k["d"].to_numpy(), k["j"].to_numpy()] = True
    for i in range(AGE + D.D):
        if i >= AGE:  # a release later today is not known yet
            ok = (age >= wait - 1) & (age < AGE) & far & ~back & ~known[i - AGE]
            out[i - AGE] = np.where(ok, ratio(cv, cq), np.nan)
        new = e[i]
        cv, cq = np.where(new, 0, cv), np.where(new, 0, cq)
        age = np.where(new, 0, np.where(age >= 0, age + 1, -1))
        far, back = far & ~new, back & ~new
        a = ratio(cv, cq)  # through the session before
        with np.errstate(invalid="ignore"):
            back |= far & (side * (lo[i] - a * (1 + side * 0.002)) <= 0)
            cv, cq = cv + np.nan_to_num(v[i]), cq + np.nan_to_num(q[i])
            far |= (age >= 0) & (side * (p[i] / ratio(cv, cq) - 1) > stretch * s[i])
    x = out / c[AGE:]
    with np.errstate(invalid="ignore"):
        ok = D.top(1000) & (side * (D.price(5) - x) > 0) & ~D.early[:, None]
        first = (D.b.low if side > 0 else D.b.high)[:, 0]
        ok &= side * (first - x) > 0
    d, j = np.nonzero(ok)
    return D.frame(d, j, 5, np.full(d.size, side), limit=x[d, j], expire=np.full(d.size, 389))


def to(n):
    return Spec(entry="limit", exit="close", days=n)


VARIANTS = [
    Variant("TS104", "main: into an old gap, target its far edge", fill, Spec()),
    Variant("TS104", "no target or stop, to the close", partial(fill, stop=None), Spec()),
    Variant("TS104", "gaps of 2 deviations", partial(fill, wide=2.0), Spec()),
    Variant("TS104", "earnings gaps (expected to hold)", partial(fill, earnings=True), Spec()),
    Variant("TS104", "gaps without earnings", partial(fill, earnings=False), Spec()),
    Variant("TS104", "third close", partial(fill, stop=None), Spec(exit="close", days=2)),
    Variant(
        "TS105", "main: first return to the average since earnings, third close", anchored, to(2)
    ),
    Variant("TS105", "same close", anchored, to(0)),
    Variant("TS105", "from below, sold, third close", partial(anchored, side=-1), to(2)),
]
