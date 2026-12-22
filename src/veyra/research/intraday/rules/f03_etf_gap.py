"""F3: opening gaps and pre-market moves of index and sector ETFs: small ones fade, large ones go on."""

import numpy as np

from veyra.research.intraday.r3_data import _roll

from . import Spec, Variant, at, partial, ratio, sides
from ._macro import CPI, JOBS, last_ext, only, release_day

IDX = ("SPY", "QQQ", "IWM")
WIDE = (*IDX, "DIA", "XLB", "XLE", "XLF", "XLI", "XLK", "XLP", "XLU", "XLV", "XLY")
own = Spec(hedge=None)


def gap(D, lo=0.3, hi=1.0, side=-1, names=WIDE, macro=None, counter=False, t=5):
    g = ratio(D.opening("r_on", 5), D.pre["sig_on"])
    ok = (np.abs(g) > lo) & (np.abs(g) < hi) & only(D, names)
    if macro is not None:
        ok &= (release_day(D) == macro)[:, None]
    if counter:  # the gap goes against the day before
        prev = np.vstack([np.full((1, D.N), np.nan), D.after["ret"][:-1]])
        ok &= np.sign(prev) == -np.sign(g)
    return sides(D, np.where(ok, side * np.sign(g), 0), t, z=g, target=D.pre["pc"])


def follow(D, **kw):
    return gap(D, side=1, **kw).drop("target")


def morning(D, z=0.3, days=None, names=IDX, side=1, unit="night"):
    """At 09:25: with the 08:30-09:25 part of the pre-market move, beyond ``z`` normal nights
    (or, ``own``, of its own 60-session deviation)."""
    b = ratio(last_ext(D, 0, 65), last_ext(D, 0, 54)) - 1
    u = D.pre["sig_on"] if unit == "night" else np.sqrt(_roll(b * b, 60, 20))
    s = ratio(b, u)
    ok = (np.abs(s) > z) & only(D, names)
    if days is not None:
        ok &= days(D)[:, None]
    return sides(D, np.where(ok, side * np.sign(b), 0), -5, z=s)


def quiet_days(D):
    return ~release_day(D)


M = Spec(entry="moo", exit="minute", at=30, hedge=None)
M60 = Spec(entry="moo", exit="minute", at=60, hedge=None)
EV = (*IDX, "TLT", "GLD")
over = partial(morning, z=2.0, days=release_day, names=EV, side=-1, unit="own")
VARIANTS = [
    Variant("TS5", "main: small gap faded, filled or 12:00", gap, at(150, hedge=None)),
    Variant("TS5", "small gap faded, 10:30", lambda D: gap(D).drop("target"), at(60, hedge=None)),
    Variant("TS5", "no release at 08:30", partial(gap, macro=False), at(150, hedge=None)),
    Variant("TS5", "gap against the day before", partial(gap, counter=True), at(150, hedge=None)),
    Variant("TS5", "large gap followed, close", partial(follow, lo=2.0, hi=99), own),
    Variant("TS5", "over 1.5 followed, close", partial(follow, lo=1.5, hi=99), own),
    Variant("TS14", "main: with 08:30-09:25, to 10:00", morning, M),
    Variant("TS14", "to 10:30", morning, M60),
    Variant("TS14", "release days", partial(morning, days=release_day), M),
    Variant("TS14", "other days", partial(morning, days=quiet_days), M),
    Variant("EV140", "main: release overshoot faded, 10:30", over, M60),
    Variant("EV140", "to 10:00", over, M),
    Variant("EV140", "CPI and payrolls", partial(over, days=partial(release_day, ids=(CPI, JOBS))), M60),
    Variant("EV140", "over 1 unit", partial(over, z=1.0), M60),
]  # fmt: skip
