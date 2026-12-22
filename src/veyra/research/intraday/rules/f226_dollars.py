"""F226 (NE49), second look: the variant "overnight, small gap" of ``f226_attached`` was far the strongest of the
thesis (2012-2021). What it needs to be told apart from: any overnight story of the kind, small amounts, names
that never trade before the open, a large gap. No new threshold: 5% and 0.5% of sales and half a normal night are the thesis's."""

import numpy as np
import polars as pl

from . import Spec, Variant
from . import _events as E
from . import _more as M
from . import _r4f as R  # noqa: F401 - adds its events to each year
from ._more import A
from .f226_attached import still

x, tag = pl.col("x"), pl.col("tag")
big = x > 0.05


def quoted(D, e):
    """A pre-market trade, under half a normal night from the close."""
    with np.errstate(invalid="ignore"):
        return np.abs(e["z"].to_numpy()) < 0.5


def unquoted(D, e):
    return np.isnan(e["z"].to_numpy())


def loud(D, e):
    """Over 1.5 normal nights in the story's direction."""
    with np.errstate(invalid="ignore"):
        return e["z"].to_numpy() * e["side"].to_numpy() >= 1.5


def morning(D, e):
    """The story came after 04:00."""
    return still(D, e) & (e["t"].to_numpy() >= -330)


def no_results(D, e):
    d, j, at = E.cols(e, "d", "j", "at")
    return still(D, e) & ~M.results(D, d, j, at)


def N(q=big, extra=still, **kw):
    return A("~usd", q=q, when="night", extra=extra, **kw)


def ordinary(D, e):
    """Overnight story of the name without a dollar figure this session."""
    m = E.mask(D, D.events("~usd").filter(pl.col("t") <= -5))
    return still(D, e) & ~m[E.cols(e, "d", "j")]


MOO = M.MOO
VARIANTS = [
    Variant("NE49", "overnight, over 5% of sales, small gap, repeated, open to close", N(), MOO),
    Variant("NE49", "overnight, 0.5% to 5% of sales (dose), small gap, open to close", N(x.is_between(0.005, 0.05)), MOO),
    Variant("NE49", "overnight, under 0.5% of sales (control), small gap, open to close", N(x < 0.005), MOO),
    Variant("NE49", "overnight story without an amount (control), long, small gap, open to close",
            A("story", q=pl.col("flag"), go=1, when="night", extra=ordinary), MOO),
    Variant("NE49", "overnight, over 5%, gap over 1.5 nights (control), open to close", N(extra=loud), MOO),
    Variant("NE49", "overnight, over 5%, traded before the open, open to close", N(extra=quoted), MOO),
    Variant("NE49", "overnight, over 5%, not traded before the open, open to close", N(extra=unquoted), MOO),
    Variant("NE49", "overnight, over 5%, story after 04:00, open to close", N(extra=morning), MOO),
    Variant("NE49", "overnight, over 5%, no results lately, open to close", N(extra=no_results), MOO),
    Variant("NE49", "overnight, contracts over 5%, open to close", N(big & (tag == "contract")), MOO),
    Variant("NE49", "overnight, buybacks over 5%, open to close", N(big & (tag == "buyback")), MOO),
    Variant("NE49", "overnight, asset sales over 5%, open to close", N(big & (tag == "sale")), MOO),
    Variant("NE49", "overnight, over 5%, next close", N(), Spec(entry="moo", exit="close", days=1)),
    Variant("NE49", "overnight, over 5%, 3 sessions", N(), Spec(entry="moo", exit="close", days=3)),
    Variant("NE49", "overnight, over 5%, from 09:45 to the close", N(night=15, extra=still), Spec()),
    Variant("NE49", "overnight, over 5%, out at 11:00", N(), Spec(entry="moo", exit="minute", at=90)),
]  # fmt: skip
