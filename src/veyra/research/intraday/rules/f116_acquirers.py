"""F116: a buyer paying in stock falls, and merger arbitrageurs short it for days. A first Rule 425
filing by the acquirer marks a deal with stock in it; terms (cash, stock, size) exist for part of the
deals of the old top 1000, few after 2019."""

import numpy as np
import polars as pl

from . import Variant
from . import _events as E
from . import _more as M
from ._more import A, to


def large(D, x):
    """The deal is at least 10% of the buyer."""
    d, j, v = E.cols(x, "d", "j", "value")
    with np.errstate(invalid="ignore"):
        return v / D.pre["mcap"][d, j] >= 0.10


L = {"top": 1000, "wait": 10}
main = A("+425", z=0.0, **L)
paper = pl.col("tag").is_in(["stock", "mixed"])
N = "Rule 425 stands for a stock deal; deal size unknown"
T = "terms table: thin, old top 1000"
VARIANTS = [
    Variant("EV38", "main: first Rule 425, falls, short 5 sessions", main, to(5), N),
    Variant("EV38", "same close", main, M.DAY, N),
    Variant("EV38", "10 sessions", main, to(10), N),
    Variant("EV38", "whatever the reaction", A("+425", **L), to(5), N),
    Variant("EV38", "rises, long", A("+425", go=1, z=0.0, **L), to(5), N),
    Variant("EV38", "stock deals of 10% of the buyer, falls", A("+deal", q=paper, z=0.0, extra=large, **L), to(5), T),
    Variant("EV38", "cash deals of 10% of the buyer, falls (control)", A("+deal", q=pl.col("tag") == "cash", z=0.0, extra=large, **L), to(5), T),
]  # fmt: skip
