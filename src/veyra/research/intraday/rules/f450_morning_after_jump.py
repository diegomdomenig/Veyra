"""F450 (round 6, family "locks", second batch): what SH-10 is, and SH-04, SH-06, LD-12 in one pass.

SH-10 (F407, as repaired: up 8% from open to close yesterday, 2% or more higher before today's open, any news, the five
largest gaps of a session, sold in the opening auction, out in the closing one, own industry fund) made 93.8 at
5.6 on 2012-2017. The aim here is to learn what earns that, not to better it: the list isn't changed, no cell below
replaces it. Story: the evening reader of the winners' lists buys the open; by day somebody sells to him.

Known before this was written: SH-10's results of F407 with their cuts by gap, jump, price and fund, and that 67 of
its 513 trades are S-01's (F304, risers noticed yesterday). So the forecasts for the dose above 8% are no blind ones.

1. S-01 in other clothes? SH-10 without S-01's names; S-01 cut at a gap of 2%. Forecast: 85 without the shared
   trades; S-01 40 with the gap, 15 without. It is S-01 if the rest earns under half of the whole.
2. The dose: a grid of names up 4% or more, jump 4-8, 8-15, over 15% by gap under 0, 0-2, 2-5, over 5% (``jump``,
   ``step``); a session is five names at most in a cell. Forecast: 15 / 70 / 110 by jump, 5 / 15 / 45 / 180 by gap.
   The story wants both to rise; a gain that sits in one corner only is a corner, not a dose.
3. The mirror: down 8% yesterday, 2% lower this morning, bought (``fell`` 1) against the same gap without a fall (0).
   Forecast 40 against 0. If it earns as much, this is a two-day reversal and the winners' list is not the reason.
4. When: to 10:00 forecast 40, to noon 65 (whole day 94). The night before: names up 8% at 15:40, bought in the
   closing auction, sold in the opening one, forecast 15 at 4; with the grid's day leg whatever the gap it would
   be one round: with the crowd by night, against it by day.
5. Honest: ranks 1-1000 over $10, not on the threshold list, not in the top tenth by fails to deliver over shares or by
   short interest (known from 2018; before it the short share of off-exchange volume stands in). Forecast 50.

SH-04, the scar. SPY fell 0.4% and is back to within 15% of the fall; what still lacks 1.5 deviations and was sold on the
tape while SPY fell (weight by net selling) has lost its reason. Control, changed from the thesis's quiet days: names
as far behind in the same minutes without that selling, because the claim is about the tape. Forecast 7 at 7
against 4. Dead under 6 or not 3 above the control.
SH-06, the echo. S moves 2% net of its fund without news; P, tied to it, follows later by one deviation net of its fund.
P's tape balanced (marked, not traded) against one-sided; faded to the close. Without the thesis's table of last
year's echoes: its fallback, 0.66 x correlation, over 0.35. Forecast 3 at 5 against 2; the difference is the
result, whatever its sign.
LD-12, the lone riser. Up three daily deviations and 5% since the open without news, text peers flat (``lone`` 1) or
risen too (0, the control); sold. Forecast 14 at 14 against 10. Dead under 1.3 times the control or under its cost.

Results 2012-2017 (13 variants priced once, none changed after; the cuts are of priced trades). SH-10 is a fade of the
opening gap that needs yesterday's rise under it, and two thirds of its gain come from its 140 gaps over 5%.
1. Not S-01: 81.8 at 5.6 without its names (446 trades, t 3.1, 56.8 without the six best days). S-01 (23.9 at 5.2)
   doesn't care about the gap: 26.9 over 2%, 22 below it (difference t 0.6); forecast 40 against 15, wrong.
2. The gap has a dose, 3 / 15 / 50 / 112 (forecast 5 / 15 / 45 / 180). The jump alone has none, 17 / 17 / 74, only with
   a gap of zero or more, 24 / 45 / 88. At gaps of 2-5% its size doesn't matter (51 / 48 / 42), over 5% it does
   (60 / 205 / 299, on 349, 127 and 35 trades). Jumpers that don't open higher earn nothing (-7).
3. No mirror: 19.2, t 0.5, -13.1 without the six best days. The same gap without a fall goes on falling (-35.7 bought,
   t -5.5), so the difference is 55, t 1.6: a pull back up may be there, a trade isn't.
4. Earned all day: 19.4 to 10:00 (t 1.1, about its cost), 58.8 to noon, 93.8 to the close. The night before loses, -9.3
   at 5.6 (t -2.1): there is no round trip with the crowd by night.
5. Honest: 82.7 at 5.5, but 140 trades, t 2.6, 42.9 without the six best days, and 2015-2016 give nothing.
SH-04: 20.5 at 8.1 (t 2.8, 8.7 without the six best days), control 14.1 at 7.5; difference 6.4, t 0.9. Above its line,
but names behind come back whether sold or not: the scar isn't shown. SH-06 dead: -5.3 against -1.0. LD-12 dead as
told: lone 29.9 at 13.9, herd 43.9 at 11.1. All its risers together, sold: 34.2 at 13.1 (1,417 trades, t 5.2, 27.2
without the six best days, no year under 19).

Bars for 2018-2021, set after 2012-2017 had been seen. SH-10 keeps the bar of F407. Here: without S-01's names at least 35
gross; the grid's gaps over 5% above those of 2-5%, and these above 0-2%; the honest version at least 35 and above
zero without its six best days, before any borrow fee. SH-04 at least 12 and 3 above its control. LD-12, both kinds
together (an after-thought: the thesis was the lone one), at least 20 gross and above its cost without the six best
days. No bar for the mirror, the night before, 10:00, noon and SH-06.

Outside ``Data``: fails and short interest by publication date, short volume the evening after (read in F224 and
``_levels``); ``_jumps6`` was read twice for look-ahead."""

from . import Spec, Variant, partial
from . import _jumps6 as J
from .f35_residual_reversion import own
from .f407_jumps_sold import own_fund

MOO, OUT = Spec(entry="moo"), Spec(exit="minute", at=390)


def _fund(D, fn):
    return own_fund(D, fn(D))


def V(thesis, name, fn, spec=MOO, hedge=_fund, **kw):
    fn = partial(fn, **kw)
    return Variant(thesis, name, partial(hedge, fn=fn) if hedge else fn, spec)


REST = "1. without S-01's names"
SOLD, NOT = "names sold on the way down", "control: as far behind, not sold"
MARKED, TRADED = "balanced tape, faded", "one-sided tape, faded"
VARIANTS = [
    V("SH-10", REST, J.morning, without=True),
    V("S-01", "1. its names, gap beside them", J.noticed_gap, hedge=own),
    V("SH-10", "2. grid: up 4% or more, every gap", J.grid),
    V("SH-10", "3. mirror: 2% lower, after a fall and without one", J.mirror),
    V("SH-10", "4. out at 10:00", J.morning, Spec(entry="moo", exit="minute", at=30)),
    V("SH-10", "4. out at noon", J.morning, Spec(entry="moo", exit="minute", at=150)),
    V("SH-10", "4. the night before, bought", J.evening, Spec(entry="moc", exit="open", days=1)),
    V("SH-10", "5. honest: shares to be had, over $10, ranks 1-1000", J.morning, honest=True),
    V("SH-04", SOLD, J.scar, Spec(), None),
    V("SH-04", NOT, J.scar, Spec(), None, sold=False),
    V("SH-06", MARKED, J.echo, Spec(), own),
    V("SH-06", TRADED, J.echo, Spec(), own, balanced=False),
    V("LD-12", "risers since the open, lone and in a herd", J.lone_riser, OUT),
]
DIFFS = [(f"SH-04 {SOLD}", f"SH-04 {NOT}"), (f"SH-06 {MARKED}", f"SH-06 {TRADED}")]
