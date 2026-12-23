# Critique of "attention": practice

*2026-12-22. Independent critic. Events and costs on 2012-2017, no returns computed, no look in the trade store. "Model" is the half-spread by name, day and half hour
that the tests charge, with impact for $25,000, fees and 1 bp of hedge.*

## Four faults that run through the file

1. **Costs are too low where the event is violent.** The brief's table has median spreads and no impact; the tests charge impact on every marketable leg.
   Mean model cost of the counted events, thesis in brackets: AT-01 16.0 [6-7], AT-02 11.9 [7], AT-05 6.9 [4], AT-06 12.2 [6-9], AT-04 6.5 [6]. PF45 paid 12.6-13.5 for the same reason.
   Without impact: 7.8, 6.8, 4.7, 7.2 and 4.6.
2. **"Leaving at 15:45 is nearly free" is wrong.** For an average name in ranks 1-1000, 10:30 to 15:45 costs 10.0, to the closing auction 7.3. Use the auction unless the story forbids it.
3. **"Thirty days no calendar shows" is wrong.** Outside 20-31 December and early closes there are 32 empty days at 10:30, in runs. Twelve lie in August, six in the week or so before
   Memorial Day, four around Easter, two each around Presidents' Day and Thanksgiving, then Columbus Day and 2 January. Four remain. At 15:40 some are only a panic wearing off
   (24-27 October 2014: 0.77-0.79 of the 20-day norm, 1.07-1.10 of the 120-day norm).
4. **Controls that can't decide.** The ticket control of AT-01 has **27** events in six years.

## Verdicts

### AT-01 The audience has bought: REPAIR, 6
- **Numbers.** 328 events reproduced (33/81/53/59/39/63 by year); 91% have trusted retail marks, so 50 a year. Cost 16.0 mean, 13.4 median; about 24 at $100,000, so the stated capacity is wrong.
  At the median sigma the standard error is about 9 bp.
- **Objection.** 22 bp is generous. PF26 (five-deviation moves in an hour) made 11.0, PF45's mirror 19.8 after 8%, TS45's bursts fade by 2.2, PF14 (retail peak passed) 0.5. I expect 12. The decisive control, tickets with the same move,
  has 27 trades and a standard error above 20. TS76 is missing among the neighbours.
- **Timing** is clean.
- **Repair.** Ranks 201-1000, over $10, out in the closing auction. Main control: the 346 quiet retail bursts with the same move that aren't an audience. Second control: same move and clock without a retail burst.
  Tickets are reported only. Kill if audience minus other bursts is under 8.

### AT-02 They all sold, and nobody else went on: REPAIR, 6
- **Numbers.** 1,208 events before the sweep condition, on 773 days; with it and 40 sells 413, reproduced. 110 a year from 30 sells is plausible. Cost 11.9.
- **Objection.** The parents don't carry over. PF45 and TS60 need a fall of 6-10%; here the stock is typically only 1.9% down on the day, and 117 of 1,208 are beyond 8%. PF26's bought falls (12.8) are the honest relative.
  In rank 912 a gross of 12 is eaten.
- **Repair.** Ranks 1-1000, over $10, from 30 sells, sweeps as written. Control: same 35-minute fall in sigmas, same clock, no retail burst. Report beyond -8% apart, so that PF45 can't pay for it.

### AT-03 The empty desk: REPAIR, 6
- **Objection.** Few clusters (fault 3), and a cost of 10.0 to 15:45, not 5.5. The 12.2 it leans on comes from 19 half days in ranks 1-300.
  A pass on 32 days in about 18 runs would convince nobody, a fail would bury nothing.
- **Repair.** Run the 10:30 fade on **all** sessions and sort them by the roll call: under 0.80, 0.80-0.90, 0.90-0.95, 0.95-1.05, above; each split at a retail ratio of 1.1. The dose must rise step by step; the middle groups bring hundreds of days.
  Divide by the larger of the 20- and 120-session medians, so that a fading panic isn't absence. Ranks 1-500, out in the closing auction (12:45 on early closes). Kill: no monotone rise, or the step under 0.80 (without 20-31 December and early closes) earns under 8.
- Tradable on some 11 days a year; worth testing because the state can be laid over other rules.

### AT-04 The screen counts from yesterday: KEEP, 8
- **Numbers.** The count is too *low*: three clocks, first per name, 2.5 sigmas on both prices, over $10, gives 2,920 events, **487 a year** on 683 days. Two sigmas: 1,374. The ten busiest days hold 19%. Cost 6.5 is honest. Hidden cell: 714.
- **Objection.** The median stock is 4.3% down and only 22% are beyond 6%, where PF45 begins. 15 bp borrows PF45's number for a milder event; PF23's outer tail makes 5.6. I expect 9-10. The hidden cell opened 1.2 normal nights higher:
  without a story it may still be a failed gap.
- **Why keep.** Fixed clocks, no first touch, enough trades (standard error about 2-3), and a square in which one difference must be zero.
- **Clarify.** Sigma is the daily `sigma` for both prices; dividends as in `D.ret(None, t)`. Rule 201 doesn't matter for a buyer: report the 232 events beyond -9.5% as a separate line. Outside PF45's region the gross must beat 6.5.

### AT-05 The worst of the day: REPAIR, 4
- **Numbers.** 678 events, 113 a year, cost 6.9 instead of 4. The same-day comparison has 280 pairs and a standard error of 10-15 bp, so a kill at 5 bp is noise.
- **Objection.** Its own count says rank brings no visitors. Places 1-3 are the volatile names (median -5.1%).
- **Repair.** No trade of its own: in AT-04's 2-sigma table (8,246 events) add place among the 500 as a sort (1-3, 4-10, 11 and lower) within equal sigma. Places count all names, also those with news.

### AT-06 The encore: REPAIR, 6
- **Numbers.** The count took the gap from the opening print, which isn't known at 09:25. Only 55% of these mornings have a pre-market print by then. Seen at 09:25 the events fall by about 29%, to **40 a year**. 12% are under Rule 201 from the day before.
- **Objection.** Out at 10:30 costs 12.2 against 15. To the closing auction it costs 3.4, and EV21, the parent, earned more there (23.6 against 16.5).
- **Repair.** Closing auction is the main variant, 10:30 the second. Gap from the last pre-market price; no print, no trade; no names under Rule 201. First output: the share of events already in S-01 and EV21. If over two thirds are, it's a tilt and not an idea. With 240 trades the ticket control is hopeless; use other bursts.

### AT-07 The specialists are on the telephone: DROP, 3
- **Objection.** "Sharing three brokers" isn't a coverage list. In June 2014 every median caller has 40 links (the table's cap), they reach 971 of the names in ranks 1-1000, and only 15% lie in the caller's two-digit industry. The banker who covers both is not the *analyst* who covers both.
  Within the industry, name-hours with two callers fall from 4,848 to 475 in 2014: about ten pushes a year. With one caller perhaps 120, at a cost near 10 to 15:45 for a forecast of 8.

### AT-08 Limit-on-close on empty days: REPAIR, 4
- **Look-ahead in practice.** A limit set from the 15:45 price is too late for the 71% of names whose cut-off is 15:45; our engine drops them. FL12 and TS88 use 15:40 for that reason.
- **Numbers.** CF38's 67 fills a day cover all ranks; ranks 1-1000 have about half. So 340 a year, not 500; net 2 bp on ten days.
- **Repair.** Limits from the 15:40 price, roll call to 15:35, and not a rule but a cut: TS88 and CF38's control sorted by AT-03's steps.

### AT-09 Rest where nobody rests: REPAIR, 5
- **Objection.** The kill (3 bp better than normal days) can't be decided by 900 fills on 70 days that share shocks. Fills cluster when the market moves. Doubling the size before the effect is shown is backwards.
- **Repair.** LL77 in ranks 1-200 at its tested 2.5 units (60 fills a day), single size, sorted by the roll call at 10:00 in AT-03's steps; 3.5 units as variant. Judge by day. Report fills followed by a story within 30 minutes.

### AT-10 The empty industry: DROP, 2
- 6 gross at 6, by its own account a proof; the model charges 7.3. The repaired AT-03 gives the same proof from all sessions. Parents (TS58, FL85) are null.

### AT-11 Seen too late: DROP, 2
- The author found half the mechanism missing, and CF23 shows the wrong sign for gainers. What is left is TS90 cut finer: 6.1 to 10:00 at a cost of 7.3, and CF23's losers at 2.4. No route above cost.

### AT-12 The desks come back, industry by industry: DROP, 1
- 7 at 7 by its own account, 10 in the model (10:05 is dearer still). PF32 (4.5) is the likely explanation.

### AT-13 Never sell to one customer: DROP, 2
- **Numbers.** 861 tickets in six years, 499 in ranks 1-1000. Between 12:00 and 13:00 there are 79, against 56,332 trades of PF23 at 13:00: at most **0.14%**, not 2-5%. Only 7 come with the stock 6% up on the day, so PF45's mirror is untouched. A difference of 4 bp on such numbers has an error over 15.

### AT-14 Sell to the crowd, buy back from nobody: DROP, 3
- **Objection.** The parent already has a better exit. EV21 to the closing auction: 23.6 at 4.8, **net 18.8**. This idea's best case is 16.5 at 6.5, net 10. Noon at market nets 8.4.
- A resting bid fills when the short is winning and misses when it is losing; the forced cover at noon then pays the worst cases.
- **Worth saving:** resting covers belong to trades whose gain *stops* during the day. EV21 isn't one.

## What I would run

1. AT-04 with AT-05 as a sort: one table, enough events, a true either-or.
2. One table of retail bursts for AT-01, AT-02 and AT-06, with *other bursts* as the control.
3. One roll-call state in steps over the 10:30 fade (AT-03), LL77 (AT-09) and limit-on-close (AT-08). If the steps show no order, all three are finished in one run.

My guesses after the repairs (gross / model cost / trades a year): AT-04 10 / 6.5 / 487; AT-06 to the close 15 / 3.4 / 40; AT-01 12 / 13 / 50; AT-02 12 / 10 / 80; AT-03 8 / 7 / 400; AT-09 9 / 2.4 / 700; AT-08 6 / 3.8 / 340. Only AT-04, 06, 08 and 09 clear
their cost. AT-01 and AT-02 need the upper half of their range.
