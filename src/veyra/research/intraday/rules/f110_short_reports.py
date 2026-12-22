"""F110: a public short seller's report drops the stock; holders can't check it quickly, so the selling
lasts days. New reports are told from comments on short interest by title keywords."""

import numpy as np
import polars as pl

from . import Spec, Variant, partial
from . import _more as M
from ._more import A, to


def quiet(D, x, most=0.10):
    """Short interest under ``most`` of the shares (from 2018)."""
    with np.errstate(invalid="ignore"):
        return M.shorted(D)[x["d"].to_numpy(), x["j"].to_numpy()] < most


day = {"when": "day", "wait": 15}
main = A("+short", r=0.04, **day)
NOTE = M.NOAI
VARIANTS = [
    Variant("EV41", "main: down 4% after 15 minutes, 3 sessions", main, to(3), NOTE),
    Variant("EV41", "same close", main, Spec(), NOTE),
    Variant("EV41", "10 sessions", main, to(10), NOTE),
    Variant("EV41", "down 2%", A("+short", r=0.02, **day), to(3), NOTE),
    Variant("EV41", "any fall", A("+short", r=0.0, **day), to(3), NOTE),
    Variant("EV41", "first report in a year, any fall", A("+short", q=pl.col("flag"), r=0.0, **day), to(3), NOTE),
    Variant("EV41", "short interest under 10%, any fall", A("+short", r=0.0, extra=partial(quiet), **day), to(3), NOTE + "; from 2018"),
    Variant("EV41", "overnight, any fall, from the open", A("+short", r=0.0, when="night"), to(3, entry="moo"), NOTE),
]  # fmt: skip
