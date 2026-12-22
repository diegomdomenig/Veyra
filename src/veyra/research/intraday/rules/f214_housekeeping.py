"""F214 (NE23, NE24): paper filed because something follows. Recast accounts, consents and opinions put into a
registration statement come before a share sale; trial results posted only at the registry were not
worth a press release."""

import numpy as np
import polars as pl

from . import Spec, Variant
from . import _events as E
from . import _more as M
from . import _r4f as R  # noqa: F401 - adds its events to each year
from ._more import A


def cash(D):
    if "_cfo" not in D.__dict__:
        D.__dict__["_cfo"] = M.asof(D, M.fundamental("cfo_ttm"), 400)
    return D.__dict__["_cfo"]


def ready(D, x, burns=True, run=None):
    """No offering in this or the last three sessions; the last filed year of operating cash flow is negative
    (``burns`` False: positive; None: any)."""
    d, j, at = E.cols(x, "d", "j", "at")
    m = E.mask(D, D.events("offering"))
    k = ~E.lately(m, 3)[d, j]
    e = E.once(D.events("offering"))
    t = np.full((D.D, D.N), 9999)
    t[e["d"].to_numpy(), e["j"].to_numpy()] = e["t"].to_numpy()
    k &= t[d, j] > at
    with np.errstate(invalid="ignore"):
        if burns is not None:
            c = cash(D)[d, j]
            k &= (c < 0) if burns else (c > 0)
        if run:
            k &= M.runup(D, d, j, 60) >= run
    return k


def H(**kw):
    return A("~recast", go=-1, when="night", extra=lambda D, x: ready(D, x, **kw))


def looked(D, x):
    """From June 2012: the headlines, which start in 2011, then cover the 400 days before."""
    return D.dates[x["d"].to_numpy()] >= np.datetime64("2012-06-01")


def T(q, **kw):
    """Phase 2 and 3 results posted the day before, short from the opening auction."""
    return A("~trial", q=q & pl.col("flag"), go=-1, when="night", extra=looked, **{"lo": 500, **kw})


def S(n):
    return Spec(entry="moo", exit="close", days=n)


mute, told = pl.col("value") == 0, pl.col("value") > 0
N = "overnight filings only: from the next auction"
VARIANTS = [
    Variant("NE23", "main: housekeeping, burns cash, short 10 sessions", H(), S(10), N),
    Variant("NE23", "positive cash flow (control), 10 sessions", H(burns=False), S(10), N),
    Variant("NE23", "any cash flow, 10 sessions", H(burns=None), S(10), N),
    Variant("NE23", "any cash flow, up 20% in 60 sessions, 10 sessions", H(burns=None, run=0.2), S(10), N),
    Variant("NE23", "burns cash, 5 sessions", H(), S(5), N),
    Variant("NE24", "main: posted, no headline on the drug, ranks 501-2000, short 5 sessions", T(mute), S(5)),
    Variant("NE24", "posted after headlines (control), 5 sessions", T(told), S(5)),
    Variant("NE24", "no headline, 10 sessions", T(mute), S(10)),
    Variant("NE24", "no headline, phase 3, 5 sessions", T(mute & (pl.col("x") == 3)), S(5)),
    Variant("NE24", "no headline, open to close", T(mute), S(0)),
    Variant("NE24", "no headline, every rank, 5 sessions", T(mute, lo=0), S(5)),
]  # fmt: skip
