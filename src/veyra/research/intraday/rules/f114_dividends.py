"""F114: dividend changes show what management believes: cuts go on falling, first dividends and large
raises drift up. The change is read from the title, or against the last dividend paid."""

import polars as pl

from . import Variant
from . import _more as M
from ._more import A, to

tag, c = pl.col("tag"), pl.col("value")
raised = (tag == "raise") & (c >= 0.10)
news = raised | tag.is_in(["init", "cut"])
main = A("+div", q=news)
N = "class and size from the title"
VARIANTS = [
    Variant("EV34", "main: raises of 10%, first dividends, cuts; 3 sessions", main, to(3), N),
    Variant("EV34", "same close", main, M.DAY, N),
    Variant("EV34", "10 sessions", main, to(10), N),
    Variant("EV34", "cuts", A("+div", q=tag == "cut"), to(3), N),
    Variant("EV34", "first dividends", A("+div", q=tag == "init"), to(3), N),
    Variant("EV34", "raises of 10%", A("+div", q=raised), to(3), N),
    Variant("EV34", "raises under 10% (control)", A("+div", q=(tag == "raise") & (c < 0.10)), to(3), N),
    Variant("EV34", "specials", A("+div", q=tag == "special"), to(3), N),
    Variant("EV34", "without results", A("+div", q=news, clean=True), to(3), N),
]  # fmt: skip
