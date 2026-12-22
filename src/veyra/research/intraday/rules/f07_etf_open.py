"""F7: sector ETFs are mispriced in the first minutes, before their stocks have opened."""

import numpy as np

from veyra.research.intraday.r3_data import _roll

from . import Spec, Variant, at, partial, ratio, sides
from ._macro import last_ext, only

NOT = ("SPY", "QQQ", "IWM", "DIA", "MDY", "TLT", "HYG", "LQD", "GLD", "USO")


def off(D, t=2, z=3.0, pre=True, names=None, calm=None):
    use = only(D, names) if names else only(D, ()) & ~only(D, NOT)
    p = np.full((D.D, D.N), np.nan)
    c = np.flatnonzero(use | only(D, ("SPY",)))
    x = np.asarray(D.m.px[:, :, :t])[:, c]
    for k in range(t):
        p[:, c] = np.where(np.isfinite(x[:, :, k]), x[:, :, k], p[:, c])
    e = D.resid(ratio(p, D.pre["pc"]) - 1, "SPY")
    if pre:
        q = D.resid(ratio(last_ext(D, 0, 65), D.pre["pc"]) - 1, "SPY")
        e = e - np.nan_to_num(q)
    s = ratio(e, np.sqrt(_roll(e * e, 60, 20)))
    ok = use & (np.abs(s) > z)
    if calm is not None:
        i = D.etf["SPY"]
        wild = np.abs(last_ext(D, 0, 65)[:, i] / D.pre["pc"][:, i] - 1) > D.pre["sig_on"][:, i]
        ok &= (wild != calm)[:, None]
    return sides(D, np.where(ok, -np.sign(s), 0), t, z=s, beta=D.pre["beta"])


def V(name, fn, spec):
    return Variant("FL97", name, fn, spec, minutes=True)


VARIANTS = [
    V("main: 09:32, 3 units, to 09:45", off, at(15)),
    V("2 units", partial(off, z=2.0), at(15)),
    V("no pre-market adjustment", partial(off, pre=False), at(15)),
    V("09:35", partial(off, t=5), at(15)),
    V("to 10:00", off, at(30)),
    V("wild opens", partial(off, calm=False, z=2.0), at(15)),
    V("XBI and KRE", partial(off, names=("XBI", "KRE"), z=2.0), at(15)),
    V("to the close", off, Spec()),
]
