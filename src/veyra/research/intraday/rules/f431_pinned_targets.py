"""F431 (round 6; UD-01, UD-02): the holders of a cash target sell, whatever the hour, to a few merger funds.

**UD-01, the lone dip.** Story: a holder has his premium and pays for leaving; the value is signed, so a dip of a single
target is no news about the business. Rule: pinned cash targets (``_filings6``: known the evening before) with a
ten-day volatility under 0.30%. From 10:30 to 15:25 every five minutes, if the last price is above it: a buy limit
12 bp below the session's VWAP, rounded down to the cent, good for five minutes; only while the other pinned
targets stand on average over -4 bp since the open (at least five) and without a story or 8-K since the last close. One
fill a name a day, **only where a minute trades a full cent through the limit**; sold in the closing auction; no hedge
(the group's beta is 0.08). Broken deals are in: the day a target breaks belongs to the list. The first critic's
repair is taken: at 0.30-0.50% a 12 bp dip is an opinion on the deal, so those targets are a row of their own with a
bid at half a daily deviation. The start at 10:30 follows the second critic: before it the VWAP is still the opening.

Controls: the same bid in calm stocks without a deal (same volatility limit, their own group as the book), and the
same bid while the whole book is down. Forecast: 4.5 at a cost of 1.5, about 600 fills a year. Killed if under 3 with broken deals in, or
less than 2 above the calm stocks.

**UD-02, deal morning.** Story: on the first day nearly every holder's work is done at once, and a few funds who haven't read
the agreement take it. Rule: opened 10% up over $5, range of 10:00-10:30 under 0.60%, no target before; bought at the
10:30 market (no quotes by minute, so no midpoint bid), sold in the closing auction of the third session, no hedge.
Controls: the same names 20 sessions later over three sessions (the drift every target has), and gaps of 10% with a
range over 3% (no deal). Forecast: 10-12 at a cost of 3.7, 33 a year. Killed if the median, or the mean without the best days, is
under 5 bp above the drift.

2012-2017, UD-01: dead. -1.4 (t -1.4) at 1.5, below the calm stocks (2.1) and the same as with the book down (-1.4); 8, 20 bp
and the wilder targets -1.2 to 0.2. Even without the six days under -150 bp it earns 0.9 a fill. No repair.
2012-2017, UD-02: 27.2 (t 2.4), median 11.5, 10.1 without the six best days, against a drift of 5.6, median 1.8. Same
close 17.2 (t 4.6), six years of six, 12.1 without the six best days. Its own drift control was added after that had been
seen: -0.4. The gaps with a wide range earned 38.1 (t 1.2), which is noise and separates nothing. 158 of the 189
mornings are in no cell of EV105 and earn the same (18.3). The model charges 13.4, because it knows only the stock before
the deal; ten such mornings in the quote sample had a spread of 4.2, which makes 3.7. Eleven variants priced in the first
round and one after it.

Bar for 2018-2021, set after 2012-2017 had been seen. The deciding line is now the same close, since three sessions of 120
mornings can't be told from noise: at least 8 gross and at least 6 above the same names 20 sessions later. The third
close: median at least 5 above its drift. UD-01 has no bar."""

import numpy as np

from . import Spec, Variant, partial, ratio
from . import _filings6 as F  # noqa: F401 - adds pin6, age6 and deal6 to ``Data``

START, STOP, STEP = 60, 355, 5


def bids(D, bp=12.0, lo=0.0, hi=0.003, half=False, calm=False, lone=True):
    pin, ref = D.pre["pin6"], D.pre["ref"]
    if calm:
        pin = np.where(D.pre["deal6"] | np.isfinite(pin), np.nan, D.trailing("ret", 10, "std", 8))
    with np.errstate(invalid="ignore"):
        base = D.top(2000) & (ref > 5) & ~D.early[:, None]
        book, on = base & (pin < 0.005 if not calm else pin < hi), base & (pin >= lo) & (pin < hi)
    d, j = np.nonzero(on)
    if not d.size:
        return D.frame(d, j, 0, np.ones(0), limit=np.zeros(0), expire=np.zeros(0, np.int64))
    away = np.maximum(bp / 1e4, 0.5 * pin[d, j] if half else 0.0)
    v, p = (np.asarray(x[d, :, j], np.float64) for x in (D.b.volume, D.b.vwap))
    vw = ratio(
        np.cumsum(np.nan_to_num(v * p), axis=1), np.cumsum(np.where(np.isfinite(p), v, 0), axis=1)
    )
    ts = np.arange(START, STOP + 1, STEP)
    lim, live = np.zeros((d.size, ts.size)), np.zeros((d.size, ts.size), bool)
    for i, t in enumerate(ts):
        r = np.where(book, np.clip(D.ret(0, t), -0.015, 0.015), np.nan)
        n, s = np.isfinite(r).sum(axis=1), np.nansum(r, axis=1)
        mine = r[d, j]
        have = np.isfinite(mine)
        others = ratio(s[d] - np.nan_to_num(mine), n[d] - have)
        lim[:, i] = np.floor(vw[:, t // 5 - 1] * (1 - away) * 100 + 1e-6) / 100
        with np.errstate(invalid="ignore"):
            live[:, i] = (
                (n[d] - have >= 5) & ((others > -4e-4) == lone) & (D.price(t)[d, j] > lim[:, i])
            )
        live[:, i] &= D.news_count(d, j, None, t) == 0
    if D.testing:  # every order; fills are the future
        r, i = np.nonzero(live)
        return D.frame(d[r], j[r], ts[i], np.ones(r.size), limit=lim[r, i], expire=ts[i] + STEP)
    low = np.asarray(D.m.low[d, j], np.float64)
    hit = np.full(d.size, 999)
    order = np.zeros(d.size, np.int64)
    for i, t in enumerate(ts):  # the first minute of any order that trades a cent through it
        m = low[:, t + 1 : t + STEP + 1]
        with np.errstate(invalid="ignore"):
            thru = live[:, [i]] & (m <= lim[:, [i]] - 0.01 + 1e-4)
        k = thru.any(axis=1) & (hit == 999)
        hit[k], order[k] = t + 1 + thru[k].argmax(axis=1), i
    r = np.flatnonzero(hit < 999)
    o = order[r]
    return D.frame(d[r], j[r], ts[o], np.ones(r.size), limit=lim[r, o], expire=hit[r])


def morning(D, lo=0.0, hi=0.006, story=False):
    """Quiet after a gap: decided at 10:30."""
    op = D.opening("open", 60)
    rg = np.nanmax(np.asarray(D.b.high[:, 6:12], np.float64), axis=1)
    rg = ratio(rg, np.nanmin(np.asarray(D.b.low[:, 6:12], np.float64), axis=1)) - 1
    with np.errstate(invalid="ignore"):
        on = D.top(2000) & (op / D.pre["pc"] - 1 >= 0.10) & (op > 5) & (rg >= lo) & (rg < hi)
    d, j = np.nonzero(on & ~D.pre["deal6"])
    if story:
        k = D.news_count(d, j, None, 60) > 0
        d, j = d[k], j[k]
    return D.frame(d, j, 60, np.ones(d.size))


def later(D, age=20):
    d, j = np.nonzero((D.pre["age6"] == age) & D.top(2000))
    return D.frame(d, j, 60, np.ones(d.size))


REST = Spec(entry="limit", hedge=None)
THIRD = Spec(days=2, width=5, hedge=None)
VARIANTS = [
    Variant("UD-01", "main: 12 bp under the VWAP, volatility under 0.3%", bids, REST),
    Variant("UD-01", "control: calm stocks without a deal", partial(bids, calm=True), REST),
    Variant("UD-01", "control: while the whole book is down", partial(bids, lone=False), REST),
    Variant("UD-01", "8 bp", partial(bids, bp=8.0), REST),
    Variant("UD-01", "20 bp", partial(bids, bp=20.0), REST),
    Variant("UD-01", "volatility 0.3-0.5%, half a deviation", partial(bids, lo=0.003, hi=0.005, half=True), REST),
    Variant("UD-02", "main: quiet deal morning, third close", morning, THIRD),
    Variant("UD-02", "control: the same names 20 sessions later", later, THIRD),
    Variant("UD-02", "control: gap with a range over 3%", partial(morning, lo=0.03, hi=9.0), THIRD),
    Variant("UD-02", "same close", morning, Spec(width=5, hedge=None)),
    Variant("UD-02", "control: 20 sessions later, same close", later, Spec(width=5, hedge=None)),
    Variant("UD-02", "range under 1% and a story", partial(morning, hi=0.01, story=True), THIRD),
]  # fmt: skip
U = "UD-01 main: 12 bp under the VWAP, volatility under 0.3%"
DIFFS = [
    (U, "UD-01 control: calm stocks without a deal"),
    (U, "UD-01 control: while the whole book is down"),
    (
        "UD-02 main: quiet deal morning, third close",
        "UD-02 control: the same names 20 sessions later",
    ),
    ("UD-02 main: quiet deal morning, third close", "UD-02 control: gap with a range over 3%"),
    ("UD-02 same close", "UD-02 control: 20 sessions later, same close"),
]
