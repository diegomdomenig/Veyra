"""F408 (round 6, family "locks": AT-04): the screen counts from yesterday's close.

Story. Every list and alert shows the change from yesterday's close. A stock that opened up and lost it all looks
unchanged and nobody comes. A fall of the session that the screen shows brings buyers, and it comes back because
of them.

Rule. 11:00, 12:00 and 13:00, a name once. Ranks 1-1000 over $10, no news since the last close; down 2.5 or more daily
deviations since the open and 2.5 or more against yesterday's close, but not over 9.5% (Rule 201 stays out). The
ten deepest of a session by the residual against the sector. Bought at the market, sold in the closing auction,
sector ETF at the name's beta.

Controls, a square from 2 deviations on (at 2.5 only 56 falls are hidden). Visible: 2 since the open and on the screen.
Hidden: 2 since the open, the screen shows less than one. Same screen, smaller fall: 2 on the screen, less than one
since the open. If the display does it, the visible beat the hidden
and equal the second; if the size of the session's fall does it, the visible equal the hidden. The critic's direct
test: visible fallers that retail visits (its volume so far over its norm for these minutes above the median of all
visible ones, a number fixed on counts) against the rest. The mirror: rises sold.

Forecast 10-12 at 6.5, 400 a year. Dead as a trade under 10 gross; dead as attention if the visited earn no more than
the unvisited, or the hidden as much as the visible.

Seen on 2012-2017: no bar, it doesn't go on. Main 16.2 at 7.7 (t 3.5; 2016 and 2017 below zero), but the names the screen
shows 6% down or less make 6.7 at 7.2, so the gain is PF45's. Dead as attention: visited 14.6, not visited 15.3. The
hidden lose (-16.6, t -1.9) and the same screen after a smaller fall makes 2.0: a fall must be both of the session and
against yesterday to come back. The mirror, a control, made 11.9 at 7.8 (t 3.3); it would need a thesis of its own."""

import numpy as np

from veyra.research.intraday import r3_data as RD

from . import Spec, Variant, partial, ratio
from . import _levels as L
from .f35_residual_reversion import own

CLOCKS = (90, 150, 210)
# retail's volume over its norm: median of the 1,976 visible falls of 2012-2017 (counted before any pricing)
MEDIAN = 2.4


def visits(D, t, w=20):
    """(D, N) shares retail has traded by ``t`` over the mean of the same minutes in the ``w`` sessions before."""
    k = t // 5
    x = sum(np.asarray(D.flow[f][:, :k]).sum(axis=1, dtype=np.float64) for f in ("rbuy", "rsell"))
    old = sum(RD._flow_tail(D.year, f, 0, k, w) for f in ("rbuy", "rsell"))
    return ratio(x, RD._roll(np.concatenate([old, x]), w, w // 2)[w:])


def screen(D, kind="visible", z=2.5, up=False, cap=10, visited=None, floor=0.095):
    s = -1 if up else 1  # for a fall
    done, left, out = np.zeros((D.D, D.N), bool), np.full(D.D, cap), []
    ok = D.top(1000) & (D.pre["pc"] > 10) & ~D.early[:, None]
    for t in CLOCKS:
        r0, r1 = D.ret(0, t), D.ret(None, t)
        a, b = (-s * ratio(x, D.pre["sigma"]) for x in (r0, r1))  # how far it fell, in deviations
        e = -s * ratio(D.resid(r1), D.pre["sigma"])
        with np.errstate(invalid="ignore"):
            q = ok & ~done & (-s * r1 < floor)
            q &= {"visible": (a >= z) & (b >= z), "hidden": (a >= z) & (b < 1),
                  "small": (a < 1) & (b >= z)}[kind]  # fmt: skip
        d, j = np.nonzero(q)
        k = L.quiet(D, d, j, t)
        d, j = d[k], j[k]
        v = np.where(D.retail_ok, visits(D, t), np.nan)[d, j]
        if visited is not None:
            with np.errstate(invalid="ignore"):
                k = (v > MEDIAN) if visited else (v <= MEDIAN)
            d, j, v = d[k], j[k], v[k]
        i = np.lexsort((j, -np.nan_to_num(e[d, j]), d))
        d, j, v = d[i], j[i], v[i]
        k = np.arange(d.size) - np.searchsorted(d, d) < left[d]
        d, j, v = d[k], j[k], v[k]
        done[d, j] = True
        left -= np.bincount(d, minlength=D.D)
        out.append(D.frame(d, j, t, np.full(d.size, s), since=r0[d, j], shown=r1[d, j], visits=v))
    return L.concat(D, out)


def V(name, **kw):
    return Variant("AT-04", name, partial(own, fn=partial(screen, **kw)), Spec())


MAIN = "main: fell 2.5 deviations since the open and on the screen, bought"
TWO = "square: 2 deviations since the open and on the screen"
HID, SMALL = (
    "control: the same fall, hidden on the screen",
    "control: the same screen, a smaller fall",
)
VIS, NOT = "visible and visited by retail", "visible, not visited (control)"
VARIANTS = [
    V(MAIN),
    V(TWO, z=2.0),
    V(HID, kind="hidden", z=2.0),
    V(SMALL, kind="small", z=2.0),
    V(VIS, visited=True),
    V(NOT, visited=False),
    V("mirror: rises, sold", up=True),
]
DIFFS = [(f"AT-04 {TWO}", f"AT-04 {HID}"), (f"AT-04 {TWO}", f"AT-04 {SMALL}"),
         (f"AT-04 {VIS}", f"AT-04 {NOT}")]  # fmt: skip
