"""F207: calls held after the close or before the open, by the minute printed in the release."""

import numpy as np
import polars as pl

from . import Spec, Variant, partial, sector
from . import _calls as C
from . import _events as E
from . import _night as N


def evening(D, who="call", least=0.015, held=0.5, lo=390, hi=541, top=2000, low=0):
    """The move from just before the evening call to the last trade at least 50 minutes later, over ``least``,
    of which the share ``held`` still stands at 09:25: with it. ``who``: ``next`` for firms that reported
    16:00-16:30 but talk the next day, measured from 16:30 or 17:00 (drawn by name and date)."""
    if who == "call":
        e = C.calls(D, -7_000, -600).filter((pl.col("x") % 1440).is_between(lo, hi) & (pl.col("d") > 0))
        d, j, x = E.cols(e, "d", "j", "x")
        c = N.bucket(x)
    else:
        e = E.releases(D, "post").filter((pl.col("t") % 1440).is_between(390, 421) & (pl.col("d") > 0))
        e = e.join(C.calls(D, -200, 330).select("d", "j"), on=["d", "j"], how="semi")
        d, j = E.cols(e, "d", "j")
        u = (D.dates[d].astype("datetime64[D]").astype(int) * 7919 + j * 104_729) % 100
        c = np.where(u < 45, 6, 12)
    r, p0, _ = N.move(D, d, j, c, N.NEVE)
    # only prices at least 50 minutes into the call count as its end
    late, _, _ = N.move(D, d, j, c + 10, N.NEVE)
    r = np.where(np.isfinite(late), r, np.nan)
    with np.errstate(invalid="ignore", divide="ignore"):
        k = E.member(D, d, j, top, low) & (np.abs(r) >= least)
        if held is not None:
            now = E.premarket(D)[d, j] / p0 - 1
            k &= now * np.sign(r) >= held * np.abs(r)
    return D.frame(d[k], j[k], -5, np.sign(r[k]), move=r[k])


def breakfast(D, when="call", least=0.007, share=0.3, against=False, top=2000, low=0):
    """Evening results, call between 07:30 and 09:20: the move from its start to 09:25 (``before``: from
    the last evening trade to its start) over ``least`` and ``share`` of the evening's: with it."""
    e = C.calls(D, -120, -10).join(E.releases(D, "post").select("d", "j"), on=["d", "j"], how="semi")
    e = e.filter(pl.col("d") > 0)
    d, j, x = E.cols(e, "d", "j", "x")
    c = N.bucket(x)
    if when == "call":
        r, p0, _ = N.move(D, d, j, c, N.NALL)
        a = p0 / N.close_before(D, d, j) - 1
    else:
        r, p0, _ = N.move(D, d, j, N.NEVE, c)
        a = p0 / N.close_before(D, d, j) - 1
    with np.errstate(invalid="ignore"):
        k = E.member(D, d, j, top, low) & (np.abs(r) >= least) & (np.abs(r) >= share * np.abs(a))
        if against:
            k &= r * a < 0
    return D.frame(d[k], j[k], -5, np.sign(r[k]))


DAY, TEN = Spec(entry="moo"), Spec(entry="moo", exit="minute", at=60)
VARIANTS = [
    Variant("NE3", "main: the evening call's move, half still held at 09:25, open to close", sector(evening), DAY),
    Variant("NE3", "to 10:30", sector(evening), TEN),
    Variant("NE3", "held or not", sector(partial(evening, held=None)), DAY),
    Variant("NE3", "calls from 17:00", sector(partial(evening, lo=450)), DAY),
    Variant("NE3", "ranks 1001-2000", sector(partial(evening, low=1000)), DAY),
    Variant("NE3", "call only the next day, same clock (control)", sector(partial(evening, who="next")), DAY),
    Variant("NE3", "call only the next day, held or not (control)", sector(partial(evening, who="next", held=None)), DAY),
    Variant("NE4", "main: breakfast call after evening results, to 10:30", sector(breakfast), TEN),
    Variant("NE4", "to the close", sector(breakfast), DAY),
    Variant("NE4", "call against the evening's move", sector(partial(breakfast, against=True)), TEN),
    Variant("NE4", "the morning's move before the call (control)", sector(partial(breakfast, when="before")), TEN),
]  # fmt: skip
