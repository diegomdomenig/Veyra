"""F100: arbitrageurs close positions before the night, so overpriced stocks that are hard to short rise
in the last half hour and give it back overnight. Short interest exists from 2018; share issuance
is left out of the score."""

import warnings

import numpy as np

from . import Spec, Variant, extremes, partial, sides
from . import _more as M


def _scores(D):
    """(D, N) by name, from the sessions before: idiosyncratic volatility (63 sessions) and the
    average rank of what marks overpricing (it, the best day of the last month, low 12-month
    momentum, short interest, low operating income over assets)."""
    if "_mispriced" not in D.__dict__:
        iv, mom = np.full((D.D, D.N), np.nan), np.full((D.D, D.N), np.nan)
        cols = np.arange(D.N)
        for d in range(D.D):
            h = D.history(np.full(D.N, d), cols, 252)
            ok = np.isfinite(h)
            with np.errstate(invalid="ignore"), warnings.catch_warnings():
                warnings.simplefilter("ignore", RuntimeWarning)
                iv[d] = np.where(
                    ok[:, -63:].sum(axis=1) >= 42, np.nanstd(h[:, -63:], axis=1), np.nan
                )
                mom[d] = np.where(ok.sum(axis=1) >= 190, np.nansum(h[:, :-21], axis=1), np.nan)
        with np.errstate(invalid="ignore", divide="ignore"):
            roa = M.asof(D, M.fundamental("op_income_ttm")) / M.asof(D, M.fundamental("assets"))
        parts = [_rank(D, x) for x in (iv, D.trailing("ret", 21, "max"), -mom, M.shorted(D), -roa)]
        n = np.isfinite(np.stack(parts)).sum(axis=0)
        s = np.where(n >= 3, np.nansum(np.stack(parts), axis=0) / np.maximum(n, 1), np.nan)
        D.__dict__["_mispriced"] = {"iv": iv, "score": s}
    return D.__dict__["_mispriced"]


def _rank(D, x):
    """Rank among the session's members, 0 to 1."""
    x = np.where(D.top(2000), x, np.nan)
    ok = np.isfinite(x)
    r = np.argsort(np.argsort(np.where(ok, x, np.inf), axis=1), axis=1)
    return np.where(ok, r / np.maximum(ok.sum(axis=1, keepdims=True), 1), np.nan)


def retreat(D, by="iv", t=360, side=1, eve=False, q=0.05, top=2000):
    """At ``t``: long the most overpriced ``q`` of the names and short the least (``side`` -1: the
    reverse). ``eve``: only before a weekend or a holiday."""
    x = side * extremes(np.where(D.top(top), _scores(D)[by], np.nan), q)
    if eve:
        cal = M.r3.calendar()["date"].to_numpy().astype("datetime64[D]")
        nxt = cal[np.minimum(np.searchsorted(cal, D.dates) + 1, cal.size - 1)]
        x[(nxt - D.dates).astype(int) < 2] = 0
    return sides(D, x, t)


B = {"hedge": None}
DAY, NIGHT = Spec(**B), Spec(entry="moc", exit="open", days=1, **B)
night = partial(retreat, t=370, side=-1)
VARIANTS = [
    Variant("FL17", "main: volatility, 15:30 to the close", retreat, DAY),
    Variant("FL17", "score, 15:30 to the close", partial(retreat, by="score"), DAY),
    Variant("FL17", "volatility, 15:00 to the close", partial(retreat, t=330), DAY),
    Variant("FL17", "volatility, Fridays and holiday eves", partial(retreat, eve=True), DAY),
    Variant("FL17", "volatility, ranks 1-1000", partial(retreat, top=1000), DAY),
    Variant("FL17", "second leg: volatility, close to open, reversed", night, NIGHT),
    Variant("FL17", "second leg: score", partial(night, by="score"), NIGHT),
    Variant("FL17", "second leg: Fridays and holiday eves", partial(night, eve=True), NIGHT),
    Variant("FL17", "second leg: ranks 1-1000", partial(night, top=1000), NIGHT),
]  # fmt: skip
