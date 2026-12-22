"""F213 LK71: a loan or private placement removes the risk of running out of money. The long side comes from
the round-3 table (EV85, 2012-2021), so 2018-2021 is no clean judge of it."""

import numpy as np
import polars as pl

from . import Spec, Variant, partial, ratio, sector
from . import _events as E
from . import _more as M


def runway(D):
    """(D, N) quarters of cash left at the burn of the last four, inf without a burn."""
    if "_runway" not in D.__dict__:
        cash = M.asof(D, M.fundamental("cash"), 200)
        cfo = M.asof(D, M.fundamental("cfo_ttm"), 200)
        D.__dict__["_runway"] = np.where(cfo < 0, ratio(cash, -cfo / 4), np.where(cfo >= 0, np.inf, np.nan))
    return D.__dict__["_runway"]


def money(D, kind="any", when="night", poor=True, top=2000, lo=0):
    """8-Ks with new debt (2.03), or an agreement with a private placement (1.01 and 3.02); ``debt``: 2.03
    without shares; ``stock``: a purchase paid in shares (2.01 and 3.02). No prospectus in the same window,
    no results. Under four quarters of cash (``poor`` False: over twelve, or none burnt). ``night``: accepted
    before 09:25, decided then; ``late``: the same filings, decided at 15:40; ``day``: in the session."""
    tag = pl.col("tag")
    debt, sh = tag.str.contains("2.03", literal=True), tag.str.contains("3.02", literal=True)
    q = {"any": debt | (tag.str.contains("1.01", literal=True) & sh), "debt": debt & ~sh,
         "stock": sh & tag.str.contains("2.01", literal=True)}[kind]  # fmt: skip
    e = M.ev(D, "+8k", q=q & ~tag.str.contains("2.02", literal=True))
    e = e.filter(pl.col("t") <= -5) if when != "day" else e.filter(pl.col("t").is_between(1, 360))
    d, j = E.cols(E.once(e), "d", "j")
    o = E.mask(D, D.events("offering").filter(pl.col("t") <= (-5 if when != "day" else 360)))
    w = runway(D)[d, j]
    with np.errstate(invalid="ignore"):
        k = E.member(D, d, j, top, lo) & ~o[d, j] & ((w < 4) if poor else (w >= 12))
    return D.frame(d[k], j[k], -5 if when == "night" else 370, np.ones(k.sum()))


MOO3, MOC3 = Spec(entry="moo", exit="close", days=2), Spec(entry="moc", exit="close", days=3)
VARIANTS = [
    Variant("LK71", "main: overnight financing, under 4 quarters of cash, long 3 sessions", sector(money), MOO3, M.FILED),
    Variant("LK71", "debt only", sector(partial(money, kind="debt")), MOO3, M.FILED),
    Variant("LK71", "filed in the session, closing auction, 3 sessions", sector(partial(money, when="day")), MOC3, M.FILED),
    Variant("LK71", "purchase paid in shares", sector(partial(money, kind="stock")), MOO3, M.FILED),
    Variant("LK71", "over 12 quarters of cash (control)", sector(partial(money, poor=False)), MOO3, M.FILED),
    Variant("LK71", "in the session, over 12 quarters (control)", sector(partial(money, when="day", poor=False)), MOC3, M.FILED),
]  # fmt: skip
