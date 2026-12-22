"""F115: a forward split draws buyers for days, a reverse split marks distress. The only source of the
announcement is the news; ratio and direction come from the title."""

import polars as pl

from . import Variant
from . import _more as M
from ._more import A, to

said, side = pl.col("flag"), pl.col("side")
N = "announcement, ratio and direction from the title"
main = A("+split", q=said)
VARIANTS = [
    Variant("EV35", "main: forward long, reverse short, 3 sessions", main, to(3), N),
    Variant("EV35", "forward", A("+split", q=said & (side > 0)), to(3), N),
    Variant("EV35", "reverse", A("+split", q=said & (side < 0)), to(3), N),
    Variant("EV35", "same close", main, M.DAY, N),
    Variant("EV35", "forward, 10 sessions", A("+split", q=said & (side > 0)), to(10), N),
    Variant("EV35", "forward, without results", A("+split", q=said & (side > 0), clean=True), to(3), N),
]  # fmt: skip
