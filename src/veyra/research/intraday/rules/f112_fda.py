"""F112: approvals, rejections and trial results change a small drug maker's value by tens of percent:
the move goes on (EV29), except where an approval was bought in advance and a share sale is next
(EV30). Outcome from title keywords; hedge XBI."""

import numpy as np
import polars as pl

from . import Spec, Variant, partial
from . import _events as E
from . import _more as M


def drugs(D, x=None):
    s = D.pre["sic"]
    ok = ((s >= 2833) & (s <= 2836)) | ((s >= 3841) & (s <= 3845)) | (s == 8731)
    return ok if x is None else ok[x["d"].to_numpy(), x["j"].to_numpy()]


def sold(D, x, run=0.15, cap=5e9):
    """A rise of ``run`` against SPY in the 20 sessions before, and a company under ``cap``."""
    d, j = E.cols(x, "d", "j")
    with np.errstate(invalid="ignore"):
        k = drugs(D, x) & (D.pre["mcap"][d, j] < cap)
        return k & (M.runup(D, d, j, 20) >= run) if run is not None else k


def F(q=None, **kw):
    return partial(M.act, kind="+fda", q=q, **{"extra": drugs, **kw})


follow = {"go": "move", "when": "day", "wait": 10, "r": 0.05, "rv": 5.0}
main = F(**follow)
fade = {"go": -1, "when": "day", "wait": 30}
ok, shelf = pl.col("tag") == "approval", pl.col("flag")


def up(D, x, **kw):
    with np.errstate(invalid="ignore"):
        return sold(D, x, **kw) & (x["r"].to_numpy() >= 0.05)


X = {"hedge": "XBI"}
N = M.NOAI
VARIANTS = [
    Variant("EV29", "main: 5% on 5x volume, followed to the close", main, Spec(**X), N),
    Variant("EV29", "next close", main, M.to(1, **X), N),
    Variant("EV29", "falls", F(**follow, only=-1), M.to(1, **X), N),
    Variant("EV29", "rises", F(**follow, only=1), M.to(1, **X), N),
    Variant("EV29", "10%", F(**{**follow, "r": 0.10}), Spec(**X), N),
    Variant("EV29", "20%", F(**{**follow, "r": 0.20}), Spec(**X), N),
    Variant("EV29", "overnight, 5%, from 09:45", F(go="move", when="night", night=15, r=0.05), Spec(**X), N),
    Variant("EV29", "overnight, 5%, falls, next close", F(go="move", when="night", night=15, r=0.05, only=-1), M.to(1, **X), N),
    Variant("EV30", "main: approval up 5% after a 15% run with a shelf, short 3 sessions", F(ok & shelf, **{**fade, "extra": up}), M.to(3, **X), N),
    Variant("EV30", "no run-up condition", F(ok, **{**fade, "extra": partial(up, run=None)}), M.to(3, **X), N),
    Variant("EV30", "any good news up 5%, 3 sessions", F(pl.col("side") > 0, **{**fade, "extra": partial(up, run=None)}), M.to(3, **X), N),
    Variant("EV30", "good news after a 15% run, 3 sessions", F(pl.col("side") > 0, **{**fade, "extra": up}), M.to(3, **X), N),
    Variant("EV30", "overnight good news up 5%, from 10:00, 3 sessions", F(pl.col("side") > 0, go=-1, when="night", night=30, extra=partial(up, run=None)), M.to(3, **X), N),
    Variant("EV30", "overnight, approval after a 15% run with a shelf, from 10:00", F(ok & shelf, go=-1, when="night", night=30, extra=up), M.to(3, **X), N),
    Variant("EV30", "overnight, good news after a 15% run with a shelf, from 10:00", F((pl.col("side") > 0) & shelf, go=-1, when="night", night=30, extra=up), M.to(3, **X), N),
]  # fmt: skip
