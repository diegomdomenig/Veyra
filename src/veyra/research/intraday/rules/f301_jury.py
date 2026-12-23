"""F301, L-01: linked names that already trade say whether tonight's news travels.

L-04's order, given only where at least three other quiet names of the same sources have traded by 09:25 and the slope
of their moves (against the sector fund) on their implied moves, the verdict, is over 0.3.

Forecast: 20-28 bp gross, cost about 5. Refuted by the sector: the edge must sit where the sector's other quiet traded
names (at least five; their mean move in the direction of the trade over 0.25 normal nights counts as agreement)
do **not** agree, about 63% of the verdicts, and in the verdict that is left after their mean move is taken off the
jurors'. If the names where the whole sector moved earn as much or more, this is a sector trade.

Fixed for 2018-2021, after 2012-2017 had been seen: the main variant earns 20 bp gross or more, and the names where
the sector does not agree earn at least as much as those where the whole sector moved. On 2012-2017 this second
condition failed (28.6 against 34.7)."""

import numpy as np
import polars as pl

from . import Variant, partial, sector
from . import _events as E
from . import _links5 as K
from .f301_limit import LOO

C = pl.col


def court(D, lo=0.3, hi=np.inf, net=False, sector=None, untraded=False, fifths=None):
    """``lo`` < verdict <= ``hi`` (``net`` of the sector's other traded names); ``sector``: whether these agree;
    ``fifths``: only sources of these fifths of the trait (L-02) give the order, all give the verdict."""
    x = K.linked(D)
    if not x.height:
        return K.none(D)
    v = K.jury(D, x)
    if fifths:
        x = K.fifths(D, x).filter(C("fifth").is_in(list(fifths)))
    g = K.N.total(x, C("n")).join(v, on=["d", "j"], how="inner").sort("d", "j")
    q = C("net" if net else "q").fill_nan(None)
    g = g.filter((q > lo) & (q <= hi))
    if sector is not None:
        a = (C("rest") * C("y").sign()).fill_nan(None)
        g = g.filter(a > 0.25 if sector else a <= 0.25)
    if untraded:
        d, j = E.cols(g, "d", "j")
        g = g.filter(pl.Series(~np.isfinite(E.premarket(D)[d, j])))
    return K.order(D, g) if g.height else K.none(D)


def P(**kw):
    return sector(partial(court, **kw))


VARIANTS = [
    Variant("L-01", "main: verdict over 0.3", P(), LOO),
    Variant("L-01", "control: verdict 0 to 0.3", P(lo=0.0, hi=0.3), LOO),
    Variant("L-01", "control: verdict below 0", P(lo=-np.inf, hi=0.0), LOO),
    Variant("L-01", "verdict net of the sector over 0.3", P(net=True), LOO),
    Variant("L-01", "control: net verdict up to 0.3", P(net=True, lo=-np.inf, hi=0.3), LOO),
    Variant("L-01", "over 0.3, the sector does not agree", P(sector=False), LOO),
    Variant("L-01", "control: over 0.3, the whole sector moved", P(sector=True), LOO),
    Variant("L-01", "over 0.3, the name itself has not traded", P(untraded=True), LOO),
    Variant("L-01", "over 0.3 and the upper two fifths of the trait", P(fifths=(4, 5)), LOO),
]  # fmt: skip
DIFFS = [
    ("L-01 main: verdict over 0.3", "L-01 control: verdict 0 to 0.3"),
    ("L-01 main: verdict over 0.3", "L-01 control: verdict below 0"),
    ("L-01 verdict net of the sector over 0.3", "L-01 control: net verdict up to 0.3"),
    ("L-01 over 0.3, the sector does not agree", "L-01 control: over 0.3, the whole sector moved"),
    ("L-01 over 0.3, the sector does not agree", "L-01 control: verdict 0 to 0.3"),
]  # fmt: skip
