# ETFs: critique, lens PRACTICE

*2026-12-22, independent critic. Counts are mine from the pair's tables and the 5-minute trade buckets, 2012-2017. No return after an event was computed. "Noise" is the standard deviation over **all** sessions (event days will be louder). Gross figures are guesses unless an id is given.*

## Four faults that run through the file

1. **"Swept" isn't what the file says.** In the swept bond blocks the sweep volume is 1.03 x the block, and all exchange volume of the bucket only 9% of it (unswept: also 8%). The flag sits on the **block print itself**; there is hardly a sweep beside it. The split is real, but it is "printed with the sweep condition", and "at least 80%" merely detects that.
2. **Two entries come after the price has gone** (ET-01 partly, ET-04 almost wholly).
3. **The closest tested relatives are missing:** TS17 (ET-08), TS21's breadth row (ET-10), LL65 "ETF moved, faded" (ET-09). LL92, named under ET-10, is about oil losers.
4. **The joint test of the residents pays itself for the ordinary night.** ET-03 is long only; every night earns 3.9. Take that off first.

The residents' persistence with the definition *as written* (rolling beta, own deviation) is **0.52** from morning to afternoon and 0.20 into the next morning, not 0.65 and 0.22. After five sessions 0.04: no drifting baseline. The fact stands.

---

## ET-01 · Printed through the quote: REPAIR, 7
- **Objection:** from the bucket's first price to its VWAP (the block) 4.0 bp in HYG, 2.5 in LQD; the last price is already 2.2 and 1.6 back. More than half the dent is repaired before we can act. And 2.5 bp is 0.3-0.5 of an hour's hedged noise. TS71 and FL72 made a few hundredths of theirs. Honest: 0.5-1 at 1.4-1.9.
- **Repair:** define the event by the print (sweep volume at least 80% of the block *is* the flag; say so). Dose = the block's distance from the last price of the bucket before; report below and above the median. Enter at the first exchange price a minute later, never at a VWAP another block can distort. Main without the doubling and restart rules: first event per fund and side, 60 minutes.
- **Numbers:** 929 events before 15:00 confirmed; 848 positions if same-side repeats within the hour are merged, on 598 days, **141 a year**. Hedged noise over 60 minutes: LQD 4.6-6.0, HYG 6.7-8.9. Error 0.3: the sharpest test of the area.

## ET-02 · Bond deals of the day: REPAIR, 7
- **Objection:** the calendar is announced to every bond desk before 09:30, and LQD can be marked down at the open. 3 bp is 0.4 of the window's noise: too much. Honest: 1-1.5.
- **Checked:** 2,092 supplements are 2,092 different filings (no co-registrants counted twice); 183 days with four or more confirmed, 302 with three, 496 with two. No look-ahead.
- **Repair:** "four or more" throws away the dose. Main: all Monday-Thursday sessions with two or more, position proportional to the count (cap six); the slope on the count decides. Add one early control: LQD less TLT from the open to 10:05 on the same days, as a *reading* of how much is already gone.
- **Numbers:** LQD hedged with TLT (beta .34) 10:05-12:55: noise **8.0**, not 10-12; error 0.36 on 496 days. Cost 1.0 + 0.3 = 1.3. 83 trades a year.

## ET-03 · The bell stops him: REPAIR, 5
- **Objection:** 76 nights confirmed (3, 16, 12, 15, 18, 12); a night of SPY has 48 bp. It can't be decided and is under the floor of 150 trades.
- **Repair:** don't cut, weight. On all of FL20's weak closes test whether the night's gain rises with -E(13:30, 15:30), next to the fund's own flow. Report the wider form (124 nights). Always net of 3.9.
- **Numbers:** 8 gross, 2.4 cost, 23 nights a year.

## ET-04 · He stops before the bell: REPAIR, 4
- **Objection (fatal as written):** in the half hour in which the flow "stops", SPY has **already moved 1.0 unit against the old side** on average (median 0.9; where he goes on: 0.85 with it). The rule buys after the turn. The control differs in price, not only in flow.
- Also: the 254 events include the half hour from 11:00, which needs the opening one. From 11:30 it is 215 events on 206 days, 38 a year.
- **Repair:** require that price hasn't turned (stopping half hour above -0.5 unit on the old side). Leaves **60 events, 10 a year**: a note, not a trade. Better: run it once as a table of four cells (flow stops or goes on, price turned or not) and trade nothing before that is read.
- **Numbers:** 1.5 at 0.5. SPY's 90 minutes: 22 bp, not 30.

## ET-05 · The gap has a judge: REPAIR, 4
- **Objection:** the deciding cells hold 102 days (5, 9, 28, 21, 18, 21), error 4.3; the kill line of 2 is half an error, so the rule can't be killed or saved. LL106 (fund flow the price ignored: -0.8, t -1.4, 6,562 trades) speaks against it.
- **Repair:** drop the gap. Follow E(10:00, 12:00) beyond 0.5 to 15:58 every day: **732 days**, 130 a year, error 1.6. SPY's own move to noon as the opponent; the gap is one cut of the result.
- **Numbers:** 1.5 at 0.5.

## ET-06 · Sold, not hedged: DROP, 3
- **Objection:** "member flow beyond 1 while price moved beyond 1" is one fact twice; what is left is half-hour momentum in SPY (TS6 0.5, TS24 -1.3 as trend). The control "both" has larger moves (2.1 against 1.8 units), so it is biased. A 2 bp gap has an error of about 1.5. Fund flow signed by ticks is weak evidence for "no hedge": the hedge is mostly in futures, which we don't hold.
- **Numbers:** 449 half hours on 347 days, 60 a year, not 75; 0.7 at 0.5.

## ET-07 · What the auction left behind: REPAIR, 4
- **Objection:** the rule also asks for a bucket move over 1 unit. That leaves **91 trades, 15 a year**, not 119 and 20. Noise 28: error 2.9, t 1.7 if 5 is true. Below the floor.
- **Repair:** use the auction calendar as the trigger (free table, dates known ahead), all coupon auctions of 7, 10 and 30 years, position proportional to the 13:00-13:05 move (cap 3 units); 2- and 3-year auctions as control. Without the table: volume over 2 times and 1 unit, 136 trades.
- **Numbers:** 2.5 at 0.9.

## ET-08 · Quiet distance: REPAIR, 6
- **Objection:** the file misses TS17: HYG and LQD followed from 11:00 make 2.9 (t 3.2), TLT 5.9 (t 3.0). So the quiet arm will earn in three of four funds *without* the quiet. In stocks, quiet moves followed lost (TS43 -1.9, t -2.4).
- **Repair:** same exit for both arms (15:00 against 15:58 mixes clock and state; take 15:00 for TLT, 15:58 for the others). The decision is quiet *against the middle*, per fund, in units, matched on size; quiet must beat plain following of the same fund by 2. Loud: report only.
- **Numbers:** noise from noon: SPY 44, GLD 43, TLT 38, HYG 21. 2.5 at 0.4-1.2, about 100 quiet trades a year on 80 days.

## ET-09 · Buy the ward, not the patient: DROP, 3
- **Objection:** a fund off its own members is arbitraged in seconds; what is measured is a weak sector. LL65 (ETF moved, faded): 1.0 at 4.9; FL51: zero. The fallers weigh 0.9%, so nothing forces the fund.
- **Numbers:** the "skip beyond 3 units" clause takes 106 of the 486: 380 left, **63 a year**, not 80. 142 of 486 are XLE, a third fire at 10:30, January 2016 alone gives 24. 1 at 2-3.5. "Members" are SIC groups, not holdings.

## ET-10 · A jury of outsiders: REPAIR, 5
- **Objection:** a tested relative exists: TS21, average name against SPY over the last hour, 90 minutes: **2.8, t 2.1, cost 1.1, 644 trades**, 4 of 6 years. New is only "outside the index". A fixed 28 bp is a volatility filter: 76 days in 2012, 13 in 2017. The slope was fitted on the whole sample.
- **Repair:** thresholds in units (SPY's hour over 1, jury under -0.75 of its own residual deviation, 60 past sessions); an hour between entries; control = random members *and* TS21's average name. If it doesn't beat TS21 by 1, the story is dead and TS21 keeps the trade.
- **Numbers:** with QQQ and MDY taken out 335 windows on 253 days, 42 a year at the fixed threshold. 2 at 0.5; an hour of SPY has 18 bp.

## ET-11 · Adopted and orphaned sector moves: DROP, 3
- **Objection:** each side is forecast at 2 and costs 2-4.5. The winner of the test can't be traded; two funds remain. LL90 and LL93 looked at adopted moves in funds and found 1.3 or noise; FL51 found the orphans at zero.

## ET-12 · The last half hour, with the owners: KEEP, 5
- **Objection:** no trade of its own; it lives in TR-12 and CO-03. 444 days against 317: error of the difference 1.3, so 2 is t 1.5.
- Known at 15:30, exit at the market saves the auction. Run as **one cut** of TR-12, matched on size, plus the slope on E. 3 at 0.7, 80 a year.

## ET-13 · Dear funds replaced: REPAIR, 4
- **Objection:** it fails its own rules. XHB and ITB correlate 0.93 per half hour, under the 0.95 asked. Six large financials (cap-weighted) against XLF: 0.97, but 5-6 bp of tracking noise per half hour against 17-20 of XLF itself, over the "fifth".
- **Repair:** two swaps only: KRE for KBE (0.99), and the bank basket for XLF as a *hedge* of many trades, never of one. Before 10:30 the basket costs 3-4.5: no gain. Saves 1-2 bp on XLF.

## ET-14 · One index position, many clocks: DROP, 2
- **Objection:** netting is ordinary order handling, not an idea. Its example hardly occurs: ET-03 needs a fall from 13:30, a late long needs a rising day. They meet on **2 of 76** days; on 58 of 76 the last-half-hour rule is *short* and must be bought back at 15:58 while ET-03 buys at the auction.

---

## Order of testing
ET-01, ET-02 (one run each, decisive), ET-08 with TS17 as its bar, ET-10 against TS21, ET-05 as repaired with ET-03's slope, ET-12 as a cut of TR-12. Keep the joint test of the residents, with the ordinary night removed and ET-04 and ET-06 out of it.
