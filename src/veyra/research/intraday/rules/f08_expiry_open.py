"""F8: the special opening quotation on expiry Fridays pushes index members at the open."""

import numpy as np

from veyra.research.alphas.dx.fl_events import sp500_members_pit

from . import Spec, Variant, at, extremes, partial, ratio, sides
from ._macro import last_ext, only


def push(D, days="opex", what="basket", t=5, members=True):
    """Members' opening prices against their last pre-market price, less beta x SPY's move to the
    decision: SPY against the average, or the most pushed decile against itself."""
    c = D.cal
    on = {"opex": c["opex"], "quad": c["quad"], "other": c["fri"] & ~c["opex"]}[days].to_numpy()
    mem = sp500_members_pit(D.dates, [str(s) for s in D.ids], D.pre["mcap"]) & D.top(1000)
    if not members:
        mem = D.top(1000) & ~mem
    spy, pm = D.etf["SPY"], last_ext(D, 0, 65)
    m = (D.price(t) / pm)[:, [spy]] - 1
    x = ratio(D.opening("open", t), pm) - 1 - np.nan_to_num(D.pre["beta"], nan=1.0) * m
    x = np.where(mem & on[:, None], x, np.nan)
    if what == "stocks":
        return sides(D, -extremes(x), t, z=x)
    with np.errstate(invalid="ignore"):
        n = np.isfinite(x).sum(axis=1)
        a = np.where(n > 100, np.nansum(x, axis=1) / np.maximum(n, 1), 0)
    return sides(D, np.where(only(D, ("SPY",)), -np.sign(a)[:, None], 0), t)


VARIANTS = [
    Variant("FL33", "main: SPY against the push, 10:00", push, at(30, hedge=None)),
    Variant("FL33", "quarterly", partial(push, days="quad"), at(30, hedge=None)),
    Variant("FL33", "other Fridays (control)", partial(push, days="other"), at(30, hedge=None)),
    Variant("FL33", "most pushed members, 10:00", partial(push, what="stocks"), at(30)),
    Variant("FL33", "most pushed members, close", partial(push, what="stocks"), Spec()),
    Variant("FL33", "members, other Fridays (control)", partial(push, what="stocks", days="other"), at(30)),
    Variant("FL33", "non-members (control)", partial(push, what="stocks", members=False), at(30)),
]  # fmt: skip
