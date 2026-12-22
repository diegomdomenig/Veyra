"""F135: a company that can sell stock at any moment (an effective shelf, a prospectus for sales into the
market, a discounted private placement) holds its price down until it has. Programme sizes and
placement terms are not read; the first reaction and the cash flow stand for them."""

import numpy as np
import polars as pl

from . import Variant
from . import _events as E
from . import _more as M
from ._more import A, to


def ran(D, x, up=0.30):
    """Up ``up`` against SPY over the last 60 sessions."""
    with np.errstate(invalid="ignore"):
        return M.runup(D, *E.cols(x, "d", "j"), 60) >= up


burns, form = pl.col("value") < 0, pl.col("tag")
S = {"wait": 10, "lo": 500}
main = A("+shelf", q=burns & (form != "S-3ASR"), extra=ran, **S)
sells = pl.col("tag").is_in(["424B5", "424B2", "424B3"]) & (pl.col("x") < 12)
T = {"when": "day", "wait": 15, "calm": 1.0}
tape = A("+pros", q=sells, silent=True, **T)
pipe = M.items("3.02") & M.items("1.01")
P = {"go": -1, "z": 1.0, "wait": 10, "lo": 500}
F = M.FILED
VARIANTS = [
    Variant("EV96", "main: shelf, burns cash, up 30% in 60 sessions; short 15 sessions", main, to(15), F + "; held 15 sessions, not until the offering"),
    Variant("EV96", "5 sessions", main, to(5), F),
    Variant("EV96", "notice of effectiveness only", A("+shelf", q=burns & (form == "EFFECT"), extra=ran, **S), to(15), F),
    Variant("EV96", "burns cash, any run", A("+shelf", q=burns & (form != "S-3ASR"), **S), to(15), F),
    Variant("EV96", "up 30%, any cash flow", A("+shelf", q=form != "S-3ASR", extra=ran, **S), to(15), F),
    Variant("EV96", "S-3ASR of large companies (control)", A("+shelf", q=form == "S-3ASR", wait=10), to(15), F),
    Variant("EV97", "main: prospectus in the session, no move, no story; short 5 sessions", tape, to(5), F),
    Variant("EV97", "3 sessions", tape, to(3), F),
    Variant("EV97", "10 sessions", tape, to(10), F),
    Variant("EV97", "ranks 1001-2000", A("+pros", q=sells, silent=True, lo=1000, **T), to(5), F),
    Variant("EV97", "burns cash", A("+pros", q=sells & burns, silent=True, **T), to(5), F),
    Variant("EV97", "stories allowed", A("+pros", q=sells, **T), to(5), F),
    Variant("EV89", "main: 3.02 with 1.01, down 1 sigma, short 5 sessions", A("+8k", q=pipe, **P), to(5), F),
    Variant("EV89", "3 sessions", A("+8k", q=pipe, **P), to(3), F),
    Variant("EV89", "10 sessions", A("+8k", q=pipe, **P), to(10), F),
    Variant("EV89", "burns cash", A("+8k", q=pipe & burns, **P), to(5), F),
    Variant("EV89", "up 1 sigma, long", A("+8k", q=pipe, **{**P, "go": 1}), to(5), F),
]  # fmt: skip
