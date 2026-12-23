"""F409 (round 6; FA-01, base PF23): fade only the moves that net flow made.

**Story.** Some moves are made by orders: a hurried seller presses, the makers give way and take the price back
when he is done. Others are made by the quotes alone, because somebody knows something. The first is
pressure and returns, the second is news and stays. PF23 looks at the price and fades both.

**Rule.** 13:00, PF23's 5% tails (five parts, cheap list, no news, no early close). ``nflow`` = tick-rule buys less
sells from the open to 13:00 over their sum. *Agrees*: ``nflow`` has the sign of the move that is faded.
Entry 13:01-13:04, out at the next opening auction with SPY at beta for the book's net; also to the closing
auction with PF23's hedge. Names under Rule 201 carry no trade signs and are in neither group.

**Editor's choice.** The critics split: the thesis trades the top third by pushed share; the truth critic
says that a high share is much flow for little movement, the opposite of an overshoot, and wants the plain
split by sign; the practice critic wants the group's slope and equal sides. Main = the split by sign (nothing
fitted). The top third, with the group's slope and each side for itself, is the one variant.

**Control.** The same tails with ``nflow`` *against* the move. The tick rule signs by the price move, so agreement is
partly made by the move itself; disagreement can't be, which makes the control the clean cell.

**Forecast** (before any price): agree 5.5 to the close and 7.5 to the next open, cost 4.5-5.5, about 6,000 trades a
year; against 1-2 to the close. **Dead** if agree less against is under 2.5 bp to the close, or if agree beats
the base by less than 1 bp to the next open. The lead must also stand within thirds of |unit| and of ``rvol``.

**Result 2012-2017** (7 variants with the base). Base 3.5 to the close, 6.4 to the next open (PF23 entered a minute later). Agree less
against 0.4 (t 0.7) to the close, 0.8 (t 0.7) to the next open, 0.4 when matched on |unit| and ``rvol``; the top third earns less
than the base. Dead: the sign of the net flow doesn't tell which moves return. No bar for 2018-2021."""

import numpy as np

from . import Variant
from . import _fades6 as F


def cut(D, which="all"):
    """PF23's trades whose flow ``agree``s with the faded move or goes ``against`` it; ``top``: the third with
    the highest pushed share on each side; ``all``: the base."""
    x = F.base(D)
    f = F.flow(D, F.T)
    if which == "all":
        k = True
    elif which == "top":
        k = F.upper(x, F.pushed(D, F.T), 1 / 3)
    else:
        with np.errstate(invalid="ignore"):
            k = (x * f < 0) if which == "agree" else (x * f > 0)
    return F.put(D, np.where(k, x, 0))


VARIANTS = [
    Variant("PF23", "base: to the close", F.day(cut, which="all"), F.DAY),
    Variant("PF23", "base: to the next open", F.night(cut, which="all"), F.NIGHT),
    Variant("FA-01", "main: flow agrees with the move, next open", F.night(cut, which="agree"), F.NIGHT),
    Variant("FA-01", "control: flow against the move, next open", F.night(cut, which="against"), F.NIGHT),
    Variant("FA-01", "flow agrees, to the close", F.day(cut, which="agree"), F.DAY),
    Variant("FA-01", "control: flow against, to the close", F.day(cut, which="against"), F.DAY),
    Variant("FA-01", "top third by pushed share, next open", F.night(cut, which="top"), F.NIGHT),
]  # fmt: skip
DIFFS = [
    ("FA-01 flow agrees, to the close", "FA-01 control: flow against, to the close"),
    ("FA-01 main: flow agrees with the move, next open", "FA-01 control: flow against the move, next open"),
    ("FA-01 main: flow agrees with the move, next open", "PF23 base: to the next open"),
    ("FA-01 top third by pushed share, next open", "PF23 base: to the next open"),
]  # fmt: skip
