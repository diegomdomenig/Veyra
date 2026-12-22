"""F227 (FT1), controls of the overshoot trade: is it the comparison with the event's usual gap, or just a large gap?"""

import numpy as np

from . import Spec, Variant, partial, sector
from . import _events as E
from . import _more as M
from .f227_expected_open import expected, keyed
from .f227_from_the_auction import seen


def large(D, least=1.0, who="no event", over=None):
    """With a pre-market gap of over ``least`` normal nights at 09:25: names without any overnight event of the table
    (``no event``), with one whose expectation is under half a night (``unclear``), or ``clear``: at least that, the
    gap under (``over`` False) or over twice it."""
    g = E.gap_seen(D)[1]
    d, j, m = expected(D)
    ex = np.zeros((D.D, D.N))
    ex[d, j] = m
    any_ = E.mask(D, keyed(D))
    with np.errstate(invalid="ignore"):
        k = D.top(2000) & (np.abs(g) >= least)
        if who == "no event":
            k &= ~any_
        elif who == "unclear":
            k &= any_ & (np.abs(ex) < 0.5)
        else:
            c = np.where(np.abs(ex) >= 0.5, g / np.where(ex == 0, np.nan, ex), np.nan)
            k &= (c > 2) if over else (c > 0) & (c <= 2)
    d, j = np.nonzero(k)
    return D.frame(d, j, -5, np.sign(g[d, j]))


def V(name, fn, spec=M.MOO, **kw):
    return Variant("FT1", name, sector(partial(fn, **kw)), spec, "none in 2012 where an expectation is needed")


VARIANTS = [
    V("control: over twice another event's expectation, with it, open to close", seen, how="over", mixed=True),
    V("control: gap over 1 night, no event, with it, open to close", large),
    V("control: gap over 1 night, event of unclear direction, with it, open to close", large, who="unclear"),
    V("control: gap over 1 night, under twice the expected, open to close", large, who="clear", over=False),
    V("gap over 1 night and over twice the expected, open to close", large, who="clear", over=True),
    V("gap over 1 night and over twice the expected, out at 11:00", large, Spec(entry="moo", exit="minute", at=90), who="clear", over=True),
]  # fmt: skip
