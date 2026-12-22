"""F209, LK42: does the reporter's release speak of the industry (demand, orders, prices, traffic, stocks, weather) or
of the company itself (tax, lawsuits, impairments, integration)? Counts per exhibit from ``r4_names``, joined on the
filing's id; the thirds are cut at the balances of the year before."""

from functools import lru_cache

import polars as pl

from veyra.research.intraday import r4_names

from . import Variant
from . import _events as E
from . import _night4 as N
from . import f209_peer_links as K
from ._links4 import MOO, moo

C = pl.col


@lru_cache(maxsize=1)
def _words():
    x = pl.read_parquet(r4_names.WORDS).filter(C("length") > 1000).unique("accn")
    x = x.with_columns(b=(C("industry") - C("own").cast(pl.Float64)) / (C("industry") + C("own") + 5))
    y = x.group_by(year=C("accepted").dt.year() + 1).agg(lo=C("b").quantile(1 / 3), hi=C("b").quantile(2 / 3))
    return x.with_columns(year=C("accepted").dt.year()).join(y, on="year").select("accn", "b", "lo", "hi")


def words(D, x):
    """``heavy``: 1 industry words, -1 company words, 0 between or unknown."""
    e = E.once(D.events("8-K").filter(C("flag") & (C("t") <= -5))).select("d", "j", accn="ref").join(_words(), on="accn")
    e = e.select("d", src="j", heavy=(C("b") >= C("hi")).cast(pl.Int32) - (C("b") <= C("lo")).cast(pl.Int32))
    return x.join(e, on=["d", "src"], how="left", maintain_order="left").with_columns(C("heavy").fill_null(0))


def overdone(D, heavy=-1, share=1.0, z=K.DAY):
    """Peers that moved more than beta x the move of a reporter whose release speaks of itself: against it."""
    x = words(D, N.pairs(D)).filter((C("zd").abs() >= z) & K.RES & K.PEER & (C("heavy") == heavy) & C("ok"))
    x = N.trade(D, N.total(x), share=share, moved=True)
    return x.with_columns(side=-C("side"))


def P(q, **kw):
    return K.P(add=(words,), z=K.DAY, q=K.RES & K.PEER & q, **kw)


VARIANTS = [
    Variant("LK42", "main: industry words, open to close", P(C("heavy") == 1), MOO),
    Variant("LK42", "industry words, next close", P(C("heavy") == 1), moo(1)),
    Variant("LK42", "own words (control)", P(C("heavy") == -1), MOO),
    Variant("LK42", "own words, peers that moved, faded", K.P(overdone), MOO),
    Variant("LK42", "industry words, peers that moved, faded (control)", K.P(overdone, heavy=1), MOO),
]  # fmt: skip
