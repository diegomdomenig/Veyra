"""F307a (round 5, E-01): the regular dividend's tent, up into the pay date and down after it.

**Story.** Reinvestment plans turn a dividend into one market order in one opening auction, on a date
declared weeks ahead, at any price. The price rises for five sessions and a night before it and gives
it back over the pay date and three sessions.

**Rule.** Ranks 1-1000, regular dividend of at least 0.25%, dose (dividends that private holders might
reinvest, in usual opening auctions) at or over the median of last year's payers, declared before the
ex-date, paid at least 7 sessions after it. *Up:* bought in the closing auction six sessions before
the pay date, sold in the pay date's opening auction. *Down:* short in that auction, covered in the
closing auction three sessions later. No trade when the pay date is an expiry, or when the stock's own
last four pay-date auctions had no extra volume (mean under 0.05 in logs). Hedge: the sector ETF.

**Known when.** ``declaration_date``, ``pay_date`` and the ex-date come from the vendor's dividend table;
the declaration must lie before the ex-date, so it is at least 2 sessions old at the first entry
(``_events5.build``, ``known``). Declaration dates are missing before late 2012.

**Forecast** (thesis, before 2018-2021 was seen): up about 15 bp (27 in 2012-2017, shrinking), down
about 17. Pay night on expiries under 5 bp and no fall after it. **Bar:** each leg positive after
its cost (6.0 up, 5.4 down) and above the same leg around the placebo date.

**Controls.** The same names around a day 31 sessions after the pay date, half-way to the next one;
payers under the median dose; payers whose own pay-date auctions show no extra volume, the nearest
we have to "no reinvestment plan" (plans aren't in the data); expiry pay dates.
"""

import numpy as np
import polars as pl

from . import Spec, Variant, partial, sector
from . import _calx as X
from . import _events5 as V
from . import _r4dated as R4

DEAD = 0.05


def tent(D, up=True, after=None, high=True, ok=True, expiry=False, dead=False, moved=0, top=1000,
         side=None, t=None):  # fmt: skip
    """``high``: dose at or over last year's median (False: under it). ``ok``: trusted retail marks only.
    ``expiry`` / ``dead``: False without them, True only them, None all. ``moved``: that many sessions
    later (placebo; quarterly payers)."""
    e = V.dividends().filter(pl.col("p") - pl.col("x") >= 7, pl.col("k") <= pl.col("x"))
    if moved:
        e = e.filter(pl.col("frequency") == 4)
    after = (-6 if up else 0) if after is None else after
    e = e.filter(pl.col("known") <= pl.col("p") + after + moved)
    last = e["p"].to_numpy() + moved
    keep = np.ones(e.height, bool)
    if expiry is not None:
        keep &= np.isin(last, X.flagged("opex")) == expiry
    if dead is not None:
        keep &= (e["past4"] < DEAD).fill_null(False).to_numpy() == dead
    e = e.filter(pl.Series(keep))
    y = R4.mark(D, e["security_id"], last[keep] + after, e["y"].to_numpy())
    g, c = V.dose(D, y), V.cut(D.year)
    with np.errstate(invalid="ignore"):
        x = (y >= 0.0025) & ((g >= c) if high else (g < c)) & D.top(top)
    if ok:
        x &= D.retail_ok
    side = (1 if up else -1) if side is None else side
    return X.place(D, np.where(x, side, 0), (None if up else -5) if t is None else t)


UP, DOWN = Spec(entry="moc", exit="open", days=6), Spec(entry="moo", exit="close", days=3)
NIGHT = Spec(entry="moc", exit="open", days=1)


def both(name, **kw):
    return [Variant("E-01", f"{name}, up", sector(partial(tent, up=True, **kw)), UP),
            Variant("E-01", f"{name}, down", sector(partial(tent, up=False, **kw)), DOWN)]  # fmt: skip


def night(name, **kw):
    return Variant("E-01", name, R4.night(partial(tent, up=True, after=-1, **kw)), NIGHT)


VARIANTS = [
    *both("main"),
    *both("without the retail check", ok=False),
    *both("the pair's rule: no filter, no retail check", ok=False, expiry=None, dead=None),
    *both("control: placebo date 31 sessions later", moved=31),
    *both("control: dose under the median", high=False),
    *both("control: own pay-date auctions without extra volume", dead=True),
    *both("control: pay date on an expiry", expiry=True),
    night("pay night, main"),
    night("control: pay night on an expiry", expiry=True),
]
_C = ("placebo date 31 sessions later", "dose under the median", "own pay-date auctions without extra volume", "pay date on an expiry")  # fmt: skip # noqa: E501
DIFFS = [(f"E-01 main, {leg}", f"E-01 control: {c}, {leg}") for leg in ("up", "down") for c in _C]
DIFFS.append(("E-01 pay night, main", "E-01 control: pay night on an expiry"))
