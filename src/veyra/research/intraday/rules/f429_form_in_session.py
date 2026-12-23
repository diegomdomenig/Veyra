"""F429 (round 6; NW-01, with EV110 as the yardstick): an insider purchase filed during the session, in names where the
trade can pay its cost.

Story: machines read the form in the minute it appears and trade small sums; those who need more follow for an hour or
two. The other side are working sell orders and market makers who don't look at forms.

Rule: a Form 4 with purchases of $50,000 or more by an officer or director (``_filings6``: amendments, plans, late
forms, off-market prices left out), accepted between 09:34 and 15:29; bought at the market one minute after
acceptance (three-minute VWAP), ranks 1-1000, first form of the name that day, sector hedge, sold in the closing
auction. Both critics prefer the auction to the 60 minutes of the thesis: the second spread buys nothing.
13Ds stand apart (few). ``burst`` (volume of the last two minutes over the hour before) and ``push`` (bp against
SPY in the last three minutes) are carried along for splits, not gates.

Control: the same bursts without a form: names that had a purchase 11 to 60 sessions ago, no news and no form
today, volume of two minutes at least 8 times the hour before, price 15-100 bp up in three minutes, first of the
day. If those go on as well, the form says nothing.

Forecast: main 16 gross at a cost of 6, 180 a year; control under 5. Killed if the main variant is under 10 gross or
less than 6 above the control.

2012-2017: main 21.0 (t 5.5) at 8.6, six years of six; control 3.3; 60 minutes 17.7 at 11.7; ranks 1-500 12.1, 501-1000
34.0. Forms nobody had read when we decided (``burst`` under 3) earned 1.5, those over 15 49.8. The gate of 3 is the
thesis's own rule; it was added as a variant after that split had been seen: 26.0 at 8.8. 13Ds: 66 trades, nothing without
the six best days. Seven variants priced.

Bar for 2018-2021, set after 2012-2017 had been seen: main at least 10 gross, at least 6 above the control, and
positive without its six best days. The gate counts as better only if it beats the main variant there as well."""

import numpy as np
import polars as pl

from . import Spec, Variant, hold, partial, sector
from . import _events as E
from . import _filings6 as F  # noqa: F401 - adds buy6 to ``Data``


def tape(D, d, j):
    """Minute prices carried forward, the same of SPY, and running volume, of rows (d, j)."""

    def fill(x):
        i = np.maximum.accumulate(np.where(np.isfinite(x), np.arange(390), 0), axis=1)
        return np.take_along_axis(x, i, axis=1)

    px = fill(np.asarray(D.m.px[d, j], np.float64))
    spy = fill(np.asarray(D.m.px[d, np.full(len(d), D.etf["SPY"])], np.float64))
    v = np.nan_to_num(np.asarray(D.m.volume[d, j], np.float64))
    return px, spy, np.hstack([np.zeros((len(d), 1)), np.cumsum(v, axis=1)])


def burst(px, spy, cv, t, back: int = 60, least: int = 25):
    """(burst, push) at minute ``t`` (one per row), from minutes before it. NaN: too early to say."""
    i, t = np.arange(len(t)), np.asarray(t)
    a = np.maximum(t - 3 - back, 0)
    n = t - 3 - a
    ok = n >= least
    q = np.maximum(t, 4)
    with np.errstate(all="ignore"):
        b = (cv[i, q] - cv[i, q - 2]) / 2 / ((cv[i, np.maximum(q - 3, 0)] - cv[i, a]) / n)
        p = (px[i, q - 1] / px[i, q - 4] - spy[i, q - 1] / spy[i, q - 4]) * 1e4
    return np.where(ok, b, np.nan), np.where(ok, p, np.nan)


def filed(D, kind="buy6", top=1000, lo=0, read=None):
    e = E.once(D.events(kind).filter(pl.col("t").is_between(5, 360)))
    d, j, t = E.cols(e, "d", "j", "t")
    k = E.member(D, d, j, top, lo)
    d, j, t = d[k], j[k], t[k]
    b, p = (
        np.nan_to_num(x, nan=y)
        for x, y in zip(burst(*tape(D, d, j), t), (-1.0, -999.0), strict=True)
    )
    k = np.ones(d.size, bool) if read is None else b >= read
    return D.frame(d[k], j[k], t[k], np.ones(k.sum()), burst=b[k], push=p[k])


def no_form(D, top=1000, least=8.0, up=(15, 100)):
    m = E.mask(D, D.events("buy6", "insider"))
    d, j = np.nonzero(E.lately(m, 60) & ~E.lately(m, 10) & D.top(top) & ~D.early[:, None])
    if not d.size:
        return D.frame(d, j, 0, np.ones(0))
    x = tape(D, d, j)
    at = np.full(d.size, 999)
    for t in range(360, 29, -1):  # backwards: the first one stays
        b, p = burst(*x, np.full(d.size, t))
        with np.errstate(invalid="ignore"):
            at = np.where((b >= least) & (p >= up[0]) & (p <= up[1]), t, at)
    k = at < 999
    d, j, at = d[k], j[k], at[k]
    kinds = ("story", "8-K", "release", "rating", "offering", "13D", "buy6", "insider")
    k = ~E.own_news(D, d, j, at, kinds)
    return D.frame(d[k], j[k], at[k], np.ones(k.sum()))


buy = sector(filed)
VARIANTS = [
    Variant("NW-01", "main: ranks 1-1000, to the close", buy, Spec(), minutes=True),
    Variant("NW-01", "control: the same burst without a form", sector(no_form), Spec(), minutes=True),
    Variant("NW-01", "60 minutes", buy, hold(60), minutes=True),
    Variant("NW-01", "bought five minutes later", buy, Spec(delay=5), minutes=True),
    Variant("NW-01", "ranks 1001-2000", sector(partial(filed, lo=1000, top=2000)), Spec(), minutes=True),
    Variant("NW-01", "read: burst of 3 or more", sector(partial(filed, read=3.0)), Spec(), minutes=True),
    Variant("NW-01", "13Ds, ranks 1-1000", sector(partial(filed, kind="13D")), Spec(), minutes=True),
]  # fmt: skip
DIFFS = [
    ("NW-01 main: ranks 1-1000, to the close", "NW-01 control: the same burst without a form"),
    ("NW-01 main: ranks 1-1000, to the close", "NW-01 60 minutes"),
]
