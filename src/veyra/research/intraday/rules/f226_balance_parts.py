"""F226 (NE17), third look: is it the receivables and the stock, or only that sales fell? Each part alone, the score
where sales did not fall, and where the quarter was no miss by Benzinga's figures. No new threshold."""

import numpy as np
import polars as pl

from . import Spec, Variant
from . import _events as E
from . import _r4f as R  # noqa: F401 - adds its events to each year
from ._more import A

x, y = pl.col("x"), pl.col("y")


def at(D, kind, col):
    """(D, N) ``col`` of the night's first event of this kind."""
    key = f"_{kind}_{col}"
    if key not in D.__dict__:
        e = E.once(D.events(kind).filter(pl.col("t") <= -5))
        a = np.full((D.D, D.N), np.nan)
        a[e["d"].to_numpy(), e["j"].to_numpy()] = e[col].to_numpy()
        D.__dict__[key] = a
    return D.__dict__[key]


def sales_fine(D, e):
    """The fall of sales is not in its own worst third."""
    with np.errstate(invalid="ignore"):
        return at(D, "~stock2", "y")[E.cols(e, "d", "j")] <= 2 / 3


def new(D, e):
    with np.errstate(invalid="ignore"):
        return e["y"].to_numpy() < 0.9


def new_fine(D, e):
    return new(D, e) & sales_fine(D, e)


def no_miss(D, e):
    """Benzinga's surprise is not negative (or unknown)."""
    return at(D, "release", "side")[E.cols(e, "d", "j")] >= 0


def miss(D, e):
    return at(D, "release", "side")[E.cols(e, "d", "j")] < 0


def B(q, kind="~stock", **kw):
    return A(kind, q=q, go=-1, when="night", **kw)


def S(n):
    return Spec(entry="moo", exit="close", days=n)


top = x >= 0.9
VARIANTS = [
    Variant("NE17", "parts: receivables and stock alone, top tenth, short to the close", B(top, "~stock2"), S(0)),
    Variant("NE17", "parts: fall of sales alone, worst tenth (control), short to the close", B(y >= 0.9, "~stock2"), S(0)),
    Variant("NE17", "parts: score's top tenth, sales not in the worst third, short to the close", B(top, extra=sales_fine), S(0)),
    Variant("NE17", "parts: the same, new this quarter, short to the close", B(top, extra=new_fine), S(0)),
    Variant("NE17", "parts: score's top tenth, no earnings miss, short to the close", B(top, extra=no_miss), S(0)),
    Variant("NE17", "parts: score's top tenth, earnings miss, short to the close", B(top, extra=miss), S(0)),
    Variant("NE17", "parts: fall of sales alone, worst tenth (control), 5 sessions", B(y >= 0.9, "~stock2"), S(5)),
    Variant("NE17", "parts: receivables and stock alone, top tenth, 5 sessions", B(top, "~stock2"), S(5)),
    Variant("NE17", "parts: score's top tenth, new this quarter, 5 sessions", B(top, extra=new), S(5)),
]  # fmt: skip
