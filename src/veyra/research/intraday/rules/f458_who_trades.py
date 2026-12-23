"""F458 (round 6, second wave): gaps, and who trades the name. Four questions around F453.

**These ideas come out of 2012-2017 numbers** (F453: the five deepest gaps, sold, make 36.0, by retail share -2.3 / 11.1 / 67.6;
places 11-20 make 2; EV21: gaps up without news, sold, 1 / 11 / 32 by crowd). The same years can refute them, not confirm them.
All forecasts and kill lines were written before anything here was priced. Common to all: 09:25, ranks 1-1500, over $5, no early close, not
on the threshold list, opening to closing auction, own industry fund. No borrow fee is known before 2018.

**1. ST-02, nobody to catch it.** Why do deep gaps go on falling only in names with much retail trading? *Marks,* each as a place inside
its size group: retail share; few 13F holders; a small share held by them; turnover; and borrow: fails to deliver over shares and the short
share of off-exchange volume (apart, and their mean). *Test:* the twenty deepest gaps of 2% or more, only trades that have all marks and
trusted retail marks; thirds by last year's cuts of the same trades (2012 by its own, reported apart); each mark's top less bottom third inside
each third of every other mark, the three cells alike. A mark *wins* if that difference is at least 12 with t 2 against every other mark
and above 0 in 2012-2014 and in 2015-2017. Confirmation on the five deepest: at least 25. If borrow wins it is a fee and not a trade. If none
wins, the retail share stays a filter without a story. *Mirror:* the twenty largest gaps up, bought, by the same marks.
*Forecast:* top less bottom alone: retail 35, turnover 25, borrow 20, few holders 15, small share 10; inside the others retail keeps 25,
borrow 8, turnover 12, holders 3. Retail wins and nothing new can be traded.

**2. NI-01, the first ten minutes name the buyer.** *Knife catchers* (the public buys the fall and is the last buyer) against *margin* (private owners must
sell, over early). The twenty deepest gaps with at least 15 retail trades in 09:30-09:40, sold at the market 09:41-09:43 if not locked, out in the
closing auction. Thirds of the net retail flow of those minutes (last year's cuts); top class third the main one, bottom class third and the flow of everybody
else as controls; places 1-10 and 11-20 apart. *Forecast* top class 14 at 10.5, bought less sold 4. *Dead* if bought less sold is under 10
in the top class, or if the bottom class or the other flow slopes as much (then it is one large seller); the traded third must be above its cost.

**3. CR-04 (a), the busy morning without a reason.** Gap up over 1.5 normal nights and 2%, over 3% of a normal day's dollars traded by 09:25, nothing of its own
since the last close, no takeover story in 20 sessions and no pinned price, not up 8% yesterday: sold. Main: top class third. *Controls:* the
same gap and class with under 0.3% traded; the bottom class third at the same volume. *Also:* middle class; 0.3-3%; the gap down, bought;
a column for names in an article on several stocks. *Forecast* 25 at 5, 220 a year. *Dead* if under 15 (10 of it is taken as borrow), or
not 12 above the silent cell and 12 above the bottom class.

**4. BL-03, the company at the counter.** Names in the 90 days after a prospectus for sales at the market, sold on every one of those sessions, no gap needed; against
the 90 days before (no such filing in the year before it), matched on the 60-day return. The control reads the future filing on purpose: it can't
be traded. *Forecast* after 4, before 2, difference 2 at a cost of 5. *Dead* if after less before is under 6; errors by session and by name.
The table of growers is only run if this passes.

**After 2012-2017 had been seen** (18 variants, no repair; five of them only price, on their own, thirds already read from the tables).

*ST-02: the retail share wins, by every line.* Twenty deepest, 15,455 trades with all marks (13% lack a market value): top less bottom third 64.1
(t 6.8), and 60 to 67 (t 6 and more) inside the thirds of every other mark; 76 to 87 in 2012-2014, 44 to 53 in 2015-2017; on the five deepest
64 to 82. Inside the thirds of the retail share nothing else is left: few holders -9.9, small share 2.1, turnover -4.0, fails 8.5 (t 0.9), short
share -5.2, fails and short share together 3.4. So by what was public it isn't a fee; both borrow marks are weak stand-ins,
and on the five deepest fails keep 29 (t 1.7). Gaps up, bought: no slope (-2.1). Still no cause, only a mark that no rival explains.
*Trade:* names in the top 15% by retail share within their size group, all twenty places: 49.9 (t 6.8) at 5.4, 5,968 trades. Places 6 to 20, which F453
doesn't hold: 30.9 (t 4.2) at 5.4, other names there -3.3. With an item of its own 69.5, without 9.8 (seen after): much of it is CF11b again. Low and
middle third by fails 56 and 54, top third 23. Worst day -14.8% on average over its names.

*NI-01: passes its lines, weakly.* Top class: sold / middle / bought 7.8 / 20.7 / 22.3; bought less sold 14.4 (t 1.6), 28 in places 1-10, -5 in 11-20, 8
in 2015-2017. Bottom class -10.2, everybody else's flow -11.5: not one large seller. On its own the bought third makes 22.1 (t 3.3) at 14.9, the sold one 6.4.
The same class sold in the auction pays a third of that cost. The public was a net buyer in 52% of the cases.

*CR-04: dead.* 30.9 (t 1.5, 408 trades, 10.6 without the six best days), 26 above the silent cell, but the bottom class makes 83.0 (81 trades) and the middle one
59.2: volume without a reason may matter, the crowd doesn't. All classes together 43.5 (t 2.8), 29.0 without the six best days: an observation.

*BL-03: dead.* After 2.5 (t 0.9) at 4.9, before -4.6; matched 7.4 (t 1.7), but 5.9 in the 78 names that are in both, under the line of 6. The
difference comes from the days before, which are chosen by a filing that follows a rise. Growers not run.

**Bar for 2018-2021, set after 2012-2017 had been seen.** *ST-02,* places 6 to 20, household names: at least 18 gross with t 2, and 15 above the other names;
all twenty places: at least 25. From 2018 the borrow rate must be charged, and the trade must still pay. *NI-01:* bought less sold at least 10, and
the bought third above its cost; else the first ten minutes say nothing.
"""

import numpy as np

from . import Spec, Variant, partial, sides
from . import _events as E
from . import _gaps6b as G
from . import _open6 as O
from ._jumps6 import gap, rose
from .f407_jumps_sold import own_fund
from .f453_deepest_gaps import NONE, able, kinds, picked

MOO = Spec(entry="moo")
# upper cuts of the thirds in the single years: 0.83 to 0.87, and 0.09 to 0.17
HOUSEHOLD, NET = 0.85, 0.12


def fund(D, fn):
    return own_fund(D, fn(D))


def beside(D, ok, g):
    r = np.where(ok, -np.abs(np.nan_to_num(g)), np.inf)
    place = np.argsort(np.argsort(r, axis=1, kind="stable"), axis=1) + 1
    return {"gap": g, "place": place, "what": kinds(D), "crowd": G.crowd(D), **G.marks(D)}


def deepest(D, n=20, up=False, after=0, retail=None):
    """F453's trade with ST-02's marks beside it. ``after``: without the first places; ``retail``: only names at or over
    ``HOUSEHOLD`` (True) or under it (False), or of either kind (None)."""
    ok, g, x = picked(D, n, up, True)
    if after:
        x = x & ~picked(D, after, up, True)[2]
    if retail is not None:
        m = G.marks(D)["m_retail"]
        with np.errstate(invalid="ignore"):
            x = x & ((m >= HOUSEHOLD) if retail else (m < HOUSEHOLD))
    return sides(D, np.where(x, 1 if up else -1, 0), -5, **beside(D, ok, g))


def ten_minutes(D, who=2, bought=None):
    """At 09:40: F453's twenty deepest of class third ``who`` with 15 retail trades or more so far, sold. ``bought``: only
    those the public bought on balance (net flow over ``NET``), or sold (under its negative)."""
    ok, g, x = picked(D, 20, False, True)
    f = G.first_ten(D)
    x = x & G.third(G.crowd(D), who) & (f["prints"] >= 15) & np.isfinite(f["flow"])
    if bought is not None:
        with np.errstate(invalid="ignore"):
            x = x & ((f["flow"] >= NET) if bought else (f["flow"] <= -NET))
    return sides(D, np.where(x, -1, 0), 10, **f, **beside(D, ok, g))


def busy(D, who=2, lo=0.03, hi=np.inf, up=True):
    """At 09:25: gaps without anything of the name's own, ``lo`` to ``hi`` of a normal day traded, class third ``who``: against
    the gap."""
    g, z, v = gap(D), E.gap_seen(D)[1], O.morning_share(D)
    s = 1 if up else -1
    with np.errstate(invalid="ignore"):
        ok = able(D) & (s * g >= 0.02) & (s * z >= 1.5) & (v >= lo) & (v < hi)
        ok &= ~(s * rose(D) >= 0.08)
    ok &= (kinds(D) == NONE) & ~G.takeover(D) & G.third(G.crowd(D), who)
    article = np.zeros((D.D, D.N), int)
    d, j = np.nonzero(ok)
    article[d, j] = D.news_count(d, j, None, -5) > 0
    article |= E.mask(D, D.events("list").filter(E.pl.col("t") <= -5))
    return sides(D, np.where(ok, -s, 0), -5, traded=v, article=article, **beside(D, ok, g))


def counter(D, after=True):
    """At 09:25: names with a programme filed in the last 90 days, sold; or that will file one in the next 90."""
    since, first, ahead = G.programme(D)
    x = since if after else ahead
    r60 = D.trailing("ret", 60, "sum")
    return sides(D, np.where(able(D) & np.isfinite(x), -1, 0), -5, days=x, fresh=first, r60=r60, gap=gap(D),
                 what=kinds(D), crowd=G.crowd(D))  # fmt: skip


def V(thesis, name, fn, spec=MOO, **kw):
    return Variant(thesis, name, partial(fund, fn=partial(fn, **kw)), spec)


TEN = Spec(delay=1)
PRICED = [
    V("ST-02", "the twenty deepest gaps, sold", deepest, n=20),
    V("ST-02", "the five deepest gaps, sold", deepest, n=5),
    V("ST-02", "mirror: the twenty largest gaps up, bought", deepest, n=20, up=True),
    V("NI-01", "main: top class third, sold at 09:41", ten_minutes, TEN, who=2),
    V("NI-01", "control: bottom class third", ten_minutes, TEN, who=0),
    V("CR-04", "main: busy gap up without a reason, top class", busy),
    V("CR-04", "control: silent, top class", busy, lo=0.0, hi=0.003),
    V("CR-04", "control: busy, bottom class", busy, who=0),
    V("CR-04", "busy, middle class", busy, who=1),
    V("CR-04", "0.3 to 3% traded, top class", busy, lo=0.003, hi=0.03),
    V("CR-04", "busy gap down, top class, bought", busy, up=False),
    V("BL-03", "main: 90 days after a programme is filed", counter),
    V("BL-03", "control: the 90 days before", counter, after=False),
    # priced on their own after the tables, for their costs
    V("ST-02", "trade: twenty deepest gaps, household names", deepest, n=20, retail=True),
    V("ST-02", "trade: places 6 to 20, household names", deepest, n=20, after=5, retail=True),
    V("ST-02", "control: places 6 to 20, other names", deepest, n=20, after=5, retail=False),
    V("NI-01", "trade: top class, bought by the public", ten_minutes, TEN, who=2, bought=True),
    V("NI-01", "control: top class, sold by the public", ten_minutes, TEN, who=2, bought=False),
]
# only these go on to 2018-2021
VARIANTS = [
    v
    for v in PRICED
    if v.name.startswith("trade: ")
    or v.name in ("control: places 6 to 20, other names", "control: top class, sold by the public")
]
DIFFS = [
    ("ST-02 trade: places 6 to 20, household names", "ST-02 control: places 6 to 20, other names"),
    (
        "NI-01 trade: top class, bought by the public",
        "NI-01 control: top class, sold by the public",
    ),
    ("NI-01 main: top class third, sold at 09:41", "NI-01 control: bottom class third"),
    ("CR-04 main: busy gap up without a reason, top class", "CR-04 control: silent, top class"),
    ("CR-04 main: busy gap up without a reason, top class", "CR-04 control: busy, bottom class"),
    ("BL-03 main: 90 days after a programme is filed", "BL-03 control: the 90 days before"),
]
