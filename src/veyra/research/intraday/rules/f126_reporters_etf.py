"""F126: when companies of a sector report before the open, their sector ETF at first moves by their own
weight; what it means for the others is priced during the day. ETF members and weights are estimated
from industry codes and market value (no holdings data)."""

from functools import lru_cache

import numpy as np

from . import Spec, Variant, partial
from . import _events as E
from . import _more as M

BY_SIC = {"KRE": (6021, 6022, 6035, 6036), "XBI": (2834, 2835, 2836), "SMH": (3674,), "XOP": (1311,),
          "OIH": (1381, 1389), "ITB": (1531,), "XRT": tuple(range(5200, 5990))}  # fmt: skip


def members(D, broad=True):
    """ETF -> (D, N) its estimated members among the names of the universe."""
    ok, out = D.top(2000), {}
    for k, c in D.etf.items():
        if broad and (m := (D.sector == c) & ok).any():
            out[k] = m
        if k in BY_SIC:
            out[k] = np.isin(D.pre["sic"], BY_SIC[k]) & ok
    return out


def _score(D, t=15):
    """(D, E) sum over an ETF's reporters since the last close of root weight x sign x size (up to 5 daily
    volatilities) of their residual move to minute ``t``; NaN with fewer than 3 reporters, none of
    which weighs 5%. And the ETFs."""
    rel = E.mask(D, E.releases(D))
    with np.errstate(invalid="ignore", divide="ignore"):
        z = np.clip(D.resid(D.ret(None, t), "SPY") / D.pre["sigma"], -5, 5)
    m = members(D)
    out = np.full((D.D, len(m)), np.nan)
    for i, k in enumerate(m):
        w = np.where(m[k], np.nan_to_num(D.pre["mcap"]), 0)
        with np.errstate(invalid="ignore", divide="ignore"):
            w = w / w.sum(axis=1, keepdims=True)
        on = rel & m[k] & np.isfinite(z)
        use = (on.sum(axis=1) >= 3) | (np.where(on, w, 0).max(axis=1) > 0.05)
        out[use, i] = np.where(on, np.sqrt(np.nan_to_num(w)) * np.nan_to_num(z), 0).sum(axis=1)[use]
    return out, list(m)


@lru_cache(maxsize=2)
def _last_year(year, t):
    if year < 2012:  # no minute panel: the first year has only its own past
        return np.empty((0, 0)), []
    return _score(M.RD.load(year), t)


def signal(D, t=15, q=0.1):
    """(D, E) +1 / -1 where the score is in the top or bottom ``q`` of the scores of the 252 sessions before."""
    now, names = _score(D, t)
    old, before = _last_year(D.year - 1, t)
    x = np.full((len(old), len(names)), np.nan)
    for i, k in enumerate(names):
        if k in before:
            x[:, i] = old[:, before.index(k)]
    x, n = np.concatenate([x, now]), len(old)
    out = np.zeros(now.shape)
    for d in range(D.D):
        h = x[max(n + d - 252, 0) : n + d]
        for i in np.flatnonzero(np.isfinite(now[d])):
            v = h[np.isfinite(h[:, i]), i]
            if v.size >= 20:
                out[d, i] = (now[d, i] > np.quantile(v, 1 - q)) * 1.0 - (
                    now[d, i] < np.quantile(v, q)
                )
    return out, names


def reporters(D, t=15, q=0.1, basket=False, season=False):
    """The ETF (``basket``: its members that have not reported) against SPY at 09:45. ``season``: only in
    the first two weeks of a reporting season (from the 10th of its month)."""
    s, names = signal(D, t, q)
    if season:
        day, mon = (D.cal["session"].dt.day().to_numpy(), D.cal["session"].dt.month().to_numpy())
        s[~(np.isin(mon, (1, 4, 7, 10)) & (day >= 10) & (day <= 24))] = 0
    d, i = np.nonzero(s)
    if not basket:
        return D.frame(d, np.array([D.etf[names[k]] for k in i], np.int64), t, s[d, i])
    m, rel = members(D), E.mask(D, E.releases(D))
    x, w = np.zeros((D.D, D.N)), np.zeros((D.D, D.N))
    for a, k in zip(d, i, strict=True):
        on = m[names[k]][a] & ~rel[a] & D.top(1000)[a]
        x[a, on] += s[a, k]
        w[a, on] = np.maximum(w[a, on], 1 / max(on.sum(), 1))
    a, b = np.nonzero(x)
    return D.frame(a, b, t, np.sign(x[a, b]), weight=w[a, b])


def bellwether(D, t=30, z=3.0, small=False, basket=False):
    """At 10:00: one of an ETF's five largest members moved over ``z`` daily volatilities on its results and the
    ETF's lead over SPY is no more than that member's own weight in it: the ETF its way."""
    rel = E.mask(D, E.releases(D))
    r = D.resid(D.ret(None, t), "SPY")
    raw = D.ret(None, t)
    out, wt = np.zeros((D.D, D.N)), np.ones((D.D, D.N))
    with np.errstate(invalid="ignore", divide="ignore"):
        big = rel & (np.abs(r / D.pre["sigma"]) >= z)
        for k, m in members(D, broad=not small).items():
            c = D.etf[k]
            cap = np.where(m, np.nan_to_num(D.pre["mcap"]), 0)
            w = cap / cap.sum(axis=1, keepdims=True)
            five = cap >= np.sort(cap, axis=1)[:, [-5]]
            on = big & five & m
            own = np.where(on, w * np.nan_to_num(r), 0).sum(axis=1)
            lead = raw[:, c] - raw[:, D.etf["SPY"]]
            go = np.where(on.any(axis=1) & (lead * np.sign(own) <= np.abs(own)), np.sign(own), 0)
            if basket:
                rest = m & ~rel & D.top(1000)
                out += rest * go[:, None]
                wt = np.where(
                    rest & (go != 0)[:, None], 1 / np.maximum(rest.sum(axis=1), 1)[:, None], wt
                )
            else:
                out[:, c] = go
    a, b = np.nonzero(out)
    return D.frame(a, b, t, np.sign(out[a, b]), weight=wt[a, b])


N = "members and weights estimated from industry codes and market value"
VARIANTS = [
    Variant("LL28", "main: ETF, outer deciles, 09:45 to the close", reporters, Spec(), N),
    Variant("LL28", "next close", reporters, M.NEXT, N),
    Variant("LL28", "members that have not reported", partial(reporters, basket=True), Spec(), N),
    Variant("LL28", "outer quintiles", partial(reporters, q=0.2), Spec(), N),
    Variant("LL28", "first two weeks of the season", partial(reporters, season=True, q=0.2), Spec(), N),
    Variant("EV67", "main: one of the five largest, ETF at 10:00, close", bellwether, Spec(), N),
    Variant("EV67", "next close", bellwether, M.NEXT, N),
    Variant("EV67", "industry ETFs only", partial(bellwether, small=True), Spec(), N),
    Variant("EV67", "the other members", partial(bellwether, basket=True), Spec(), N),
]  # fmt: skip
