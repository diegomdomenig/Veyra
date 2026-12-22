"""F133: bad news is filed when few people look, or late, and companies that move their results from the usual
slot have worse ones. Filed on a Friday evening (EV92), late on any evening (EV93), after a long delay
(EV91), results at an unusual time or date (EV70)."""

import polars as pl

from . import Spec, Variant, at, partial, sector, sides
from . import _events as E
from . import _more as M
from ._more import A, to

plain = ~pl.col("tag").str.contains("2.02", literal=True)
quiet = ((pl.col("kind") == "+8k") & plain) | (pl.col("kind") == "+nt") | (
    (pl.col("kind") == "+amend") & (pl.col("tag") == "10-K/A"))  # fmt: skip
WHAT = ("+8k", "+nt", "+amend")


def evening(D, x, lo=16.0, hi=22.0, far=None):
    """Public between ``lo`` and ``hi`` o'clock; ``far``: two or more days before the session (True: Friday or
    the eve of a holiday) or the evening before (False)."""
    t = x["t"].to_numpy() + 570
    days, hour = -(t // 1440), (t % 1440) / 60
    k = (hour >= lo) & (hour <= hi + 0.02) & (days >= 1)
    return k if far is None else k & ((days >= 2) == far)


def F(far=True, lo=16.0, z=0.5, **kw):
    return A(WHAT, q=quiet, go=-1, when="night", z=z, extra=partial(evening, lo=lo, far=far), **kw)


def L(lo, hi, **kw):
    base = {"go": "move", "when": "night", "night": 15, "z": 1.5}
    return A("+8k", q=plain, extra=partial(evening, lo=lo, hi=hi), **{**base, **kw})


event = M.items("1.01", "1.02", "2.05", "2.06", "4.01", "4.02", "5.02", without=("2.02",))
late = {"go": -1, "z": 0.0, "wait": 10}


def overdue(D, wait=15):
    """At 15:40: the expected date of the results passed five sessions ago and there are none yet: short."""
    ok = E.mask(D, M.ev(D, "+overdue")) & D.top(2000)
    ok &= M.last_results(D, 0) < M.number(D) - wait
    return sides(D, -1.0 * ok, 370)


moved, later = pl.col("flag"), pl.col("value") >= 5
odd = {"go": -1, "z": 1.0, "wait": 30, "night": 30}
NIGHT = Spec(entry="moo")
VARIANTS = [
    Variant("EV92", "main: Friday evening, gap down, short from the open to the close", F(), NIGHT),
    Variant("EV92", "after 17:30", F(lo=17.5), NIGHT),
    Variant("EV92", "to 10:30", F(), Spec(entry="moo", exit="minute", at=60)),
    Variant("EV92", "2 sessions later", F(), to(2, entry="moo")),
    Variant("EV92", "whatever the gap", F(z=None), NIGHT),
    Variant("EV92", "other evenings (control)", F(far=False), NIGHT),
    Variant("EV93", "main: filed 17:30-22:00, 09:45 with the move, close", L(17.5, 22), Spec()),
    Variant("EV93", "filed 16:00-17:30 (control)", L(16, 17.5), Spec()),
    Variant("EV93", "to 11:00", L(17.5, 22), at(90)),
    Variant("EV93", "from the auction", L(17.5, 22, night=-5), NIGHT),
    Variant("EV93", "next close", L(17.5, 22), M.NEXT),
    Variant("EV91", "main: 2 days later than usual, not up, 3 sessions", A("+8k", q=event & (pl.col("y") >= 2), **late), to(3)),
    Variant("EV91", "filed 4 business days after the event", A("+8k", q=event & (pl.col("x") >= 4), **late), to(3)),
    Variant("EV91", "past the deadline", A("+8k", q=event & (pl.col("x") > 4), **late), to(3)),
    Variant("EV91", "on time (control)", A("+8k", q=event & (pl.col("y") <= 0), **late), to(3)),
    Variant("EV91", "late and on a Friday evening", A("+8k", q=event & (pl.col("y") >= 2), extra=partial(evening, far=True), **late), to(3)),
    Variant("EV70", "main: unusual slot or 5 days late, down 1 sigma, next close", A("+slot", q=moved | later, **odd), M.NEXT, "history from 2011"),
    Variant("EV70", "unusual slot only", A("+slot", q=moved, **odd), M.NEXT),
    Variant("EV70", "date only", A("+slot", q=later, **odd), M.NEXT),
    Variant("EV70", "3 sessions", A("+slot", q=moved | later, **odd), to(3)),
    Variant("EV70", "usual slot and date (control)", A("+slot", q=~moved & (pl.col("value") < 5), **odd), M.NEXT),
    Variant("EV70", "overdue results, short 5 sessions", sector(overdue), Spec(entry="moc", exit="close", days=5), "held 5 sessions, not until the results"),
]  # fmt: skip
