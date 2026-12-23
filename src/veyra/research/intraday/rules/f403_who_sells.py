"""F403 (round 6; FI-01 with FA-12, SH-02, LD-05, OF-01): which session falls come back, by who sells.

Base: PF45's falls (opened no lower than -3 / -4%, first touch of -6 / -8% from 09:45, over $10, no item of any
kind, bought five minutes later, closing auction, sector ETF at beta). Every label is known when we buy.

- **FI-01, the witness** (-6%, ranks 1-2000): an officer or director reported a purchase of $50,000 or more in the
  30 days before. He would not have bought before a fall with a reason. Control: the same falls without one.
  Forecast 25 against 18 at 16. Dead if the witness doesn't lead in both halves of the ranks.
- **SH-02, the industry breaks** (-8%, ranks 1-1000): the fourth or later name of its 3-digit industry (ranks 1-2000,
  news or not) to touch -8% that session: a fund that must sell by the bell sells what it holds. Drug
  developers are hedged with XBI and oil producers with XOP at their own 60-session beta, the others as before.
  Control: the first three, same hedge. Forecast 35 against 25 at 18. The herd is dead under zero; the hedge is
  dead if the variance of the days falls by less than a fifth.
- **LD-05, the lone faller** (-6%, ranks 1-1000): the opposite story, a single holder. Median of at least four text
  peers down less than a quarter as far (against the market). Control: the peers fell too. Forecast 25
  against 15. FT32 speaks against it. One of the two stories must lose.
- **OF-01, the seller has left** (-6%, ranks 1-1000, not locked): decided 15 minutes after the bucket of the touch, by
  net sweeps in between over signed volume. Bought unless they are under -4% (still selling). Control: still
  selling, bought the same minute. The turned ones are already dearer: judged at equal price moves since the
  touch, in bands, from the saved trades. Forecast 20 against 12 at 12. Dead under 8 at equal price, or if
  buying all of them after five minutes is as good.

**Result on 2012-2017.** FI-01 failed: witness 15.5, none 18.9; the witness leads in neither ranks 1-500 (-4.5) nor
clearly beyond. LD-05 failed: lone 22.8, peers down too 18.7 (t 0.6). OF-01 failed: still selling 21.5, not selling any
more 13.9; at equal price moves the sign changes from band to band. SH-02: with its own fund as hedge the herd earns 14.8, the first
three 31.5: herd dead. But with the *sector* fund the herd earns 57.5 (t 2.9, cost 14.4) and the first three 34.1:
what comes back is the industry (XBI against XLV), not the names within it. The fund hedge cuts the deviation of the
days of drugs and oil by 43% and more than half of the gain.

**Bar for 2018-2021, set after 2012-2017 had been seen:** SH-02 ``sector fund as hedge``: at least 40 gross, 18
without its six best days, and over the first three. It rests on 124 days (19.2 without six): undecided now."""

from . import Spec, Variant
from ._falls6 import LIQUID, QUIET, P, pl

SIX = {"lvl": 0.94, "above": 0.97}
SW = SIX | {"sweeps": True}
HERD, WITNESS = pl.col("herd") >= 3, pl.col("bought")
LONE = pl.col("peers") < 0.25
FREE = LIQUID & QUIET & ~pl.col("held") & ~pl.col("locked") & pl.col("sweep").is_finite()
SELLS = pl.col("sweep") < -0.04
FUND, M = {"hedge": "fund"}, {"minutes": True}

PRICED = [
    Variant("FI-01", "base: -6%, ranks 1-1000", P(q=LIQUID & QUIET, **SIX), Spec(), **M),
    Variant("FI-01", "main: -6%, an insider bought in 30 days", P(q=QUIET & WITNESS, **SIX), Spec(), **M),
    Variant("FI-01", "control: -6%, no insider bought", P(q=QUIET & ~WITNESS, **SIX), Spec(), **M),
    Variant("SH-02", "main: -8%, fourth or later of its industry", P(q=LIQUID & QUIET & HERD, **FUND), Spec(), **M),
    Variant("SH-02", "control: -8%, first three of the industry", P(q=LIQUID & QUIET & ~HERD, **FUND), Spec(), **M),
    Variant("SH-02", "fourth or later, sector fund as hedge", P(q=LIQUID & QUIET & HERD), Spec(), **M),
    Variant("SH-02", "control: first three, sector fund as hedge", P(q=LIQUID & QUIET & ~HERD), Spec(), **M),
    Variant("LD-05", "main: -6%, the peers did not fall", P(q=LIQUID & QUIET & LONE, **SIX), Spec(), **M),
    Variant("LD-05", "control: -6%, the peers fell too", P(q=LIQUID & QUIET & (pl.col("peers") >= 0.25), **SIX), Spec(), **M),
    Variant("OF-01", "main: 15 minutes later, not selling any more", P(q=FREE & ~SELLS, **SW), Spec(), **M),
    Variant("OF-01", "control: 15 minutes later, still selling", P(q=FREE & SELLS, **SW), Spec(), **M),
]  # fmt: skip
# only these go on to 2018-2021: the rest failed
JUDGED = ("SH-02 fourth or later", "SH-02 control: first three, sector")
VARIANTS = [v for v in PRICED if f"{v.thesis} {v.name}".startswith(JUDGED)]
DIFFS = (
    ("FI-01 main: -6%, an insider bought in 30 days", "FI-01 control: -6%, no insider bought"),
    ("SH-02 main: -8%, fourth or later of its industry", "SH-02 control: -8%, first three of the industry"),
    ("SH-02 fourth or later, sector fund as hedge", "SH-02 control: first three, sector fund as hedge"),
    ("LD-05 main: -6%, the peers did not fall", "LD-05 control: -6%, the peers fell too"),
    ("OF-01 main: 15 minutes later, not selling any more", "OF-01 control: 15 minutes later, still selling"),
)  # fmt: skip
