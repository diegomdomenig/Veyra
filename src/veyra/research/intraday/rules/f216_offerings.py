"""F216a (round 4: NE57, CF10): follow-on offerings are sold all day; is the offer price the line?

NE57 is round 3's EV31 with the sign turned: the sign and the gap sizes were read off the 2012-2021 table,
so 2018-2021 is no clean judge of it. CF10 is new: the offer price on the prospectus cover, from the
first session on which the prospectus is public (often one session after the pricing)."""

import numpy as np
import polars as pl

from . import Spec, Variant, partial, sector
from . import _events as E
from . import _supply4 as S
from .f134_offering import rebound

COMPANY, HOLDER = ("424B5", "424B4", "424B2"), ("424B7",)


def not_holders(D, **kw):
    """:func:`rebound` turned short, without deals of selling holders (form 424B7)."""
    x = rebound(D, side=-1, **kw)
    e = D.events("offering").filter(pl.col("tag") == "424B7", pl.col("t") <= -5)
    h = pl.DataFrame({"session": D.dates[e["d"].to_numpy()],
                      "security_id": D.ids[e["j"].to_numpy()].astype(str)}).unique()  # fmt: skip
    return x.join(h, on=["session", "security_id"], how="anti")


def level(D, t=30, lo=-9.0, hi=-0.005, side=-1, after=0, gap=None, first=None, top=2000):
    """At ``t``: names whose prospectus with an offer price was made public since the last close (or
    ``after`` sessions ago) and whose price is between ``lo`` and ``hi`` of it. ``first``: at that earlier minute the
    price was not below the offer. ``gap``: (lo, hi) of the residual gap at the open."""
    e = D.events("offering").filter(pl.col("t") <= -5).join(S.prices(), on="ref")
    e = e.sort("d", "t").unique(["d", "j"], keep="last", maintain_order=True)
    d, j, p = E.cols(e, "d", "j", "offer")
    ref = D.pre["ref"][d, j]
    with np.errstate(invalid="ignore", divide="ignore"):
        ok = (p / ref > 0.5) & (p / ref < 1.1) & (d + after < D.D)  # the price of a share, not of something else
    d, j, p = d[ok] + after, j[ok], p[ok]
    r = D.price(t)[d, j] / p - 1
    with np.errstate(invalid="ignore"):
        k = (r >= lo) & (r < hi) & E.member(D, d, j, top) & (np.abs(r) < 0.4)
        if first is not None:
            k &= D.price(first)[d, j] / p - 1 >= hi
        if gap is not None:
            g = D.resid(D.opening("r_on", t))[d, j]
            k &= (g >= gap[0]) & (g < gap[1])
    return D.frame(d[k], j[k], t, np.full(k.sum(), side), off=r[k])


def moo(n=0):
    return Spec(entry="moo", exit="close", days=n)


P = sector
OPP = "sign from round 3's table"
UNDER, OVER = (-9.0, -0.005), (0.01, 9.0)
VARIANTS = [
    Variant("NE57", "main: gap under -3%, not a holder's sale, short open to close", P(not_holders), moo(), OPP),
    Variant("NE57", "5 sessions", P(not_holders), moo(4), OPP),
    Variant("NE57", "gap under -6%", P(partial(not_holders, drop=0.06)), moo(), OPP),
    Variant("NE57", "from 10:00 to the close", P(partial(not_holders, t=30)), Spec(), OPP),
    Variant("NE57", "holders sell (424B7), short (control)", P(partial(rebound, forms=HOLDER, story=False, side=-1)), moo(), OPP),
    Variant("CF10", "main: under the offer price at 10:00, short to the close", P(level), Spec()),
    Variant("CF10", "under it at 10:00, 3 sessions", P(level), Spec(exit="close", days=2)),
    Variant("CF10", "not under at 10:00, under at 12:00", P(partial(level, t=150, first=30)), Spec()),
    Variant("CF10", "over it by 1% at 10:00, long to the next close", P(partial(level, lo=0.01, hi=9.0, side=1)), Spec(exit="close", days=1)),
    Variant("CF10", "over it by 1% at 10:00, short to the close (control)", P(partial(level, lo=0.01, hi=9.0)), Spec()),
    Variant("CF10", "under it 10 sessions later (control)", P(partial(level, after=10)), Spec()),
]  # fmt: skip
