"""F216c (round 4: NE30, CF27, NE41): holders and companies that may sell from a known morning.

Checked first: 99% of the SEC's notices of effectiveness carry the stamp 00:15 Eastern, the night after the
day they took effect: public long before the open, but the holders were told a day earlier and may have
begun. A private placement is an 8-K item 3.02 of the last 180 days (126 sessions)."""

import numpy as np
import polars as pl

from . import Spec, Variant, partial, ratio, sector
from . import _events as E
from . import _more as M
from . import _supply4 as S


def effective(D, placed=True, side=-1, t=-5, top=2000, then=None):
    """Names with a notice of effectiveness before the open, after a private placement (``placed``) or without one.
    ``then``: instead, a prospectus on form 424B3 within that many sessions of the notice."""
    e = M.ev(D, "+shelf", q=(pl.col("tag") == "EFFECT") & (pl.col("t") <= -5))
    x = E.mask(D, e)
    if then:
        n = S.table("+shelf", "EFFECT")
        p = M.ev(D, "+pros", q=(pl.col("tag") == "424B3") & (pl.col("t") <= -5))
        x = E.mask(D, p) & (S.since(D, n, today=-5) <= then)
        x &= ~E.lately(x, 10)
    d302 = S.since(D, S.table("8-K", "3.02"), today=-5)
    x &= (d302 <= 126) == placed
    d, j = np.nonzero(x & D.top(top))
    return D.frame(d, j, t, np.full(d.size, side))


def pop(D, up=0.10, shelf=True, poor=True, side=-1, second=False, lo=0):
    """At 15:40: up over ``up`` with a story of its own today; a shelf that took effect in the last three years, no
    prospectus in 90 days (63 sessions), cash under four quarters of the burn. ``shelf`` False: no shelf;
    ``poor`` False: eight quarters or more, or no burn. ``second``: decided on the next session's close."""
    r = D.resid(D.ret(None, 370))
    st = E.mask(D, D.events("story", "8-K", "release").filter(pl.col("t").is_between(-1050, 370)))
    with np.errstate(invalid="ignore"):
        x = (r > up) & st & D.top(2000, lo)
    x &= S.since(D, S.table("offering")) > 63
    f = S.table("+shelf").filter(pl.col("tag").is_in(["EFFECT", "S-3ASR", "F-3ASR"]))
    has = S.since(D, f, today=-5) <= 756
    x &= has == shelf
    cash = M.asof(D, M.fundamental("cash"), 200)
    burn = -M.asof(D, M.fundamental("cfo_ttm"), 200) / 4
    q = ratio(cash, burn)
    with np.errstate(invalid="ignore"):
        x &= (burn > 0) & (q < 4) if poor else (burn <= 0) | (q >= 8)
    if second:
        x = np.concatenate([np.zeros((1, D.N), bool), x[:-1]])
        x &= D.top(2000, lo)
    d, j = np.nonzero(x & ~D.early[:, None])
    return D.frame(d, j, 370, np.full(d.size, side))


P = sector


def moo(n):
    return Spec(entry="moo", exit="close", days=n)


C5 = Spec(entry="moc", exit="close", days=5)
VARIANTS = [
    Variant("NE30", "main: notice after a private placement, short 5 sessions", P(effective), moo(4)),
    Variant("NE30", "open to close", P(effective), moo(0)),
    Variant("NE30", "15 sessions", P(effective), moo(14)),
    Variant("NE30", "ranks 1001-2000 excluded", P(partial(effective, top=1000)), moo(4)),
    Variant("NE30", "notice without a placement (control)", P(partial(effective, placed=False)), moo(4)),
    Variant("CF27", "main: first 424B3 within 10 sessions of the notice, after a placement, 5 sessions", P(partial(effective, then=10)), moo(4)),
    Variant("CF27", "the same without a placement (control)", P(partial(effective, then=10, placed=False)), moo(4)),
    Variant("NE41", "main: up 10% with news, unused shelf, cash under 4 quarters, short 5 sessions", P(pop), C5),
    Variant("NE41", "from the second day's close", P(partial(pop, second=True)), C5),
    Variant("NE41", "ranks 1001-2000", P(partial(pop, lo=1000)), C5),
    Variant("NE41", "to the next open", P(pop), Spec(entry="moc", exit="open", days=1)),
    Variant("NE41", "no shelf (control)", P(partial(pop, shelf=False)), C5),
    Variant("NE41", "shelf, cash for 8 quarters (control)", P(partial(pop, poor=False)), C5),
]  # fmt: skip
