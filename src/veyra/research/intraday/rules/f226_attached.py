"""F226 (NE18, NE49): something attached to the results, and the dollars in a headline over the company's sales.
NE18's good side was seen as a control in round 3 (2012-2021), its bad side was not. NE49's amounts are read
from headlines by ``r4_ft_text.dollars`` and compared with the last filed year of sales."""

import numpy as np
import polars as pl

from . import Spec, Variant, partial, sector
from . import _events as E
from . import _more as M
from . import _r4f as R  # noqa: F401 - adds its events to each year
from ._more import A

BAD = ("5.02", "2.05", "2.06", "4.01", "4.02")


def attached(D, sides=(1, -1), alone=False, want=0, story=True):
    """Results 8-Ks known at 09:25. Good: a new buyback or a raised dividend announced since the previous close, or item
    8.01 in the same filing, and a pre-market move above -1 unit: long. Bad: a departure, a charge, an auditor
    or old accounts in the same filing and a move below +1: short. ``alone``: neither, side ``want``."""
    e = E.once(D.events("~8k").filter(pl.col("flag") & (pl.col("t") <= -5)))
    d, j = E.cols(e, "d", "j")
    tags = e["tag"].to_list()
    p = D.events("+buyback", "+div").filter(pl.col("t") <= -5)
    p = p.filter(((pl.col("kind") == "+buyback") & (pl.col("tag") == "new")) | ((pl.col("kind") == "+div") & ~pl.col("tag").is_in(["same", "cut"])))
    pay = E.mask(D, p)[d, j]
    bad = np.array([any(b in t for b in BAD) for t in tags], bool)
    good = (pay | np.array(["8.01" in t for t in tags], bool)) if story else pay
    z = np.nan_to_num(E.gap_seen(D)[1][d, j])
    k = E.member(D, d, j)
    if alone:
        s = np.full(d.size, float(want))
        k &= ~bad & ~good & (z * want > -1)
    else:
        s = np.where(good & ~bad, 1.0, np.where(bad & ~good, -1.0, 0.0))
        k &= np.isin(s, sides) & (s * z > -1)
    return D.frame(d[k], j[k], -5, s[k])


big, small = pl.col("x") > 0.05, pl.col("x") < 0.005
W = {"when": "day", "wait": 15}
NEXT, MN, M3 = M.NEXT, Spec(entry="moo", exit="close", days=1), Spec(entry="moo", exit="close", days=3)


def T(**kw):
    return sector(partial(attached, **kw))


def popped(D, x):
    with np.errstate(invalid="ignore"):
        return x["z"].to_numpy() * x["side"].to_numpy() >= 1.5


def still(D, x):
    """Under half a normal night before the open; no pre-market trade is none."""
    with np.errstate(invalid="ignore"):
        return ~(np.abs(x["z"].to_numpy()) >= 0.5)


VARIANTS = [
    Variant("NE18", "main: good extras long, bad extras short, next close", T(), MN),
    Variant("NE18", "results alone, long (control), next close", T(alone=True, want=1), MN),
    Variant("NE18", "good extras only, next close", T(sides=(1,)), MN),
    Variant("NE18", "buyback or dividend raise only, next close", T(sides=(1,), story=False), MN),
    Variant("NE18", "bad extras only, short, next close", T(sides=(-1,)), MN),
    Variant("NE18", "results alone, short (control), next close", T(alone=True, want=-1), MN),
    Variant("NE18", "good and bad, 3 sessions", T(), M3),
    Variant("NE49", "main: over 5% of sales, no reaction, with the story, next close", A("~usd", q=big, calm=0.5, **W), NEXT),
    Variant("NE49", "over 5% of sales, reaction over 1.5 units (control), next close", A("~usd", q=big, extra=popped, **W), NEXT),
    Variant("NE49", "under 0.5% of sales, no reaction (control), next close", A("~usd", q=small, calm=0.5, **W), NEXT),
    Variant("NE49", "over 5% of sales, no reaction, close", A("~usd", q=big, calm=0.5, **W), Spec()),
    Variant("NE49", "over 5% of sales, no reaction, ranks 1001-2000, next close", A("~usd", q=big, calm=0.5, lo=1000, **W), NEXT),
    Variant("NE49", "under 0.5% of sales, pop over 1.5 units, faded, next close", A("~usd", q=small, go="fade", extra=popped, **W), NEXT),
    Variant("NE49", "over 5% of sales, overnight, small gap, open to close", A("~usd", q=big, when="night", extra=still), M.MOO),
]  # fmt: skip
