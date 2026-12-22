"""F117: a contract or agreement that is large for a small company is priced over a day or more, and so is
the end of one. Contract values come from titles; the kind of agreement and the other party are not
read, so 8-Ks (items 1.01, 1.02) are signed by the first reaction."""

import numpy as np
import polars as pl

from . import Variant
from . import _events as E
from . import _more as M
from ._more import A, to


def alone(D, x):
    """No merger filing in the session's window."""
    d, j = E.cols(x, "d", "j")
    e = D.events("+425", "+deal", "13D")
    t = np.full((D.D, D.N), 9999)
    f = E.once(e)
    t[f["d"].to_numpy(), f["j"].to_numpy()] = f["t"].to_numpy()
    return t[d, j] > x["at"].to_numpy()


size, new = pl.col("x"), pl.col("flag")
S = {"top": 2000, "lo": 300}
main = A("+contract", q=size >= 0.05, **S)
deal, end = M.items("1.01", without=("2.03", "2.02")), M.items("1.02", without=("1.01", "2.02"))
paid = M.items("1.01") & M.items("2.03", "3.02") & (pl.col("value") < 0)
small = {
    "go": 1,
    "z": 1.0,
    "rv": 2.0,
    "wait": 15,
    "top": 2000,
    "lo": 500,
    "silent": True,
    "extra": alone,
}
ends = {"go": "move", "z": 1.5, "wait": 10}
N, F = "value from the title over filed revenue", M.FILED
VARIANTS = [
    Variant("EV40", "main: 5% of revenue, next close", main, M.NEXT, N),
    Variant("EV40", "same close", main, M.DAY, N),
    Variant("EV40", "5 sessions", main, to(5), N),
    Variant("EV40", "10%", A("+contract", q=size >= 0.10, **S), M.NEXT, N),
    Variant("EV40", "25%", A("+contract", q=size >= 0.25, **S), M.NEXT, N),
    Variant("EV40", "10%, not an extension or option", A("+contract", q=(size >= 0.10) & new, **S), M.NEXT, N),
    Variant("EV40", "under 5% (control)", A("+contract", q=size < 0.05, **S), M.NEXT, N),
    Variant("EV85", "main: silent 1.01 in the session, rises, next close", A("+8k", q=deal, when="day", **small), M.NEXT, F),
    Variant("EV85", "same close", A("+8k", q=deal, when="day", **small), M.DAY, F),
    Variant("EV85", "3 sessions", A("+8k", q=deal, when="day", **small), to(3), F),
    Variant("EV85", "overnight, open to next close", A("+8k", q=deal, when="night", **small), to(1, entry="moo"), F),
    Variant("EV85", "with a story (control)", A("+8k", q=deal, when="day", **{**small, "silent": False}), M.NEXT, F),
    Variant("EV85", "financing by a company that burns cash, short", A("+8k", q=paid, go=-1, lo=500), M.NEXT, F),
    Variant("EV88", "main: 1.02, 1.5 sigma, followed, next close", A("+8k", q=end, **ends), M.NEXT, F),
    Variant("EV88", "same close", A("+8k", q=end, **ends), M.DAY, F),
    Variant("EV88", "3 sessions", A("+8k", q=end, **ends), to(3), F),
    Variant("EV88", "falls only", A("+8k", q=end, **ends, only=-1), M.NEXT, F),
]  # fmt: skip
