"""F153: a midday reading of risk appetite across assets, traded through high- against low-beta stocks."""

import numpy as np

from . import Spec, Variant, extremes, partial, sides
from . import _cross as X

# (long, short): the pair's return is higher when investors take risk; "": outright
OUTSIDE = (("HYG", "LQD"), ("", "TLT"), ("", "GLD"), ("USO", ""))
INSIDE = (("IWM", "SPY"), ("XLY", "XLP"), ("SMH", "XLU"), ("KRE", "XLF"))
RISK, SAFE = ("IWM", "SMH", "XLY"), ("XLP", "XLU")


def score(D, t, pairs):
    r = D.ret(None, t)

    def leg(q):
        return r[:, D.etf[q]] if q else 0.0

    return np.nanmean(np.stack([X.zpast(leg(a) - leg(b)) for a, b in pairs]), axis=0)


def catch_up(D, t=150, z=1.5, pairs=OUTSIDE + INSIDE, etfs=False, outright=False, spy=False):
    """At ``t``: the high- less low-beta fifth's return since the previous close (ranks 1-1,000; ``etfs``: IWM, SMH, XLY against
    XLP, XLU) against what the score implies (60 sessions), beyond ``z``: it catches up. ``outright``: the score itself
    beyond ``z``, followed. ``spy``: SPY's return in place of the score (control)."""
    r = D.ret(None, t)
    if etfs:
        y = np.nanmean(r[:, D.etfs(*RISK)], axis=1) - np.nanmean(r[:, D.etfs(*SAFE)], axis=1)
    else:
        x = extremes(np.where(D.top(1000), D.pre["beta"], np.nan), 0.2)
        y = X.spread(x, r)
    s = X.zpast(r[:, D.etf["SPY"]]) if spy else score(D, t, pairs)
    if outright:
        g = X.zpast(s)
    else:
        A = np.stack([np.ones(D.D), s], axis=1)[:, None]
        b, sd = X.roll_fit(y[:, None], A)
        with np.errstate(invalid="ignore", divide="ignore"):
            g = ((b * A[:, 0]).sum(axis=1) - y) / sd
    with np.errstate(invalid="ignore"):
        g = np.where(np.abs(g) >= z, np.sign(g), 0)
    return X.group(D, g, t, RISK, SAFE) if etfs else sides(D, x * g[:, None], t)


N = Spec(hedge=None)
VARIANTS = [
    Variant("LL96", "main: 12:00, beta fifths catch up, close", catch_up, N),
    Variant("LL96", "ETFs", partial(catch_up, etfs=True), N),
    Variant(
        "LL96", "bonds, gold and oil only, ETFs", partial(catch_up, etfs=True, pairs=OUTSIDE), N
    ),
    Variant("LL96", "bonds, gold and oil only, stocks", partial(catch_up, pairs=OUTSIDE), N),
    Variant("LL96", "10:30, ETFs", partial(catch_up, t=60, etfs=True), N),
    Variant("LL96", "14:00, ETFs", partial(catch_up, t=270, etfs=True), N),
    Variant(
        "LL96", "score followed outright, ETFs", partial(catch_up, etfs=True, outright=True), N
    ),
    Variant(
        "LL96",
        "SPY instead of the score, ETFs (control)",
        partial(catch_up, etfs=True, spy=True),
        N,
    ),
]
