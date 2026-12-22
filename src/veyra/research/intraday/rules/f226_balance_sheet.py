"""F226 (NE17), second look: the variant "top tenth, any gap" of ``f226_release`` was the strongest of the family (2012-2021).
The controls and the dose it needs: last quarter's figures, the other tenths, the parts of the gap, longer holds.
No threshold is new: tenths, and the one normal night of the thesis."""

import numpy as np
import polars as pl

from . import Spec, Variant
from . import _r4f as R  # noqa: F401 - adds its events to each year
from ._more import A

x, y = pl.col("x"), pl.col("y")


def B(q, go=-1, **kw):
    return A("~stock", q=q, go=go, when="night", **kw)


def G(lo, hi):
    """The pre-market move, in normal nights, between ``lo`` and ``hi`` (no pre-market trade counts as none)."""
    return lambda D, e: (np.nan_to_num(e["z"].to_numpy()) > lo) & (np.nan_to_num(e["z"].to_numpy()) <= hi)


def S(n, **kw):
    return Spec(entry="moo", exit="close", days=n, **kw)


top = x >= 0.9
VARIANTS = [
    Variant("NE17", "last quarter's top tenth, not this one's (control), any gap, short to the close", B((y >= 0.9) & (x < 0.9)), S(0)),
    Variant("NE17", "middle fifth (control), any gap, short to the close", B(x.is_between(0.4, 0.6)), S(0)),
    Variant("NE17", "80th to 90th percentile, any gap, short to the close", B(x.is_between(0.8, 0.9)), S(0)),
    Variant("NE17", "bottom tenth, any gap, long to the close", B(x <= 0.1, go=1), S(0)),
    Variant("NE17", "top tenth, both quarters, short to the close", B(top & (y >= 0.9)), S(0)),
    Variant("NE17", "top tenth, new this quarter, short to the close", B(top & (y < 0.9)), S(0)),
    Variant("NE17", "top tenth, gap under -1 night, short to the close", B(top, extra=G(-99, -1)), S(0)),
    Variant("NE17", "top tenth, gap within 1 night, short to the close", B(top, extra=G(-1, 1)), S(0)),
    Variant("NE17", "top tenth, any gap, next close", B(top), S(1)),
    Variant("NE17", "top tenth, any gap, 5 sessions", B(top), S(5)),
    Variant("NE17", "top tenth, any gap, from 09:45 to the close", A("~stock", q=top, go=-1, when="night", night=15), Spec()),
    Variant("NE17", "top tenth, any gap, out at 12:00", B(top), Spec(entry="moo", exit="minute", at=150)),
]  # fmt: skip
