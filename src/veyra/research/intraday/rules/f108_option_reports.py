"""F108: large option trades reported by the newsroom stand in for the option flow we lack: the stock
follows calls bought and puts sold. Direction and expiry are read from the title by keywords; before
2018 most titles don't say whether the options were bought, which is then assumed."""

import polars as pl

from . import Spec, Variant, partial
from . import _events as E
from . import _more as M

NOTE = "keywords for calls/puts and bought/sold; unsaid counts as bought"


def reports(D, side=0, days=None, said=None, nth=1, go=1, top=1000, results=False):
    """Two minutes after a report (rounded up to 5) in the names of L1000, not within two sessions of
    past or expected results: its way (``go`` -1: against). ``days``: expiry at most this far; ``said``:
    the title gives the direction; ``nth``: the session's nth report of that direction."""
    e = M.ev(D, "+opt", q=pl.col("t").is_between(1, 330))
    if days:
        e = e.filter(pl.col("x") <= days)
    if said is not None:
        e = e.filter(pl.col("flag") == said)
    if side:
        e = e.filter(pl.col("side") == side)
    e = e.sort("d", "t").with_columns(n=pl.int_range(pl.len()).over("d", "j", "side") + 1)
    e = E.once(E.session(e.filter(pl.col("n") == nth), 2, lo=1))
    d, j, at, s = E.cols(e, "d", "j", "t1", "side")
    k = E.member(D, d, j, top)
    if not results:
        near = M.due(D, 0) | M.due(D, 1) | M.due(D, 2)
        k &= ~M.results(D, d, j, at, back=2) & ~near[d, j]
    return D.frame(d[k], j[k], at[k], go * s[k])


VARIANTS = [
    Variant("EV48", "main: next close", reports, M.NEXT, NOTE),
    Variant("EV48", "same close", reports, Spec(), NOTE),
    Variant("EV48", "3 sessions", reports, M.to(3), NOTE),
    Variant("EV48", "bullish", partial(reports, side=1), M.NEXT, NOTE),
    Variant("EV48", "bearish", partial(reports, side=-1), M.NEXT, NOTE),
    Variant("EV48", "expiry within 2 weeks", partial(reports, days=14), M.NEXT, NOTE),
    Variant("EV48", "second report the same way that day", partial(reports, nth=2), M.NEXT, NOTE),
    Variant("EV48", "direction stated in the title", partial(reports, said=True), M.NEXT, NOTE),
    Variant("EV48", "near results too (control)", partial(reports, results=True), M.NEXT, NOTE),
]  # fmt: skip
