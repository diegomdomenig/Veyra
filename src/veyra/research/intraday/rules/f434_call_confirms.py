"""F434 (round 6; EA-01, TR-08; TR-07 is a cut of the same trades): which results calls keep moving the price.

Story. A call held in the session moves the stock; those who listen trade during it, more read about it afterwards. NE1
followed the first 45 minutes to the close: 16.4 at 10.2 (t 4.0), but 4.7 in ranks 1-1000. FT4 found that a call *against* the
move since the last close leads nowhere (-1.8). So the calls that say the same as the day should carry the gain, and
more so where competitors, who did not speak, moved the same way in the same minutes (a nod).

Rule. Results out before 09:25, call from 09:30 to 14:00 with a printed time; the sector-relative move of its first 45 minutes at
least one unit (a normal move of that time of day). Main EA-01: the move from the last close to the call was at least one unit the
same way. Enter 45 minutes into the call at market, out in the closing auction, sector hedge.
TR-08: the same, and the three closest text peers without news moved the same way by over 0.3 unit on average.

Editor's choices. The truth critic's definition of the day (last close to call, FT4's) and minute 45, because those were the
tested numbers; the thesis's gap and its minute 30 are a column and a variant. The placebo hour is dropped: too few calls and half of them in
the wait before the call. TR-08 sits on the same trigger (its two units instead of one: a cut).

Control. Reporters whose call was over by the open, same agreement test, clock drawn like the calls'. For the nod: three names drawn
from the industry. Everything else is read from the columns of the base, as one two-by-two table (day x nod).

Forecast 13 at 10 (all ranks), nod 20 at 10. Kills EA-01: main less control under 7, or ranks 1-1000 under their cost.
Kills TR-08: nod less no nod inside the confirmed calls at or below zero, or drawn names do as well.

Seen in 2012-2017 (nine variants priced; the control at minute 30 and "does not contradict" were added after the first seven):
base 9.8 at 10.0; confirmed 21.4 at 10.4 (t 3.8), after 30 minutes 32.7 at 10.5 (t 5.2; ranks 1-500 24.7, 501-1000 20.2), controls -8.0 and
-3.8. The nod fails: 26.8 against 30.3 with drawn names.

Bar for 2018-2021, set after 2012-2017 had been seen. The entry after 30 minutes, which was the thesis's own rule, carries the
decision: at least 14 gross, at least 10 more than its control (call over, after 30 minutes), and ranks 1-1000 together
over 8. The main at 45 minutes is reported beside it: over its cost. TR-08 has no bar: dead."""

from . import Spec, Variant, partial, sector
from . import _calls6 as K


def V(**kw):
    return sector(partial(K.first45, **kw))


DAY = Spec()
VARIANTS = [
    Variant("LK50", "base: every call over one unit, with all columns", V(wide=True), DAY),
    Variant("EA-01", "main: the call confirms the day", V(day="with"), DAY),
    Variant("EA-01", "control: call already over, same test", V(day="with", who="early"), DAY),
    Variant("EA-01", "after 30 minutes of the call", V(day="with", wait=30), DAY),
    Variant("EA-01", "control: call already over, after 30 minutes", V(day="with", wait=30, who="early"), DAY),
    Variant("EA-01", "the call does not contradict the day, after 30 minutes", V(day="not against", wait=30), DAY),
    Variant("EA-01", "nothing had moved until the call", V(day="quiet"), DAY),
    Variant("TR-08", "main: confirmed and the peers nod", V(day="with", nod="peers"), DAY),
    Variant("TR-08", "control: confirmed and names drawn from the industry nod", V(day="with", nod="random"), DAY),
]  # fmt: skip
DIFFS = [
    ("EA-01 after 30 minutes of the call", "EA-01 control: call already over, after 30 minutes"),
    ("EA-01 main: the call confirms the day", "EA-01 control: call already over, same test"),
    ("TR-08 main: confirmed and the peers nod",
     "TR-08 control: confirmed and names drawn from the industry nod"),
]  # fmt: skip
