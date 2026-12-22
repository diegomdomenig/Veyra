"""F169: a push into the settlement of crude oil (14:30), gold (13:30, and the London fix at 10:00) or
Treasury futures (15:00) reverses after it. In the weeks when the clocks of London and New York are
four hours apart the fix is at 11:00."""

import numpy as np
import polars as pl

from . import Spec, Variant, partial, ratio
from . import _calx as X
from ._macro import only

WINDOWS = {"USO": (270, 300), "GLD": (210, 240), "TLT": (300, 330)}


def settled(D, z=1.0, names=("USO", "GLD", "TLT"), wait=1, hold=29, days=None, spy=False):
    """A minute after each ETF's settlement, against its last half hour when that is over ``z``
    volatilities; out ``hold`` minutes later. ``spy``: SPY in the same windows. ``days``: only the 5th to
    9th session of the month (``roll``) or the last (``end``)."""
    out = []
    for k in names:
        a, b = WINDOWS[k]
        s = ratio(D.ret(a, b), D.vol(a, b))
        x = np.where((np.abs(s) > z) & only(D, ("SPY" if spy else k,)), -np.sign(s), 0)
        x = pick(D, x, days)
        d, j = np.nonzero(x)
        out.append(D.frame(d, j, b + wait, x[d, j], exit_t=np.full(d.size, b + wait + hold)))
    return pl.concat(out)


def pick(D, x, days):
    if days == "roll":
        i = X.into(D)
        return np.where(((i >= 4) & (i <= 8))[:, None], x, 0)
    return np.where((X.left(D) == 0)[:, None], x, 0) if days == "end" else x


def pressed(D, z=1.0, names=("USO", "GLD", "TLT")):
    """Five minutes before the settlement, with the move of the window so far."""
    out = []
    for k in names:
        a, b = WINDOWS[k]
        s = ratio(D.ret(a, b - 5), D.vol(a, b - 5))
        d, j = np.nonzero((np.abs(s) > z) & only(D, (k,)))
        out.append(D.frame(d, j, b - 5, np.sign(s[d, j]), exit_t=np.full(d.size, b)))
    return pl.concat(out)


def oil(D, z=1.5, names=("USO",), days=None):
    """After 14:30 against USO's move from 14:00, in USO or in energy shares."""
    s = ratio(D.ret(270, 300), D.vol(270, 300))[:, [D.etf["USO"]]]
    x = np.where((np.abs(s) > z) & only(D, names), -np.sign(s), 0)
    return X.place(D, pick(D, x, days), 301)


def fix(D, names=("GLD",), z=-0.5, wait=2, hold=43, weeks="all", moved=True, side=1, early=False):
    """After the London fix (10:00; 11:00 in the shifted weeks if ``moved``): long when the half hour
    before fell over ``-z`` volatilities (None: always). ``early``: from 15 minutes before the fix to it.
    ``weeks``: ``shifted`` or ``all``."""
    g = X.clock_gap(D)
    out = []
    for late in (False, True):
        on = g == late if moved else np.full(D.D, not late)
        if weeks == "shifted":
            on = on & g
        t = 90 if late else 30
        x = np.where(only(D, names)[None] & on[:, None], side, 0)
        if z is not None:
            s = ratio(D.ret(t - 30, t), D.vol(t - 30, t))
            x = np.where(s < z, x, 0)
        d, j = np.nonzero(x)
        at, until = (t - 15, t) if early else (t + wait, t + wait + hold)
        out.append(D.frame(d, j, at, x[d, j], exit_t=np.full(d.size, until)))
    return pl.concat(out)


T = Spec(exit="minute", hedge=None)
VARIANTS = [
    Variant("FL89", "main: USO after 14:30, to 15:15", oil, Spec(exit="minute", at=345, hedge=None)),
    Variant("FL89", "USO, 1 sigma", partial(oil, z=1.0), Spec(exit="minute", at=345, hedge=None)),
    Variant("FL89", "USO, to the close", oil, Spec(hedge=None)),
    Variant("FL89", "energy ETFs against USO's move", partial(oil, names=("XOP", "OIH", "XLE")), Spec(exit="minute", at=345, hedge=None)),
    Variant("FL89", "USO, 5th to 9th session of the month", partial(oil, days="roll"), Spec(exit="minute", at=345, hedge=None)),
    Variant("TS15", "main: reversal after each settlement", settled, T),
    Variant("TS15", "reversal, oil", partial(settled, names=("USO",)), T),
    Variant("TS15", "reversal, gold", partial(settled, names=("GLD",)), T),
    Variant("TS15", "reversal, Treasuries", partial(settled, names=("TLT",)), T),
    Variant("TS15", "reversal, roll days", partial(settled, days="roll"), T),
    Variant("TS15", "Treasuries, month end", partial(settled, names=("TLT",), days="end"), T),
    Variant("TS15", "SPY in the same windows (control)", partial(settled, spy=True), T),
    Variant("TS15", "main: continuation, last 5 minutes", pressed, T),
    Variant("FL88", "main: gold after a fall into the fix", fix, T),
    Variant("FL88", "gold after the fix, always", partial(fix, z=None), T),
    Variant("FL88", "gold short into the fix, always", partial(fix, z=None, early=True, side=-1), T),
    Variant("FL88", "gold miners after a fall", partial(fix, names=("GDX",)), T),
    Variant("FL88", "shifted weeks, 11:00", partial(fix, z=None, weeks="shifted"), T),
    Variant("FL88", "shifted weeks, 10:00 (control)", partial(fix, z=None, weeks="shifted", moved=False), T),
]  # fmt: skip
