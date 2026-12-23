# Critique of w3_bell: truth and novelty

*2026-12-23, independent critic. 2012-2017 only, no return after an event looked at. "Counted" = my flow counts from `a_clean.parquet` (2014-17, ranks 1-1500, habit 1 or more, uneven cents, 10 retail prints at midday; item = a story before the bell only; no cluster or pilot filter). Errors come from t-values of the nearest tested rule.*

**As a whole.** Honest and thin. The column carries something that the retail share and volume don't. But the sentence the list hangs on is half true, and the returns next door have the other sign.

| id | verdict | score | gross / cost | a year |
|---|---|---|---|---|
| RB-01 | repair | 7 | 5 / 9 | 455 |
| RB-02 | repair | 6.5 | 12 / 5.4 | 365 |
| RB-06 | repair (without the queue) | 6 | 22 / 10 | 190 |
| RB-04 | repair (inside RB-01) | 5.5 | 7 / 6.5 | 510 |
| RB-03 | repair (a table, no omission) | 5 | 24 / 5.2 | 1,150 |
| RB-10 | repair | 5 | 0 / 0 | 0 |
| RB-05 | drop | 3 | 7 / 5.5 | 220 |
| RB-08 | drop (into RB-03) | 3 | 6 / 7 | 140 |
| RB-07 | drop (into RB-01) | 2.5 | 3 / 8 | 260 |
| RB-09 | drop (RT-02 has it) | 2.5 | 5 / 4.7 | 440 |

## What I counted
Gaps up over 1 night and 1.5%: public's net buying 10:30-13:30, long less short queue, matched on the first ten minutes' retail surge and imbalance and on the gap.

| | silent | with an item |
|---|---|---|
| all | +0.045 (error 0.006) | +0.027 (0.005) |
| gap 1-2 nights | +0.028 | +0.034 |
| gap 2-3 | +0.055 | +0.059 |
| gap over 3 | **+0.098** (0.016) | **+0.016** (0.007) |
| 2014 / 15 / 16 / 17 | .076 / .040 / .034 / .024 | .037 / .038 / .010 / .015 |

1. **The column is real:** rank correlation 0.14 with the opening retail surge and with the auction's surge.
2. **"With a reason it is spent" is false below three nights.** The law lives in gaps beyond: 263 silent long queues in *four years*.
3. **It fades to a third by 2017.** 2018-2021 will judge it.
4. **Silent gaps down: nothing** (-0.005, error 0.005).

**Returns nearby disagree.** EV21 *sold* silent gaps up in names noticed yesterday: 23.6 / 4.9, by crowd 1 / 11 / 32; CR-04's busy silent ones, sold, 43.5. Only PF8 speaks for the list (bought before the bell, no news: 14.8 / 2.3 at 10.0). I guess that 0.05 of the public's prints pushes a price by 1-3 bp; forecasts of 8 to 14 don't follow from the flows.

**Contradiction.** Finding 1: the queue "stands *in* the print, it does not push it". Yet RB-02 and RB-09 are paid by tomorrow's queue pushing the print at our exit. Only the unmatched rest sent to the auction can pay, and nobody measured it.

**Not repeatable now.** `q27` to `q30` read `BP_*`, `B_10`, `B_13`, `B_parts`, `B_rok`; none is in the folder.

## RB-01 The gate: repair, 7
- **Objection.** It can't be a gate. At 3.5% residual a trade, the error of silent less item is about 9, not 5: a true 10 fails its line more than one time in four. Gaps down carry no flow signal and dilute it.
- **Repair.** Gaps up only; gaps down are the placebo. One slope on log(1 + q), in units of volatility, matched on gap, early surge and *imbalance*. Exits: closing auction, next open. Silent against item is read at gaps over 3 nights and only reported. Close the column if the silent slope has t under 1.5 or the wrong sign. Show the level beside EV21's names: a long queue that merely loses less is no purchase.
- **Nearest:** PF8, EV21, TS38. New.

## RB-02 Tonight's buyers were in line this morning: repair, 6.5
- **Objection.** 78% of the long-queue nights have an item, where their own law says "spent"; PF39 with news is worth about 5.8 (from 10.6 and 21.1). The silent part (81 against 196 a year) has an error near 17 for a difference of 12. A queue has no side: tomorrow's line may be buyers getting out.
- For it: no new cost, a parent with t 4.9, next-day flow +0.16 against +0.08.
- **Repair.** One slope over all 3x nights, inside thirds of gap share and silent or item. Rival: today's retail imbalance after 13:30; if that sorts as well, drop the queue. A weight, never a cut. Count with RT-05 (same nights) as one try.
- **Nearest:** PF39, P5-07, S-05, RT-05.

## RB-03 Don't sell what was already queued for yesterday: repair, 5
- **Objection.** Its own forecast loses money. 1,150 trades at 23.9 less 920 at 26 leaves 15.5 for each omitted name, 10 *after cost*: some 2,400 bp a year given away, and 15.5 is over its own kill line. The sign is doubtful: long queues mean rises in the gap, and EV21 pays more where the crowd is thicker.
- **Repair.** Omit nothing. On S-01 and EV21: slope of the open-to-close short on this morning's queue (against the habit before the rise, which is RB-08) and on yesterday's. The cleanest test of "names sag because successors stay away". Omit only what makes under 5.2.
- **Nearest:** S-01, S-05, EV21.

## RB-04 Loud mornings, ranked by who had waited: repair, 5.5
- **Objection.** RB-01's trade on a subset, half an hour later, and on the wrong side of EV21, whose names still fell after 10:30 (16.5 of 23.6 done).
- For it: counted, the queue adds most here. In the quarter with the strongest early buying, midday is +0.134 after a long queue, +0.037 after a short one.
- **Repair.** Match on early imbalance and surge, not on return alone. Ranks 1-500 main (cost about 5). Day and night legs apart: if only the night pays, it is PF39 with a dearer entry.
- **Nearest:** PF8, TS38, F-05.

## RB-05 The crowd's dip: drop, 3
- **Objection.** A slope of 6 with an error of 11 can't be seen, and a count from 09:35 has to sort a trade at 13:00 on flows of +0.17 against +0.11. "The large seller finishes" is assumed. RT-04 asks the better question at the same minute, on more stretches. Keep q there as a column.
- **Nearest:** PF23, FL74, TS75, RT-04.

## RB-06 A second unit where the public bids: repair, 6
- **Objection.** The queue adds nothing: four years can't decide it (they say so), and gaps down show no flow difference. The cut that matters isn't used: ST-02 makes 69.5 with an item, **9.8 without**. The bid is NI-01, whose slope was 28 in places 1-10 and **-5 in 11-20**. And why pay 10 when the auction costs 5.4? Only where the auction is too small (F453: orders cut in 57% of trades beyond rank 1000).
- **Repair.** No queue, no queue cleaning, all six years. ST-02's names *with an own item*, not locked, public net buyer 09:30-10:00: sell a unit at 10:00, closing auction; next open as a column. Control: public selling. Places 1-10 and 11-20 apart. Dead under 18, or under 10 above the control. About 190 a year by older ratios, not counted.
- **Nearest:** ST-02, NI-01, CF11b. Execution of a known trade, not a cause.

## RB-07 The queue with a reason is spent: drop, 2.5
- **Objection.** The premise fails: with an item a long queue is still followed by *more* midday buying (+0.027). Gaps up bought make -2.0, upgrades from the open +3.2, EV72's fade 5.7 / 1.6: nothing to sell at a cost of 8. RB-01's item half answers it for free.

## RB-08 The empty bus: drop, 3
- **Objection.** RB-03's short side, later and dearer. The nearest relative is dead: PF14 (attention gone, sold) 0.5 / 0.2, without news 2.5. Their flows say that nobody sells. Error 14, forecast 10 at 7.

## RB-09 The name's own reinvestment: drop, 2.5
- **Objection.** RT-02 is the same idea with a better meter: the pay-date auction's own surge repeats at 0.39 and exists since 2012; a long queue repeats in 24% against 15%. Its own kill line says dead if that sorts as well. Retail share already splits the night 19.5 against 0.9 (yields over 1%). Give `op_n` to RT-02 as a column.

## RB-10 The robot, the wall and the clock: repair, 5
- **Objection.** The 20-share rule cuts by price. Counted, mornings with `op_n` of 5 or more that it sets to zero: 6% under $20, 24% at $100-200, **79% over $400**, where the median ticket is $8,800. Such names drop out or look falsely empty.
- **Repair.** Cut tickets under a quarter of the name's own 60-day median *in dollars*, on cluster mornings only; set them to missing, not zero. The clock rule is right: keep it for every reader of `op_*`.

## Order
RB-10's repair; RB-01 with 04 and 07 inside; RB-02's slope; RB-03's table with 08. RB-06 apart. If the slopes of RB-01 and RB-02 are both flat, close `op_*`.
