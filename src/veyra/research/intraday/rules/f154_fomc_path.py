"""F154: the path after an FOMC statement and after the minutes. About eight events a year each."""

import numpy as np

from . import Spec, Variant, at, partial, ratio
from . import _cross as X
from ._fed import minutes, presser, statement

ALL = ("SPY", "QQQ", "IWM", "TLT", "GLD", "KRE", "XLU")
SECTORS = (
    "XLB",
    "XLE",
    "XLF",
    "XLI",
    "XLK",
    "XLP",
    "XLU",
    "XLV",
    "XLY",
    "SMH",
    "KRE",
    "XBI",
    "XRT",
    "XHB",
    "IYR",
    "XOP",
)


def press(D, names=("SPY",), z=1.5, side=-1, conf=True, t=300):
    """Statements at 14:00 with a press conference at 14:30 (``conf`` False: without, the control): each ETF's move from
    14:00 to 14:30 beyond ``z`` of its usual half hour, faded at ``t``."""
    on = (statement(D) == 270) & (presser(D) == conf)
    s = ratio(D.ret(270, 300), D.vol(270, 300))
    out = []
    for q in names:
        x = s[:, D.etf[q]]
        with np.errstate(invalid="ignore"):
            out.append(X.signal(D, q, np.where(on & (np.abs(x) >= z), side * x, 0), t))
    return X.join(D, out)


def follow(D, names=("SPY",), z=1.0, t=360, every=False):
    """At 15:30: the move since the statement (14:00) beyond ``z``, followed. ``every``: the same rule on all other days (control)."""
    on = statement(D) == 270
    on = ~on if every else on
    s = ratio(D.ret(270, t), D.vol(270, t))
    out = []
    for q in names:
        x = s[:, D.etf[q]]
        with np.errstate(invalid="ignore"):
            out.append(X.signal(D, q, np.where(on & (np.abs(x) >= z), x, 0), t))
    return X.join(D, out)


def rotate(D, n=4, t=360):
    """At 15:30 on statement days: the ``n`` best against the ``n`` worst of 16 sector ETFs since 14:00."""
    c = D.etfs(*SECTORS)
    r = D.ret(270, t)[:, c]
    d = np.flatnonzero((statement(D) == 270) & np.isfinite(r).all(axis=1))
    o = np.argsort(r[d], axis=1, kind="stable")
    j = np.concatenate([c[o[:, :n]], c[o[:, -n:]]], axis=1)
    s = np.tile(np.r_[-np.ones(n), np.ones(n)], d.size)
    return D.frame(np.repeat(d, 2 * n), j.ravel(), t, s)


def reading(D, names=("TLT", "SPY"), z=2.0, side=1):
    """The minutes at 14:00: a move to 14:10 beyond ``z``, followed."""
    on, s = minutes(D) == 270, ratio(D.ret(270, 280), D.vol(270, 280))
    out = []
    for q in names:
        x = s[:, D.etf[q]]
        with np.errstate(invalid="ignore"):
            out.append(X.signal(D, q, np.where(on & (np.abs(x) >= z), side * x, 0), 280))
    return X.join(D, out)


N = {"hedge": None}
NC, NO = Spec(exit="close", days=1, **N), Spec(exit="open", days=1, **N)
VARIANTS = [
    Variant("EV136", "main: SPY, first move faded from 14:30 to the close", press, Spec(**N)),
    Variant("EV136", "SPY, to 15:15", press, at(345, **N)),
    Variant("EV136", "SPY, any size, to the close", partial(press, z=0.0), Spec(**N)),
    Variant(
        "EV136",
        "seven ETFs, each on its own move, to the close",
        partial(press, names=ALL),
        Spec(**N),
    ),
    Variant("EV136", "SPY, entered at 14:45", partial(press, t=315), Spec(**N)),
    Variant(
        "EV136",
        "seven ETFs, no press conference (control)",
        partial(press, names=ALL, conf=False),
        Spec(**N),
    ),
    Variant("EV137", "main: SPY, 15:30 to the next close", follow, NC),
    Variant("EV137", "SPY, to the close", follow, Spec(**N)),
    Variant("EV137", "seven ETFs, to the next open", partial(follow, names=ALL), NO),
    Variant("EV137", "seven ETFs, to the next close", partial(follow, names=ALL), NC),
    Variant("EV137", "4 best against 4 worst sectors, next close", rotate, NC),
    Variant(
        "EV137", "SPY, other days, to the next close (control)", partial(follow, every=True), NC
    ),
    Variant("EV147", "main: TLT and SPY, 14:10 to the close", reading, Spec(**N)),
    Variant("EV147", "to 15:00", reading, at(330, **N)),
    Variant("EV147", "seven ETFs", partial(reading, names=ALL), Spec(**N)),
    Variant("EV147", "moves beyond 1", partial(reading, z=1.0), Spec(**N)),
]
