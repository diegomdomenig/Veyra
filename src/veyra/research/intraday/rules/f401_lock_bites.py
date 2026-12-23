"""F401 (round 6; MS-01, with OF-03 and FH-04): the first touch of -10% is bought where the lock bites.

Story: from a fall of 10% on (Rule 201) short sales must be a cent above the bid. With a spread of ten ticks
that is nearly a market sale; with a spread of **one tick** it means the queue at the offer. There the last
sellers are owners, who sell into a book the shorts have left. If the law makes the bounce, it is large in
one-tick names and absent in wide ones; if any large fall comes back, the spread doesn't matter.

Rule: ranks 1-2000, opened above -10%, not locked since yesterday, first minute from 09:35 with a low at or
under 90% of the previous close; bought one minute later (TS60's entry), out in the closing auction, hedged
with the sector ETF at beta. One tick: the name's own quoted midday spread (median of its last three
monthly samples before the session) under 1.3 cents; wide: over 3 cents; between: reported apart.

The trade (no news, to the close) is judged against all -10% touches; the **law** on 60 minutes with news and
no news together, where the error is smallest (about 14 for the difference).
Control 1: wide names. Control 2, the placebo: first touch of -9% that hasn't reached -10% when we buy, split
by the same ticks: no difference allowed. Control 3 (OF-03), equal depth: falls of 8% since the open in
names that opened within 3% of the last close: the gap decides whether that is a lock.
FH-04 (before 10:45) and the peers are columns of the same table, not rules.

Forecast, fixed before pricing: no news one tick 60 at a cost of 12, wide 40; the law 30 over an hour.
Dead as a law: one tick less wide under 0 at 60 minutes, or the placebo's split over half of it. Proven only
over 30. Dead as a cut: one tick to the close no better than all touches without news.

**Result on 2012-2017.** MS-01 failed: one tick 58.4 to the close, wide 61.1, all 60.3 (cost 19.1); over 60 minutes
one tick less wide -3.3 (t -0.4), in the placebo -1.7. The bounce doesn't depend on the spread: it is not this law.
OF-03: locked 72.9 (t 4.0, cost 20.8, every year over 36), not locked 29.8; but the locked ones stand deeper under the
last close. Just past the line (-10 to -11%) less just before it (-9 to -10%): 29.0 (t 1.4), without news 12.9
(t 0.5). A good trade, the law undecided. Half of its trades have news and aren't in TS60.

**Bar for 2018-2021, set after 2012-2017 had been seen:** OF-03 main at least 45 gross (cost 21 and 4 for the spreads
of fallers), at least 15 over its control, and over 25 without its six best days."""

from . import Spec, Variant, hold
from ._falls6 import QUIET, TICK, WIDE, P, pl

FREE = ~pl.col("held")
TEN = {"lvl": 0.90, "above": 0.90, "start": 5, "last": 378, "wait": 1, "price": 0.0}
NINE = TEN | {"lvl": 0.91, "above": 0.91}
DEEP = {"lvl": 0.92, "near": 0.03, "start": 5, "last": 330, "wait": 1, "price": 0.0}
SO_FAR = FREE & ~pl.col("locked")
H, M = hold(60), {"minutes": True}

PRICED = [
    Variant("MS-01", "base: all touches of -10%, no news, to the close", P(q=FREE & QUIET, **TEN), Spec(), **M),
    Variant("MS-01", "main: one tick, no news, to the close", P(q=FREE & QUIET & TICK, **TEN), Spec(), **M),
    Variant("MS-01", "control: wide, no news, to the close", P(q=FREE & QUIET & WIDE, **TEN), Spec(), **M),
    Variant("MS-01", "law: one tick, 60 minutes", P(q=FREE & TICK, **TEN), H, **M),
    Variant("MS-01", "control: wide, 60 minutes", P(q=FREE & WIDE, **TEN), H, **M),
    Variant("MS-01", "control: placebo -9%, one tick, 60 minutes", P(q=SO_FAR & TICK, **NINE), H, **M),
    Variant("MS-01", "control: placebo -9%, wide, 60 minutes", P(q=SO_FAR & WIDE, **NINE), H, **M),
    Variant("OF-03", "main: 8% under the open, locked by the gap", P(q=FREE & pl.col("locked"), **DEEP), Spec(), **M),
    Variant("OF-03", "control: 8% under the open, not locked", P(q=SO_FAR, **DEEP), Spec(), **M),
]  # fmt: skip
# only these go on to 2018-2021: the rest failed
JUDGED = ("MS-01 base", "OF-03")
VARIANTS = [v for v in PRICED if f"{v.thesis} {v.name}".startswith(JUDGED)]
DIFFS = (
    ("MS-01 main: one tick, no news, to the close", "MS-01 base: all touches of -10%, no news, to the close"),
    ("MS-01 main: one tick, no news, to the close", "MS-01 control: wide, no news, to the close"),
    ("MS-01 law: one tick, 60 minutes", "MS-01 control: wide, 60 minutes"),
    ("MS-01 control: placebo -9%, one tick, 60 minutes", "MS-01 control: placebo -9%, wide, 60 minutes"),
    ("OF-03 main: 8% under the open, locked by the gap", "OF-03 control: 8% under the open, not locked"),
)  # fmt: skip
