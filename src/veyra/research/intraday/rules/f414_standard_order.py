"""F414 (PX-15): the standard resting order, base line of the family: LL77 with the faults repaired that a good desk would repair.

**Story.** Whoever pays for immediacy pushes a liquid stock 2.5-3 deviations from the price its sector implies; we wait there.

**Rule.** Fair value at minute t: average price of the last 30 minutes x (1 + beta x (the sector fund's last price over its own average - 1)). Unit: the
normal deviation of the 30-minute residual return (LL77). Each minute from 10:00 to 15:15, ranks 1-1000: a buy 3 units below, a sell 3 units above, live in the
next minute only (``_rest6``: one minute old, post-only, through by a cent and 2 bp). Only names where one cent is less than the cost model's half-spread:
a print *through* the limit costs a coarse tick much and a fine one little. LL77's cancels: a story or 8-K on the name within the hour, 30 minutes after a 5-minute jump of SPY over 3
units. One fill per name, side and session, at most 40 open. Out: resting at the fair value of the fill, else the closing auction. Hedge: sector fund at beta.

**Controls.** Names with a coarse tick (expected worse by the tax). LL77's best row (ranks 1-200, 2.5 units, every tick) under this fill model, and the
same under the engine's own rule: their difference is what the strict fill costs.

**What was known** when this was written: LL77's own fills, cut by the fill (``_rest6``). Ranks 1-200, 2.5 units: 7.1 as the engine
fills them; 7.1 through by a cent and 2 bp; **2.6 at 1.9 (t 3.3)** when the price-eligible trades went through the limit too; ranks 201-1000: 3.8, 2.0, **0.2**.
The 7% (2%) of fills on stray prints earn 72 (101) each. So the forecast below is already too high.

**Forecast** (critics): 4-5 gross at 2.3, 11,000 fills a year without the cap. **Dead** if it doesn't clear its cost under the strict fill; the gates of F418 are
then only worth a look where they double the gain.

**Result 2012-2017:** dead. Main 3.7 at 3.4 of cost (t 3.7); ranks 1-200 2.4 at 3.5, against 9.5 (t 9.3) under the engine's fill and 8.4 if stray prints fill.

**PX-15b, the one repair (written after those numbers, before its own).** Why it failed: the price *walks* to most limits, and those fills are worth nothing (LL77's real
fills in ranks 1-200 with the price less than half the depth away a minute before: 1.2; F418's *served*, which asks for a price already near: -0.3). Where one
minute carried the price over at least half the depth, real fills earned 10.8 (t 6.6). It is the story in a purer form: a sweep by one careless order is refilled, a slow
walk is somebody who knows how much he still has to do. *Rule:* the same order (ranks 1-200, 2.5 units, every tick), but in the book only while the last price is at least
half the depth away from the limit; when it comes nearer, the order is withdrawn. Hedge: SPY at beta (the sector funds cost 1.5 bp more). *Control:* the order
sent only when the price is nearer than that. *Forecast:* 9 at 2, 1,000 a year. **Dead** if under 3 times its cost, not 5 above the control, or a year mean under 0 in more than
one year. That cut was seen in the same years: only 2018-2021 can prove it. Doubt: up to 400 orders rest at any moment.

**Result of PX-15b, 2012-2017** (four variants, ten in the module): **dead by its own lines.** Main 5.2 at 2.3 (t 4.8, 14,997 fills), 5.9 above the control (t 5.7): the split is true. But 2012-2014 earn
11.9 and 2015-2017 lose 2.1, three years are negative, and it is under 3 times its cost. 3.5 units: 10.0 (t 4.0), with -7.8 in 2015 and -10.2 in 2017. No bar: not for 2018-2021.
"""

import numpy as np

from . import Spec, Variant, partial, ratio
from . import _rest6 as W

L = Spec(entry="limit")


def order(D, k=3.0, lo=0, top=1000, tick="fine", fill="strict", most=40, far=None, spy=False):
    def make(v):
        on = W.calm(v)
        if tick != "all":
            fine = W.tick_ok(D, v.d, v.cols, v.ts, v.last)
            on &= fine if tick == "fine" else ~fine
        w = k * v.unit
        sel = None
        # ``far``: the last price is at least half the depth away from the limit; ``near``: less
        if far is not None:
            gap = ratio(v.last, v.fair) - 1
            with np.errstate(invalid="ignore"):
                sel = gap >= -w / 2, gap <= w / 2
                if far == "near":
                    sel = ~sel[0], ~sel[1]
        return W.rest(D, v.d, v.tp, v.cols, v.ts, v.fair * (1 - w), v.fair * (1 + w), v.fair, v.fair, on, sel=sel, spy=spy,
                      fill=fill, most=most, depth=w * 1e4)  # fmt: skip

    return W.bands(D, make, lo, top)


GONE = {"far": "far", "spy": True}
BIG = {"k": 2.5, "top": 200, "tick": "all"}
VARIANTS = [
    Variant("PX-15", "main: 3 units, fine tick", order, L, minutes=True),
    Variant("PX-15", "control: coarse tick", partial(order, tick="coarse"), L, minutes=True),
    Variant("PX-15", "ranks 1-200, 2.5 units, every tick", partial(order, **BIG), L, minutes=True),
    Variant("PX-15", "ranks 1-200, stray prints fill too", partial(order, **BIG, fill="bars"), L, minutes=True),
    Variant("PX-15", "ranks 1-200, the engine's fill", partial(order, **BIG, fill="touch"), L, minutes=True),
    Variant("PX-15", "ranks 1-200, no cap on positions", partial(order, **BIG, most=None), L, minutes=True),
    Variant("PX-15b", "main: gone before the price walks in, ranks 1-200, 2.5 units", partial(order, **BIG, **GONE), L, minutes=True),
    Variant("PX-15b", "control: only when the price is near", partial(order, **BIG, far="near", spy=True), L, minutes=True),
    Variant("PX-15b", "3.5 units", partial(order, **{**BIG, "k": 3.5}, **GONE), L, minutes=True),
    Variant("PX-15b", "ranks 201-1000, 3.5 units", partial(order, k=3.5, lo=200, tick="all", **GONE), L, minutes=True),
]  # fmt: skip
DIFFS = [
    ("PX-15 main: 3 units, fine tick", "PX-15 control: coarse tick"),
    (
        "PX-15b main: gone before the price walks in, ranks 1-200, 2.5 units",
        "PX-15b control: only when the price is near",
    ),
]
