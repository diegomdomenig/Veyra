"""F109: most takeover talk never becomes a bid, and the jump it causes decays unless a filing confirms
it. Talk is told from reports of news outlets by title keywords; leaving a trade when a bid appears
is not modelled, so real bids stay in the loss."""

import polars as pl

from . import Spec, Variant
from . import _more as M
from ._more import A, to


def unconfirmed(D, x):
    """No filing about a deal or an agreement since the previous close."""
    d, j, at = M.E.cols(x, "d", "j", "at")
    e = D.events("8-K", "13D", "+425", "+deal").filter(~pl.col("flag"))
    first = e.group_by("d", "j").agg(pl.col("t").min())
    y = pl.DataFrame({"d": d, "j": j}).join(first, on=["d", "j"], how="left", maintain_order="left")
    return ~(y["t"].fill_null(9999).to_numpy() <= at)


def P(tag=None, **kw):
    q = pl.col("tag") != "denial" if tag is None else pl.col("tag") == tag
    base = {"go": -1, "when": "day", "wait": 30, "top": 1000, "extra": unconfirmed}
    return A("+rumor", q=q, **{**base, **kw})


NOTE = M.NOAI
short = P(go="fade", only=-1, r=0.03)
VARIANTS = [
    Variant("EV36", "main: up 3% after 30 minutes, short 3 sessions", short, to(3), NOTE),
    Variant("EV36", "same close", short, Spec(), NOTE),
    Variant("EV36", "10 sessions", short, to(10), NOTE),
    Variant("EV36", "unsourced talk only", P("chatter", go="fade", only=-1, r=0.03), to(3), NOTE),
    Variant("EV36", "news outlets, long 3 sessions", P("outlet", go="move", only=1, r=0.03), to(3), NOTE),
    Variant("EV36", "up 1% after 30 minutes", P(go="fade", only=-1, r=0.01), to(3), NOTE),
    Variant("EV36", "talk that did not move the price, long", P(go=1, calm=1.0), to(3), NOTE),
    Variant("EV36", "all 2000, same close", P(go="fade", only=-1, r=0.03, top=2000), Spec(), NOTE),
]  # fmt: skip
