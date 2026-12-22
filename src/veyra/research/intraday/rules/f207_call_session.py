"""F207: calls held while the market is open, by the minute printed in the release.

Thresholds are in normal moves for the time of day; a results day moves about twice as much, so "one unit
of a results day" is 2 here (scale only, set before any return was seen)."""

import numpy as np
import polars as pl

from . import Spec, Variant, hold, partial, sector
from . import _calls as C
from . import _events as E


def follow(D, wait=45, z=2.0, lo=0, hi=270, top=2000, low=0, who="call", against="", filed=True):
    """With the sector-relative move of the first ``wait`` minutes of the call, once over ``z``. ``who``:
    ``early`` for reporters whose call is over, on the same clock. ``against``: ``day`` only where it
    contradicts the move from the previous close to the call."""
    if who == "call":
        e = C.calls(D, lo, hi, filed).filter(pl.col("t") <= -5)
        d, j, x = E.cols(e, "d", "j", "x")
        t0 = C.grid(x)
    else:
        d, j, t0 = C.early(D)
    r, u, _ = E.move(D, d, j, t0, t0 + wait)
    k = E.member(D, d, j, top, low)
    with np.errstate(invalid="ignore"):
        k &= np.abs(u) >= z
        if against:
            k &= t0 >= 5
            b, bz, _ = E.move(D, d, j, np.full(d.size, -1), np.maximum(t0, 5))
            k &= (np.abs(bz) >= 1) & (b * r < 0)
    return D.frame(d[k], j[k], (t0 + wait)[k], np.sign(r[k]), z=u[k])


def at_close(D, who="call"):
    """The same trade, entered in the closing auction."""
    x = follow(D, who=who)
    return x.with_columns(t=pl.lit(370, pl.Int32))


def takes_back(D, when="call", least=1 / 3, z=1.5):
    """Gap over ``z`` normal nights; the 45 minutes from the start of the call (``before``: the 45 before it)
    give back at least ``least`` of it: with them, against the gap."""
    e = C.calls(D, 0 if when == "call" else 45, 270).filter(pl.col("t") <= -5)
    d, j, x = E.cols(e, "d", "j", "x")
    t0 = C.grid(x) - (0 if when == "call" else 45)
    r, _, _ = E.move(D, d, j, t0, t0 + 45)
    g = D.resid(D.opening("r_on", 5))
    with np.errstate(invalid="ignore", divide="ignore"):
        gz = (g / D.pre["sig_on"])[d, j]
        g = g[d, j]
        k = E.member(D, d, j) & (np.abs(gz) >= z) & (r * np.sign(g) <= -least * np.abs(g))
    return D.frame(d[k], j[k], (t0 + 45)[k], -np.sign(g[k]))


def lull(D, who="call", z=1.5):
    """Calls at 10:30 or later: against the move from 09:45 to five minutes before."""
    if who == "call":
        e = C.calls(D, 60, 330).filter(pl.col("t") <= -5)
        d, j, x = E.cols(e, "d", "j", "x")
        c = C.grid(x)
    else:
        d, j, c = C.early(D)
        k = c >= 60
        d, j, c = d[k], j[k], c[k]
    r, u, _ = E.move(D, d, j, np.full(d.size, 15), c - 5)
    with np.errstate(invalid="ignore"):
        k = E.member(D, d, j) & (np.abs(u) >= z)
    return D.frame(d[k], j[k], (c - 5)[k], -np.sign(r[k]))


def peers(D, who="call", z=2.0, share=1 / 3, k=3, fresh=False, top=2000, low=0):
    """The closest text peers of a company whose call moved it by ``z``: those that did less than ``share``
    of what their usual link implies follow. ``fresh``: only peers without results in 15 sessions."""
    if who == "call":
        d, j, x = E.cols(C.calls(D, 0, 270).filter(pl.col("t") <= -5), "d", "j", "x")
        t0 = C.grid(x)
    else:
        d, j, t0 = C.early(D)
    r, u, _ = E.move(D, d, j, t0, t0 + 45)
    with np.errstate(invalid="ignore"):
        q = np.abs(u) >= z
    d, j, t0, r = d[q], j[q], t0[q], r[q]
    i, o, _ = D.linked(d, j, "tnic3", k)
    want = D.pair_beta(d[i], o, j[i]) * r[i]
    x = pl.DataFrame({"d": d[i], "j": o, "t0": t0[i], "want": want, "react": r[i]})
    x = x.filter(pl.col("want").is_finite() & (pl.col("want") * pl.col("react") > 0))
    x = x.group_by("d", "j", "t0").agg(pl.col("want").mean()).sort("d", "t0", "j")
    x = x.unique(["d", "j"], keep="first", maintain_order=True)
    d, j, t0, want = E.cols(x, "d", "j", "t0", "want")
    own, _, _ = E.move(D, d, j, t0, t0 + 45)
    s = np.sign(want)
    m = E.mask(D, D.events("release"))
    with np.errstate(invalid="ignore"):
        q = E.member(D, d, j, top, low) & (own * s < share * np.abs(want)) & (np.abs(want) > 5e-4)
    q &= ~E.own_news(D, d, j, t0 + 45, ("release", "8-K"))
    if fresh:
        q &= ~E.lately(m, 15)[d, j]
    return D.frame(d[q], j[q], (t0 + 45)[q], s[q], want=np.abs(want[q]))


NEXT = Spec(exit="close", days=1)
VARIANTS = [
    Variant("NE1", "main: first 45 min of the call followed to the close", sector(follow), Spec()),
    Variant("NE1", "to the next close", sector(follow), NEXT),
    Variant("NE1", "ranks 1001-2000", sector(partial(follow, top=2000, low=1000)), Spec()),
    Variant("NE1", "same clock, call already over (control)", sector(partial(follow, who="early")), Spec()),
    Variant("NE1", "same clock, call already over, to the next close (control)", sector(partial(follow, who="early")), NEXT, "added after the first run: the control and the cheap entry of the next-close result"),
    Variant("NE1", "entered in the closing auction, to the next close", sector(at_close), Spec(entry="moc", exit="close", days=1), "added after the first run: the control and the cheap entry of the next-close result"),
    Variant("LK50", "main: from 1 normal unit", sector(partial(follow, z=1.0)), Spec()),
    Variant("LK50", "after 75 min of the call", sector(partial(follow, wait=75)), Spec()),
    Variant("LK50", "calls 13:00-15:00 to the next open", sector(partial(follow, lo=210, hi=330)), Spec(exit="open", days=1)),
    Variant("FT4", "call contradicts the move since the last close", sector(partial(follow, against="day", z=1.0)), Spec()),
    Variant("NE2", "main: the call gives back a third of the gap", sector(takes_back), Spec()),
    Variant("NE2", "given back in the 45 min before the call (control)", sector(partial(takes_back, when="before")), Spec()),
    Variant("NE6", "main: against the move before the call", sector(lull), hold(65)),
    Variant("NE6", "same clock, call already over (control)", sector(partial(lull, who="early")), hold(65)),
    Variant("NE5", "main: slow peers of a call's move", sector(peers), Spec()),
    Variant("NE5", "peers without results in 15 sessions", sector(partial(peers, fresh=True)), Spec()),
    Variant("NE5", "peers of reporters whose call is over (control)", sector(partial(peers, who="early")), Spec()),
]  # fmt: skip
