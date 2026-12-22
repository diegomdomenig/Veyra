"""F113: a new buyback, or an offer to holders above the market (SC TO-I), says the stock is cheap, and is
priced only in part on the day. The size is read from the title; tender prices are not, so EV104
takes the offers the market liked."""

import numpy as np
import polars as pl

from . import Variant, partial
from . import _events as E
from . import _more as M
from ._more import A, to


def sized(D, x, least=0.03, most=np.inf, blind=True, down=None):
    """New programmes of ``least`` of the market value (``blind``: or of unknown size, up a normal
    move); ``down``: this far under the year's highest close."""
    d, j, z, usd, pct = E.cols(x, "d", "j", "z", "value", "x")
    with np.errstate(invalid="ignore", divide="ignore"):
        s = np.where(np.isfinite(usd), usd / D.pre["mcap"][d, j], pct)
        k = (s >= least) & (s < most)
        if blind:
            k |= np.isnan(s) & (z >= 1)
        if down:
            high = D.trailing("tr", 252, "max")
            k &= (D.trailing("tr", 1, "max", 1) / high - 1)[d, j] <= -down
    return k


def B(when="any", clean=True, **kw):
    return A(
        "+buyback",
        q=pl.col("tag") == "new",
        go=1,
        when=when,
        night=15,
        clean=clean,
        extra=partial(sized, **kw),
    )


N = "size and novelty from the title"
main = B()
VARIANTS = [
    Variant("EV33", "main: 3% of the company, 3 sessions", main, to(3), N),
    Variant("EV33", "same close", main, M.DAY, N),
    Variant("EV33", "10 sessions", main, to(10), N),
    Variant("EV33", "5%", B(least=0.05), to(3), N),
    Variant("EV33", "10%", B(least=0.10), to(3), N),
    Variant("EV33", "under 3% (control)", B(least=0.0, most=0.03, blind=False), to(3), N),
    Variant("EV33", "20% under the year's high", B(down=0.2), to(3), N),
    Variant("EV33", "with results (control)", B(clean=False), to(3), N),
    Variant("EV104", "main: rises 1 sigma, 5 sessions", A("+selftender", go=1, z=1.0), to(5), M.FILED),
    Variant("EV104", "every offer, 5 sessions", A("+selftender", go=1), to(5), M.FILED),
    Variant("EV104", "every offer, 10 sessions", A("+selftender", go=1), to(10), M.FILED),
]  # fmt: skip
