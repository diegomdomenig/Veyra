# Critique of "macro": truth and novelty

*Independent critic, 2026-12-22. (M) = table of tested variants 2012-2017, (T) = a count from the talk, (V) = daily volatility I measured on 2012-2017 (no return after an event), (G) = my guess, (R) = arithmetic on these. No look at the trade store, no back-test.*

## Four objections to the whole list

1. **The prize of the twins is far too large.** LK64 and LL57 ask for a split of two daily deviations. For close twins one is about 100 bp (V), so they trade 200 bp or more and get back 10 (M): about 5%. MX-01 trades a median split of 34 bp and expects 12: **36%**. At LK64's share it earns 2. Lone jumps of 6-8 units return 1.2-2.1 (LL83, M). A five-minute split may return a larger share than one made in hours, but seven times needs evidence.
2. **The control that belongs to the story is missing.** The claim is "the minute proves innocence". The control tests the *habit*, not the minute. Nobody compares with the same split of the same pair in an *ordinary* minute.
3. **Half the list can't be decided.** Errors over 2012-2017 (R from V): MX-02 14 bp (kill at 8), MX-04 17 (kill at 8), MX-06 about 5 (kill at 3), the vetoed days of MX-07 7. Event notes need graded rules on more days, not stricter triggers on fewer.
4. **The list breaks its own law.** "Nobody catches up" is the area's best finding, yet MX-04 and MX-10 are catch-up trades. MX-06 says utilities know before the bond, MX-10 says utilities learn after it. MX-10 also fails the list's own ruler R5 (8 bp missing, three times its cost is 9).

**Same trade twice:** 01, 08, 11 (one law); 03 = SH-04 = RG-09; 09 = SH-12 (ET-10 is a cousin); 07 = TR-13.

| id | verdict | score | gross / cost / trades a year (G) |
|---|---|---|---|
| MX-01 | repair | 6.5 | 5 / 6.5 / 140 |
| MX-02 | repair | 6.5 | 8 / 5.5 / 130 |
| MX-03 | repair | 5.5 | 5 / 4 / 500 |
| MX-04 | repair | 4 | 5 / 4.5 / 40 |
| MX-05 | repair | 5.5 | 5 / 1.7 / 20 |
| MX-06 | repair | 4.5 | 2 / 1 / 40 |
| MX-07 | drop (into TR-13) | 3 | 4 / 1 / 65 |
| MX-08 | drop (into MX-01) | 3 | 3.5 / 6 / 3,700 |
| MX-09 | drop (into SH-12) | 3 | 2.5 / 0.7 / 14 |
| MX-10 | drop | 2 | 1 / 3 / 20 |
| MX-11 | drop (into MX-01) | 3 | 5 / 7 / 12 |
| MX-12 | drop | 2.5 | 5 / 4 / 60 (6 bets) |

## Idea by idea

**MX-01 Twins at nobody's minute: repair, 6.5.** The loser is credible: a market order into an empty book, and we need no speed. The habit filter is the most original thing in the file. Faults besides the prize:
(a) The control mixes splits *with* the habit and pairs with under three earlier splits. A young pair is unknown, not exposed.
(b) The opposite story is as good: a pair that parts *against* its habit has changed, and somebody knows why.
*Repaired:* trigger and habit filter as written, split at least 45 bp instead of 20 (seven times the cost); three controls, each alone: with the habit; young pairs; **the same pairs with the same split in units in bars where SPY moved under one unit**. The third decides. Report the *share of the split that returns* after 5, 30, 60 minutes and at the close, not only bp. Dead if that share isn't at least 1.5 times the ordinary minute's. Report the 20 bp threshold beside it.

**MX-02 Refiners: repair, 6.5.** A real mechanism and a loser with a name (the energy basket). EV144 and LL91 were never run, so it is new. Objections:
(a) A slope of .7 over the day against 1.39 in the bar doesn't prove that the bar goes back. The day's slope averages *all* oil news. In an inventory report crude and products usually draw together, which is good for refiners: they may have *earned* 1.39. The talk saw this; the file doesn't say it.
(b) The filter turns 113 days into 66. Refiners against XLE swing 105-193 bp from open to close (V): error 14, t under 1 at the expected 12.
(c) "Less the mean of four weeks" isn't a surprise.
(d) By the talk's own regression crude adds nothing once XLE is in. The trigger should be XLE's bar, not USO's.
*Repaired:* main = every report week, XLE less SPY beyond 2 units in the 10:30 bar, refiners moved along, size proportional to the bar. The identity only as a split into two halves, reported, never as a gate. **Large sample for the same law:** the file says .92 over *any* five minutes against .67 over the day. So run it on every XLE bar beyond 5 units from 10:00 to 15:00, without a report. If those don't come back, the slope argument is dead and with it R2. Run it *before* the EIA file is built.

**MX-03 The round trip: repair, 5.5.** The best sentence of the list ("beta times zero is zero"), but three areas have it. SH-04 adds the tape, RG-09 the flow and the next close. Relatives warn: TS59 (after a dip) -0.1; LL79 2.0 to the same close (M). PF6 points the other way too: fades pay when the market *has* moved (7.6), and after a round trip it hasn't.
*Repaired:* one table under SH-04's number: SPY's round trips both ways, names cut by (i) hole only or not, (ii) tape. MX-03 contributes cut (i) and its two controls. Judge by days (27 a year). Dead if hole only isn't 3 bp above the same displacement without a round trip.

**MX-04 Noon at the crop report: repair, 4.** New, and the names passed a blind sort. But the nearest tested rule failed with the *wrong sign*: users of oil who hadn't moved, -17.4 (t -3.2) to the next close (LK58 at 1.5 deviations, M; 0.8 at 2.5). The missing 25 bp mixes yardsticks: the day slope is on corn, the bar is fertiliser, and good news for fertiliser (more acres) isn't always dear feed. The basket swings 114-143 bp from open to close (V), so 35 noons carry an error near 17.
*Repaired:* no trigger. All 70 or so noons, position against the fertiliser bar in units, capped at 3. One number: the slope of the later return on the bar, beside the same slope on all other noons. It can't decide anything alone.

**MX-05 The bank scare: repair, 5.5.** A tested loss turned round. LL97's authors told the opposite story just as well, so the story predicts no sign. Against it: following financials against defensives from 15:40 to the next open made +0.3 (LL103, M), so the *night* hands nothing back there; index funds after a weak day 4.2 by the open (TS4, t 1.3, M). The gain may sit in the next *day*, which the rule doesn't hold. And a fault: the trigger can fire at 10:45, the trade is at 16:00. By then the banks may have healed and there is no fear left to insure.
For it: cost 1.7, a real loser (insurance is bought dear every time), a quick test.
*Repaired:* same trigger, but at 15:45 the banks must still be at least half as far below as at the trigger; healed cases are the control inside the trade. Report next open, 10:30 and next close side by side, all fixed now. Dead if "still open" isn't twice "healed".

**MX-06 The jury on yields: repair, 4.5.** An unusual direction and a cheap instrument. But the four votes are two: XLU with IYR, KRE with XLF. That is a risk switch, which can turn without yields. Slopes that grow with the horizon also arise when a fund trades in coarse ticks (their own R3) or when both follow a third thing; that doesn't say *who waits*. LL87's reverse (small caps lead credit) lost 1.0 (t -1.8, M).
*Repaired:* graded. At 11:00, 12:00 and 13:00: jury score (mean of the four in units) less TLT's score; trade TLT towards the jury when the difference is over one, one trade a day, out at 15:00. The cyclical jury as control. Some 40 days a year (G). Dead under 2, or if XLI, XLB, XLK, XLY do as well.

**MX-07 Bond day with a veto: drop, 3.** TR-13 is the trade. The veto removes 25 days of 418: even if they lose 10 bp, the mean rises by 1, and their own error is 7. Give TR-13 one line instead: its mean by jury score.

**MX-08 The difference is noise: drop, 3.** By its own numbers 7 against 6. Its Fed half was nearly tested and lost 3.3 (LL18, M). The other half is LL64's 4.2 (t 1.6, M); 7.5 is the better one of two cuts. Its one use is the family's only large sample: SPY-jump bars against ordinary bars, same residual in bp, share returned. Run it as a table of MX-01, without a position.

**MX-09 Credit doesn't answer: drop, 3.** SH-12 asks the same question with TLT, at 4 units, with 114 events a year instead of 14. Give it HYG's shortfall as a second, graded witness, and the remark that TLT is none. Fading shocks in ETFs has paid little so far (TS11 0.4, falls only 3.3 at t 1.4, M).

**MX-10 The creep: drop, 2.** LL85 is its parent: 0.1 in 45 minutes, -0.8 to the close, t under 1 on 1,523 trades (M). Seven smaller slopes "none significant" on the same days are one observation, not seven.

**MX-11 Twins at the oil minute: drop, 3.** Twelve trades a year, none in two of six years. The habit repeats in 79% of cases: at this minute splits are exposures, so the few that are left are the misjudged ones. One line in MX-01's table.

**MX-12 New homes: drop, 2.5.** "Sign unknown" is the definition of a story that predicts nothing. Six bets a year. It asks for a new panel before 2012 to choose a sign from 25-33 events, where chance alone gives |t| over 2 once in twenty. The tested relatives disagree: the fund +21.2 (t 1.7), its laggards -6.0 at 11:00 and +3.1 at the close (M). Not worth the build.

## The rules and findings
- **R3 (XLF is no yardstick for minutes)** is the most useful line in the file. Pass it to all areas.
- **R2** is a claim until the large sample of MX-02 is run.

**Order I'd test:** MX-02 on ordinary XLE bars (no build), MX-01 with the ordinary-minute control, MX-05, MX-03 inside SH-04.
