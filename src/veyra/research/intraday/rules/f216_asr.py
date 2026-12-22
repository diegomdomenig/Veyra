"""F216d (round 4, CF12): inside an accelerated repurchase the bank has to buy the stock for weeks, more of it on
dips, and stops on a day of its choice. The programme is found by its phrase in 8-K texts; results
releases mention running and finished ones too, which blurs the start."""

import numpy as np
import polars as pl

from . import Spec, Variant, partial, sector
from . import _calx as X
from . import _events as E
from . import _r4dated as R4
from . import _supply4 as S


def running(D, lo=2, hi=40, big=None) -> np.ndarray:
    """(D, N) sessions ``lo`` to ``hi`` after the first 8-K on an accelerated repurchase in a quarter (negative:
    before it, which nobody could know: the control). ``big``: at least this part of the company."""
    e = S.texts("asr", "asr_end").sort("s", "t")
    e = e.with_columns(gap=pl.col("s") - pl.col("s").shift(1).over("security_id"))
    e = e.filter(pl.col("gap").is_null() | (pl.col("gap") > 63))
    out = np.zeros((D.D, D.N), bool)
    for k in range(lo, hi + 1):
        if big is None:
            out |= R4.mark(D, e["security_id"], e["s"].to_numpy() + k)
        else:
            v = R4.mark(D, e["security_id"], e["s"].to_numpy() + k, e["asr_usd"].fill_null(0.0).to_numpy())
            with np.errstate(invalid="ignore"):
                out |= v / D.pre["mcap"] >= big
    return out


def dip(D, z=1.0, t=90, top=2000, side=1, **kw):
    """At 11:00, a name in a programme down over ``z`` normal moves against its sector, without an item of its own:
    bought."""
    r = D.resid(D.ret(None, t)) / D.vol(None, t, resid=True)
    with np.errstate(invalid="ignore"):
        d, j = np.nonzero(running(D, **kw) & (r < -z) & D.top(top) & ~D.early[:, None])
    k = ~E.own_news(D, d, j, t)
    return D.frame(d[k], j[k], t, np.full(k.sum(), side))


def over(D, side=-1):
    """The open after a filing that says a programme ended."""
    e = S.texts("asr_end").filter(pl.col("t") <= -5)
    x = R4.mark(D, e["security_id"], e["s"].to_numpy()) & D.top(2000)
    return X.place(D, np.where(x, side, 0), -5)


P = sector
VARIANTS = [
    Variant("CF12", "main: down 1 sigma at 11:00 during a programme, to the close", P(dip), Spec()),
    Variant("CF12", "programmes over 1% of the company", P(partial(dip, big=0.01)), Spec()),
    Variant("CF12", "ranks 1-300", P(partial(dip, top=300)), Spec()),
    Variant("CF12", "sessions 45 to 2 before the filing (control)", P(partial(dip, lo=-45, hi=-2)), Spec()),
    Variant("CF12", "programme ended: short 5 sessions", P(over), Spec(entry="moo", exit="close", days=4)),
]  # fmt: skip
