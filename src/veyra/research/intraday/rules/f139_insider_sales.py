"""F139: insider sales say little, except large ones outside a plan by several officers. (Form 144 notices,
EV109, are electronic only from 2023 and can't be tested on 2012-2021.)"""

import numpy as np
import polars as pl

from . import Variant, partial
from . import _events as E
from . import _more as M
from ._more import A, to


def ran(D, x, up=0.30):
    with np.errstate(invalid="ignore"):
        return M.runup(D, *E.cols(x, "d", "j"), 60) >= up


free, two = pl.col("tag") == "free", pl.col("flag")
L = {"top": 1000, "wait": 1}
main = A("+sale", q=free & two, **L)
VARIANTS = [
    Variant("EV117", "main: second officer in 14 days, no plan, short 5 sessions", main, to(5)),
    Variant("EV117", "3 sessions", main, to(3)),
    Variant("EV117", "10 sessions", main, to(10)),
    Variant("EV117", "half the holding, one officer", A("+sale", q=free & (pl.col("x") >= 0.5), **L), to(5)),
    Variant("EV117", "two officers after a 30% rise", A("+sale", q=free & two, extra=partial(ran), **L), to(5)),
    Variant("EV117", "every large sale outside a plan", A("+sale", q=free, **L), to(5)),
    Variant("EV117", "sales under a plan (control)", A("+sale", q=~free, **L), to(5)),
]  # fmt: skip
