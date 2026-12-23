"""F456 (round 6, family "locks", last batch): eight older trades, only where they live.

``docs/alpha_research/intraday6/where_it_lives.md`` asks whether slow traits of the names say, for many independent theses at
once, where a trade earns. Ten traits, 61 theses that hardly overlap, two halves drawn by lot. On 2012-2017 one pattern is
left that costs don't eat: trades on the name's own news, entered in an auction, earn more in the smallest third of the
2,000 names by dollar volume (gross 15 bp more than in the largest third, t 5.9; found in one half, seen in the other, on
longs and on shorts, also per unit of volatility). Retail share is NOT such a common trait: it fails the first half, and peers
lean the other way. It stands here for CF11b and NE68 only, the trades it was found with (F453).

**Story.** Fewer readers and no market maker with a news desk: after an item of its own a small stock needs the session, or
several, to get where a large one opens. Nobody large can pick this up, because the auction is often under
$250,000. That is also its price: at $25,000 a trade only 15 to 60% is filled in the small third.

**Rule.** Six trades as they stand in their modules, in names of the lowest third by ADV of the session's 2,000 (``small``):
EV111 insiders' purchases filed overnight, 3 sessions; EV39 overnight guidance, to the next close; NE49 stories over 5% of
sales; NE18 results with something attached; LK14 releases that read alike; EV122 rating changes (ranks 1-2000). One of a kind of
news each, the main auction version, none with weights fitted on 2012-2017 (so not NE37 and NE65). CF11b (down 3% with news) and
NE68 (down 8%), sold, in the top third by retail share of the 20 sessions before. **Control:** the same trade in the
complement, the other two thirds; names without a known share are in neither.

**Forecast.** No blind one: for seven of them the thirds of 2012-2017 had been read from the trade store. Small against the rest: EV111 96
against 45, EV39 117 against 22, NE49 63 against 24, NE18 64 against 13, LK14 14 against 7, EV122 75 against 8; retail: CF11b 94
against 18. NE68 hadn't been cut: 110 against 45. **Dead** where the restricted trade is not 10 above its complement
or the pooled difference of the six has t under 2.5.

**2012-2017, per dollar, gross** (cost 4 to 6; "fill": part of $25,000 the auction takes at 10%):

    trade                     restricted  t    fill   complement  fill   difference  t
    EV111 insiders                96     5.3   0.35       44      0.82       52     2.8
    EV39  guidance               117     3.5   0.54       23      0.93       95     2.7
    NE49  over 5% of sales        63     2.3   0.29       24      0.79       39     1.4
    NE18  results with extras     64     2.7   0.34       14      0.84       49     2.0
    LK14  releases alike          14     4.4   0.15        6      0.65        7     2.3   dead: under 10
    EV122 rating changes          78     6.8   0.61        8      0.98       71     6.1
    CF11b 3% down, retail         94     5.1   0.83       18      0.87       77     3.4
    NE68  8% down, retail        117     4.6   0.88       40      0.90       77     2.6

Pooled over the news trades (weights 1 / (se^2 + 10^2), errors by session): six 36 (t 7.4), five without LK14 61 (t 7.0), net the same. The trades hardly share
an event (at most 11%); CF11b and NE68 share a third. These t are too kind: all six were picked after their thirds had been seen. The study's
own figure for the pattern, over all news theses without fitted weights, is 11 between the outer thirds (t 4.0). In 2017 the difference is negative for EV39, NE49
and CF11b. LK14 stays in ``PRICED`` only.

**What it is worth.** Per dollar, not in dollars. At $25,000 EV111, NE49 and LK14 earn the same per trade in both parts (EV111 $78 and $79),
because the small ones fill a third. EV39 ($153 against $42), NE18 ($49, $20) and EV122 ($113, $9) earn more. The complement of all six still pays its cost: this is a
reason to give small names the first claim on the capital, not to drop the others. The model charges an auction 1 bp whatever its size, which is surely too little here.

**Bars for 2018-2021** (written on 2026-12-23, after 2012-2017 had been seen, before any look at a trade of the later years by this agent, who has only met a pooled
2012-2021 figure of CF11b in its own module). The unrestricted trades were first seen on
2012-2021, so their level is no fresh evidence; only the DIFFS are the question. Small names: the five differences pooled at least 20 (a third of what was seen) with t 2,
four of five above 0. Retail: CF11b and NE68 pooled at least 30 with t 2, both above 0. Retail marks of many small names are missing up to
September 2018, so its first year is thin. Under the bar the restriction goes; the trades stay what they were."""

import numpy as np

from . import Variant, partial, sector
from . import f124_guidance as GUIDE
from . import f138_insider_buys as BUYS
from . import f142_rating_changes as RATES
from . import f204_opened_there as DOWN
from . import f211_named as NAMED
from . import f216_gap_down as NEWS
from . import f226_attached as EXTRA
from . import f226_dollars as USD
from ._levels import pct_rank
from .f77_retail_theme import retail_share

THIRD = 1 / 3


def small(D):
    """(D, N) +1 in the lowest third by dollar volume of the 2,000, 0 in the others, NaN outside."""
    r = pct_rank(np.where(D.top(2000), D.pre["adv"], np.nan))
    return np.where(np.isfinite(r), r <= THIRD, np.nan)


def retail(D):
    """(D, N) +1 in the top third by retail share of 20 sessions, 0 in the others, NaN where marks can't be trusted."""
    r = pct_rank(np.where(D.top(2000) & D.retail_ok, retail_share(D), np.nan))
    return np.where(np.isfinite(r), r > 1 - THIRD, np.nan)


def only(D, fn, where, inside=1):
    """The trades of ``fn`` in the names where ``where`` is ``inside``."""
    x = fn(D)
    if not x.height:
        return x
    d = np.searchsorted(D.dates, x["session"].to_numpy().astype(D.dates.dtype))
    pos = {s: i for i, s in enumerate(D.ids)}
    j = np.array([pos[s] for s in x["security_id"].to_list()])
    return x.filter(where(D)[d, j] == inside)


def _get(mod, thesis, name):
    """A variant as it stands in its own module."""
    return next(v for v in mod.VARIANTS if (v.thesis, v.name) == (thesis, name))


NEW = [  # (source variant, its short name here)
    (
        _get(BUYS, "EV111", "main: filed overnight, open, 3 sessions"),
        "insiders' purchases, 3 sessions",
    ),
    (_get(GUIDE, "EV39", "overnight, open to next close"), "guidance, next close"),
    (
        _get(USD, "NE49", "overnight, over 5% of sales, small gap, repeated, open to close"),
        "over 5% of sales, close",
    ),
    (
        _get(EXTRA, "NE18", "main: good extras long, bad extras short, next close"),
        "results with extras, next close",
    ),
    (_get(NAMED, "LK14", "main: releases that read alike, open to close"), "releases alike, close"),
    (
        Variant("EV122", "ranks 1-2000", sector(partial(RATES.change, top=2000)), RATES.MOO),
        "rating changes, close",
    ),
]
SOLD = [
    (
        _get(NEWS, "CF11b", "main: down over 3% with a filing or story, short open to close"),
        "3% down with news, close",
    ),
    (Variant("NE68", "8% down", DOWN.V(), DOWN.OC), "8% down with news, close"),
]


def pair(v, name, where, inside, rest):
    """The trade ``v`` where ``where`` holds, and its complement."""
    return [
        Variant(
            v.thesis,
            f"{a}: {name}",
            partial(only, fn=v.fn, where=where, inside=i),
            v.spec,
            minutes=v.minutes,
        )
        for a, i in ((inside, 1), (rest, 0))
    ]


PRICED = [
    x for v, n in NEW for x in pair(v, n, small, "small third", "control, the larger two thirds")
]
PRICED += [
    x for v, n in SOLD for x in pair(v, n, retail, "high retail", "control, the lower two thirds")
]
VARIANTS = [v for v in PRICED if v.thesis != "LK14"]
DIFFS = [
    tuple(f"{v.thesis} {v.name}" for v in VARIANTS[i : i + 2]) for i in range(0, len(VARIANTS), 2)
]
