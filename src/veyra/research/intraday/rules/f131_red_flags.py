"""F131: auditor changes and withdrawn accounts (8-K 4.01, 4.02), listing notices (3.01), late-report notices
(NT) and quiet corrections (10-K/A, 10-Q/A) attack trust in the numbers, and holders sell for days. The
text is not read: the first reaction stands for the class of the event. Few events."""

import polars as pl

from . import Variant
from . import _more as M
from ._more import A, to

S = {"go": -1, "blind": True, "z": 0.0}
form, first, part3 = pl.col("tag"), pl.col("flag"), pl.col("flag")
wrong, auditor, listing = M.items("4.02"), M.items("4.01", without=("4.02",)), M.items("3.01")
F = M.FILED
five = to(5)
VARIANTS = [
    Variant("EV84", "main: 4.02 unless it rises, 5 sessions", A("+8k", q=wrong, **S), five, F),
    Variant("EV84", "4.02, 10 sessions", A("+8k", q=wrong, **S), to(10), F),
    Variant("EV84", "4.02, same close", A("+8k", q=wrong, **S), M.DAY, F),
    Variant("EV84", "4.01, down 1 sigma", A("+8k", q=auditor, go=-1, z=1.0), five, F),
    Variant("EV84", "4.01, whatever the reaction (control)", A("+8k", q=auditor, go=-1), five, F),
    Variant("EV87", "main: 3.01 unless it rises, 5 sessions", A("+8k", q=listing, wait=10, **S), five, F),
    Variant("EV87", "3 sessions", A("+8k", q=listing, wait=10, **S), to(3), F),
    Variant("EV87", "10 sessions", A("+8k", q=listing, wait=10, **S), to(10), F),
    Variant("EV102", "main: NT 10-K and NT 10-Q, 5 sessions", A("+nt"), five, F),
    Variant("EV102", "the company's first", A("+nt", q=first), five, F),
    Variant("EV102", "NT 10-K", A("+nt", q=form == "NT 10-K"), five, F),
    Variant("EV102", "3 sessions", A("+nt"), to(3), F),
    Variant("EV102", "10 sessions", A("+nt"), to(10), F),
    Variant("EV103", "main: amended reports, not Part III, unless they rise, 5 sessions", A("+amend", q=~part3, wait=10, **S), five, F),
    Variant("EV103", "10-Q/A only", A("+amend", q=form == "10-Q/A", wait=10, **S), five, F),
    Variant("EV103", "after a late notice or auditor change", A("+amend", q=~part3 & (pl.col("x") > 0), wait=10, **S), five, F),
    Variant("EV103", "10 sessions", A("+amend", q=~part3, wait=10, **S), to(10), F),
    Variant("EV103", "likely Part III (control)", A("+amend", q=part3, wait=10, **S), five, F),
]  # fmt: skip
