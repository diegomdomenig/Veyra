"""F111: an executive who leaves at once, without a successor, points at trouble that has not surfaced.
From news (EV42) and from 8-K item 5.02 filed alone (EV83). Role and abruptness come from title
keywords; the filings' text is not read, so there the first reaction does the sorting."""

import polars as pl

from . import Spec, Variant
from . import _more as M
from ._more import A, to

boss = pl.col("tag").is_in(["cfo", "ceo"])
gone = boss & pl.col("flag")
alone = pl.col("tag").is_in(["5.02", "5.02,9.01", "9.01,5.02"])


def fallen(D, x):
    """Down 30% against SPY over the last year."""
    return M.runup(D, *M.E.cols(x, "d", "j"), 250) <= -0.30


def soon(D, x):
    """Results expected in about a month: the last ones are 43 to 63 sessions old."""
    d, j = M.E.cols(x, "d", "j")
    n = M.number(D)[d, 0] - M.last_results(D, 1)[d, j]
    return (n >= 43) & (n <= 63)


news, form = {"z": 0.0}, {"q": alone, "go": -1, "z": 1.0}
main, eightk = A("+mgmt", q=gone, **news), A("+8k", **form)
MOO3 = to(3, entry="moo")
N, F = M.NOAI, M.FILED
VARIANTS = [
    Variant("EV42", "main: abrupt CEO or CFO exit, falls, 3 sessions", main, to(3), N),
    Variant("EV42", "same close", main, Spec(), N),
    Variant("EV42", "10 sessions", main, to(10), N),
    Variant("EV42", "CFO only", A("+mgmt", q=(pl.col("tag") == "cfo") & pl.col("flag"), **news), to(3), N),
    Variant("EV42", "whatever the reaction", A("+mgmt", q=gone), to(3), N),
    Variant("EV42", "planned exits, falls (control)", A("+mgmt", q=boss & ~pl.col("flag"), **news), to(3), N),
    Variant("EV42", "abrupt exit at a stock down 30% in a year, long", A("+mgmt", q=gone, go=1, extra=fallen), to(3), N),
    Variant("EV83", "main: 5.02 alone, falls 1 sigma, 3 sessions", eightk, to(3), F),
    Variant("EV83", "same close", eightk, Spec(), F),
    Variant("EV83", "10 sessions", eightk, to(10), F),
    Variant("EV83", "in the session only", A("+8k", when="day", **form), to(3), F),
    Variant("EV83", "overnight, from the auction", A("+8k", when="night", **form), MOO3, F),
    Variant("EV83", "within a month of expected results", A("+8k", extra=soon, **form), to(3), F),
    Variant("EV83", "rises 1 sigma, long (mirror)", A("+8k", q=alone, go=1, z=1.0), to(3), F),
    Variant("EV83", "whatever the reaction (control)", A("+8k", q=alone, go=-1), to(3), F),
]  # fmt: skip
