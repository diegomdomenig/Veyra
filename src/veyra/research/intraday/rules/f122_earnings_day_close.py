"""F122: a results-day move that held or grew by 15:30 goes on for days."""

import numpy as np

from . import Spec, Variant, extremes, partial, sector, sides
from . import _events as E


def drift(D, shape=True, gone=False, q=1 / 3, top=1000, lo=0, t=360, down=False):
    """The session's reporters by their residual move from the previous close to 15:30: the top
    and bottom ``q``, where the day went on with the gap (``shape``). ``gone``: instead every
    reporter whose gap (over a normal night) has fully reversed, faded back to it."""
    d, j = E.cols(E.releases(D), "d", "j")
    r, z, _ = E.move(D, d, j, -1, t, unit="day")
    s = D.resid(D.ret(0, t))[d, j]
    g = D.resid(D.opening("r_on", t))[d, j]
    x = np.full((D.D, D.N), np.nan)
    ok = E.member(D, d, j, top, lo) & np.isfinite(z)
    if gone:
        with np.errstate(invalid="ignore"):
            ok &= (np.abs(g / D.pre["sig_on"][d, j]) >= 1) & (r * g < 0)
        x[d[ok], j[ok]] = np.sign(g[ok])
        return sides(D, x, t)
    x[d[ok], j[ok]] = z[ok]
    y = extremes(x, q, 6)
    if shape:
        with np.errstate(invalid="ignore"):
            bad = ~(s * g >= 0)
        y[d[bad], j[bad]] = 0
    if down:
        y = np.minimum(y, 0)
    return sides(D, y, t, z=x)


def moc(n, exit="close"):
    return Spec(entry="moc", exit=exit, days=n)


main = sector(drift)
VARIANTS = [
    Variant("EV61", "main: gap confirmed, 2 sessions", main, moc(2)),
    Variant("EV61", "next open", main, moc(1, "open")),
    Variant("EV61", "1 session", main, moc(1)),
    Variant("EV61", "5 sessions", main, moc(5)),
    Variant("EV61", "any shape, 2 sessions", sector(partial(drift, shape=False)), moc(2)),
    Variant("EV61", "gap fully reversed, back towards it, 2 sessions", sector(partial(drift, gone=True)), moc(2)),
    Variant("EV61", "falls only, 2 sessions", sector(partial(drift, down=True)), moc(2)),
    Variant("EV61", "ranks 1001-2000, 2 sessions", sector(partial(drift, top=2000, lo=1000)), moc(2)),
]  # fmt: skip
