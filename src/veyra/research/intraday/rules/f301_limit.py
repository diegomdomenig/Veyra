"""F301, L-04: linked names in the opening auction, at a limit of a third of the implied move.

A source reports overnight and has moved 2 daily volatilities against SPY by 09:25. Names linked to it in at least
two graphs, without news of their own, are ordered at 09:25: limit-on-open at close x (1 + beta x SPY's
pre-market gap + a third of the implied move), side of the implied move (at least 0.25 daily volatilities), out in
the closing auction, against the sector fund.

Forecast (written before the round's tests): 15-18 bp gross, cost 4-5. Refuted by the control: the same
names at the market, only implied moves over 0.75. If it earns as much per trade at as many trades, the limit
is only a filter on size. Repairs (source's move capped at 5 daily volatilities, no deals or FDA letters) stay
only if the trades they leave out earn less than the rest.

Decided on 2012-2017, before any other L idea was run: no repairs. Sources beyond 5 daily volatilities earn more than the
rest (29.9 against 18.5), and leaving out deals and FDA letters (12.9, t 2.8) as well as capping gives 18.6.

Fixed for 2018-2021, after 2012-2017 had been seen: the main variant earns 15 bp gross or more, and at the same floor of
the implied move (0.75) the limit earns more than the market order."""

import numpy as np

from . import Spec, Variant, partial, sector
from . import _events as E
from . import _links5 as K
from ._links4 import MOO

LOO = Spec(entry="loo")
C = K.C


def go(D, share=1 / 3, lo=0.25, untraded=False, **kw):
    x = K.linked(D, **kw)
    g = K.N.total(x, C("n"))
    if untraded:
        d, j = E.cols(g, "d", "j")
        g = g.filter(K.pl.Series(~np.isfinite(E.premarket(D)[d, j])))
    return K.order(D, g, share, lo)


def P(**kw):
    return sector(partial(go, **kw))


MANY = 0.54  # the floor at which market orders are as many as the limits that fill (counted, 2012-2017)
VARIANTS = [
    Variant("L-04", "main: limit at a third", P(), LOO),
    Variant("L-04", "control: market, every name", P(share=None), MOO),
    Variant("L-04", "control: market, implied move over 0.75", P(share=None, lo=0.75), MOO),
    Variant("L-04", "control: market, as many trades as the limit", P(share=None, lo=MANY), MOO),
    Variant("L-04", "limit at a third, implied move over 0.75", P(lo=0.75), LOO),
    Variant("L-04", "limit at half", P(share=0.5), LOO),
    Variant("L-04", "source capped at 5, without deals and FDA", P(cap=True, drop=True), LOO),
    Variant("L-04", "source capped at 5", P(cap=True), LOO),
    Variant("L-04", "deals and FDA only", P(only=C("ev").is_in(K.NO_SIGN)), LOO),
    Variant("L-04", "sources over 5 daily volatilities only", P(only=C("zd").abs() > 5), LOO),
    Variant("L-04", "names without a trade by 09:25", P(untraded=True), LOO),
    Variant("L-04", "links counted without tnic3", P(text=False), LOO),
]  # fmt: skip
DIFFS = [
    ("L-04 main: limit at a third", "L-04 control: market, every name"),
    ("L-04 main: limit at a third", "L-04 control: market, implied move over 0.75"),
    ("L-04 main: limit at a third", "L-04 control: market, as many trades as the limit"),
    ("L-04 limit at a third, implied move over 0.75", "L-04 control: market, implied move over 0.75"),
    ("L-04 main: limit at a third", "L-04 deals and FDA only"),
    ("L-04 main: limit at a third", "L-04 sources over 5 daily volatilities only"),
    ("L-04 main: limit at a third", "L-04 links counted without tnic3"),
]  # fmt: skip
