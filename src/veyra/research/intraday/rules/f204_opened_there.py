"""F204 (round 4; NE68's second branch, looked at closer after its first run): a stock that news has taken
down 8% before the open goes on falling to the close. Dose, mirror, kind of news and a later entry."""

import numpy as np

from . import Spec, Variant, partial, ratio, sides
from . import _events as E
from . import _r4night as N
from .f35_residual_reversion import own


def gap(D, lo=0.08, hi=1.0, side=-1, up=False, kind=None, t=-5, top=2000):
    """News since the close and a pre-market move of ``lo`` to ``hi`` down (``up``): ``side`` in the opening
    auction, or at ``t``. ``kind``: "results" (a release or an 8-K with item 2.02 since the close) or
    "other"."""
    r = ratio(E.premarket(D), D.pre["pc"]) - 1
    r = r if up else -r
    with np.errstate(invalid="ignore"):
        ok = D.top(top) & (D.pre["pc"] > 5) & (r >= lo) & (r < hi) & N.news(D, -5)
        if t > 0:  # still there at that price
            x = D.ret(None, t)
            ok &= (x if up else -x) >= lo
    if kind:
        e = D.events("release", "8-K").filter((E.pl.col("kind") == "release") | E.pl.col("flag"))
        ok &= E.mask(D, e.filter(E.pl.col("t") <= -5)) == (kind == "results")
    return sides(D, np.where(ok, side, 0), t)


def V(**kw):
    return partial(own, fn=partial(gap, **kw))


OC = Spec(entry="moo")
VARIANTS = [
    Variant("NE68", "results, 8% down, sold in the auction", V(kind="results"), OC),
    Variant("NE68", "other news, 8% down, sold in the auction", V(kind="other"), OC),
    Variant("NE68", "4-8% down, sold in the auction", V(lo=0.04, hi=0.08), OC),
    Variant("NE68", "15% down, sold in the auction", V(lo=0.15), OC),
    Variant("NE68", "mirror: 8% up, bought in the auction", V(up=True, side=1), OC),
    Variant("NE68", "8% down, sold at 09:35", V(t=5), Spec()),
    Variant("NE68", "8% down, sold at the open to 10:30", V(), Spec(entry="moo", exit="minute", at=60)),
    Variant("NE68", "8% down, sold at the open to the next close", V(), Spec(entry="moo", exit="close", days=1)),
]  # fmt: skip
