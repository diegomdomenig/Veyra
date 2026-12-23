"""F447 (round 6; RG-01, AF-09): limit-on-close orders on both sides, where the state of the index or a certain auction says who fills them.

All orders: decided at 15:40, a buy 1.5 normal print gaps (15:40 price to auction, 60 sessions) under the 15:40 price and a sell above it, no story
or 8-K since 15:00, out in the next opening auction. SPY (ranks 1-1000) or IWM (beyond) at beta 1 on the net of the fills, at the fund's close.
The older numbers of CF38 and FL12 left the night unhedged until the open (``loc_hedge``), so the yardstick is priced again here.

RG-01, rest only when the index stands still. Story: a limit is reached because somebody must trade this stock, or because the whole market
  travels through it. The first pays us overnight, the second doesn't. Rule: CF38's everyday arm (expected auction under 1.1 of normal,
  ranks 1-2000), only if |M| <= 0.3, M = SPY since the open at 15:40 over its daily deviation. Controls: the bands 0.3-1 and beyond 1; the night
  list at market (it *chooses*) in the still band and outside it: if it shows the same hill, calm nights are simply kinder.
  Truth critic: the story is about the tape while the order rests, and M is what happened before. So one arm by the last half hour's speed:
  |SPY 15:10-15:40| under half its usual deviation, against over one. Practice critic: the full list needs $57 million of resting orders, so one arm
  a broker would take: ranks 1-1000, still band, one order a name on the side of the night score, its 40 highest and 40 lowest.
  Forecast 5 at 3.6 (6.3 was seen), other bands 2-3. Dead if still is under 4.5, or not above both bands, or the night list shows the same hill.

AF-09, both sides where the volume is certain. (b), three swollen evenings running, is dropped: its nearest cell lost 88.6. Ranks 1-1000.
  (a) The largest index-fund house's provider changes its indices over five closes since September 2017, from the Wednesday before the quarterly expiry
  to the next Tuesday. Main: on days 4 and 5 (day 3 is the expiry, which CF38 has) names whose auctions on days 1 and 2 were both over 1.6 times
  normal, relative to the session's median name. Controls: the other names on those two days; the swollen names on the same days after the
  next ordinary expiry. 2012-2017 holds two windows only (counted: 42 fills on 4 days), so it is not priced there; 2018-2021 judges it.
  (c) Russell and quarterly expiry, names whose own auctions were over 1.6 times normal, relative, at both of the last two such dates; control: the
  other names of the same dates.
  Forecast (a) 6-8 at 3.6, (c) 10 against 8. Dead if (a) is under 6 or not 3 above its controls in 2018-2021; (c) if not 3 above the others.

Written before any result of this module was seen (2026-12-23).

Results of 2012-2017 (after 2012-2017 had been seen). RG-01: still 6.0 (t 5.6), 0.3 to 1 away 3.7, over 1 away 0.0, the night list 5.5 against 4.9, so it is not
that calm nights are kinder. Doubt: with every session counting the same the bands make 6.3 / 2.9 / 4.2, so the zero of the last band comes from a few days with
many fills. The last half hour's speed sorts the same way, less (4.1 against 1.2). 80 orders on the side of the night score: 8.8 (t 1.8,
2.7 without the six best days), 1,819 fills: undecided. AF-09 (c): 14.7 (t 3.5) against 8.5, difference 6.2 (t 1.6), 6.2 against 5.1 without the six best days.
Bar for 2018-2021, set after 2012-2017 had been seen. RG-01: still at least 4.5, and above both other bands, and the night list's own
difference under half of that. AF-09 (a): at least 6 on days 4 and 5, and 3 above both controls; it was not priced on 2012-2017. AF-09 (c): at least 8,
and 3 above the other names. The 80 orders: at least 6, reported, not judged."""

import numpy as np

from veyra.research.intraday import r3_data as RD

from . import Spec, Variant, extremes, partial, ratio
from . import _calx as X
from . import _close6 as C
from . import _r4night as N
from .f218_expected import _class, expected, surprise

T = 370
SWELL = float(np.log(1.6))
FIVE = np.datetime64("2017-09-01")


def gap(D):
    """(D, N) a normal print gap: root mean square of 15:40 price to auction over the 60 sessions before."""
    if "_c6_gap" not in D.__dict__:
        g = ratio(D.after["close"], D.price(T)) - 1
        D.__dict__["_c6_gap"] = np.sqrt(RD._roll(g * g, 60, 20))
    return D.__dict__["_c6_gap"]


def orders(D, ok, side=None, k=1.5):
    """Orders ``k`` gaps away in the names ``ok``: both sides, or the one of the signed (D, N) ``side``."""
    p, v = D.price(T), gap(D)
    use = ok & np.isfinite(p) & (np.nan_to_num(v) > 0) & ~D.early[:, None]
    if side is not None:
        use &= side != 0
    d, j = np.nonzero(use)
    no = D.news_count(d, j, 330, T) == 0
    d, j = d[no], j[no]
    if side is None:
        s = np.repeat([1, -1], d.size)
        d, j = np.tile(d, 2), np.tile(j, 2)
    else:
        s = side[d, j].astype(int)
    return D.frame(d, j, T, s, limit=p[d, j] * (1 - s * k * v[d, j]),
                   hedge=np.where(D.pre["rank"][d, j] < 1000, "SPY", "IWM").astype(str).tolist())  # fmt: skip


def band(D, lo, hi, by="day"):
    """(D, 1) sessions with |SPY since the open| (``day``) or |SPY 15:10-15:40| (``late``) in (lo, hi] units."""
    s = D.etf["SPY"]
    m = C.market(D) if by == "day" else ratio(D.ret(340, T)[:, s], D.vol(340, T)[:, s])
    with np.errstate(invalid="ignore"):
        return ((np.abs(m) > lo) & (np.abs(m) <= hi))[:, None]


def still(D, lo=-1.0, hi=0.3, by="day"):
    """RG-01: CF38's everyday arm on the sessions of a band."""
    return orders(D, D.top(2000) & (expected(D) < np.log(1.1)) & band(D, lo, hi, by))


def chosen(D, lo=-1.0, hi=0.3):
    """The night list in the closing auction, at market, on the sessions of a band."""
    x = extremes(np.where(D.top(1500), C.night_score(D), np.nan), 0.05)
    return N.put(D, np.where(band(D, lo, hi), x, 0), T, True)


def few(D, n=40):
    """RG-01 at a broker: the ``n`` highest and lowest night scores of ranks 1-1000, still band, one order each."""
    s = np.where(D.top(1000) & (expected(D) < np.log(1.1)), C.night_score(D), np.nan)
    m = np.isfinite(s).sum(axis=1, keepdims=True)
    r = np.argsort(np.argsort(np.where(np.isfinite(s), s, np.inf), axis=1, kind="stable"), axis=1)
    x = np.where(r < n, -1, np.where((r >= m - n) & (r < m), 1, 0))
    return orders(D, band(D, -1.0, 0.3) & D.top(1000), np.where(m > 4 * n, x, 0))


def _relative(D):
    """Dates and log auction surprises less the session's median, years before included, and the first row."""
    if "_c6_rel" not in D.__dict__:
        dates, a, n0 = surprise(D)
        D.__dict__["_c6_rel"] = dates, a - np.nanmedian(a, axis=1, keepdims=True), n0
    return D.__dict__["_c6_rel"]


def five(D, swollen=True, later=False):
    """AF-09 (a): days 4 and 5 of the five-day change. ``later``: the same names after the next ordinary expiry."""
    dates, a, n0 = _relative(D)
    s = X.sessions()
    quad, opex = (s[X.flagged(f)] for f in ("quad", "opex"))
    plain = np.setdiff1d(opex, quad)
    ok = np.zeros((D.D, D.N), bool)
    for d in range(D.D):
        r = n0 + d
        for back in (1, 2):
            e = dates[r - back]
            if later:
                q = quad[quad < e]
                if (
                    e not in plain
                    or not q.size
                    or np.count_nonzero((plain > q[-1]) & (plain <= e)) != 1
                ):
                    continue
                e = q[-1]
            if e not in quad or e < FIVE:
                continue
            i = int(np.searchsorted(dates, e))
            with np.errstate(invalid="ignore"):
                hot = (a[i - 2] > SWELL) & (a[i - 1] > SWELL)
                known = np.isfinite(a[i - 2]) & np.isfinite(a[i - 1])
            ok[d] = hot if swollen else known & ~hot
    return orders(D, ok & D.top(1000))


def again(D, swollen=True):
    """AF-09 (c): Russell and quarterly expiry, names that swelled at both of the last two such dates, or the others."""
    dates, a, n0 = _relative(D)
    c = _class(dates)
    big = np.flatnonzero((c == 1) | (c == 2))
    ok = np.zeros((D.D, D.N), bool)
    for r in big[big >= n0]:
        q = big[big < r][-2:]
        if q.size == 2:
            with np.errstate(invalid="ignore"):
                hot = (a[q] > SWELL).all(axis=0)
            ok[r - n0] = hot if swollen else np.isfinite(a[q]).all(axis=0) & ~hot
    return orders(D, ok & D.top(1000))


LOC = Spec(entry="loc", exit="open", days=1)
VARIANTS = [
    Variant("RG-01", "main: index still, both sides", still, LOC),
    Variant("RG-01", "control: index 0.3 to 1 away", partial(still, lo=0.3, hi=1.0), LOC),
    Variant("RG-01", "control: index over 1 away", partial(still, lo=1.0, hi=99.0), LOC),
    Variant("RG-01", "control: the night list at market, still", chosen, N.NO),
    Variant("RG-01", "control: the night list at market, not still", partial(chosen, lo=0.3, hi=99.0), N.NO),
    Variant("RG-01", "the last half hour slow", partial(still, hi=0.5, by="late"), LOC),
    Variant("RG-01", "control: the last half hour fast", partial(still, lo=1.0, hi=99.0, by="late"), LOC),
    Variant("RG-01", "80 orders on the side of the night score, still", few, LOC),
    Variant("AF-09", "main: days 4 and 5 of the five, swollen on 1 and 2", five, LOC),
    Variant("AF-09", "control: the other names on days 4 and 5", partial(five, swollen=False), LOC),
    Variant("AF-09", "control: the swollen names a month later", partial(five, later=True), LOC),
    Variant("AF-09", "Russell and quarterly expiry, swollen twice before", again, LOC),
    Variant("AF-09", "control: Russell and quarterly expiry, the others", partial(again, swollen=False), LOC),
]  # fmt: skip

DIFFS = [
    ("RG-01 main: index still, both sides", "RG-01 control: index 0.3 to 1 away"),
    ("RG-01 main: index still, both sides", "RG-01 control: index over 1 away"),
    ("RG-01 control: the night list at market, still", "RG-01 control: the night list at market, not still"),
    ("RG-01 the last half hour slow", "RG-01 control: the last half hour fast"),
    ("AF-09 main: days 4 and 5 of the five, swollen on 1 and 2", "AF-09 control: the other names on days 4 and 5"),
    ("AF-09 main: days 4 and 5 of the five, swollen on 1 and 2", "AF-09 control: the swollen names a month later"),
    ("AF-09 Russell and quarterly expiry, swollen twice before", "AF-09 control: Russell and quarterly expiry, the others"),
]  # fmt: skip
