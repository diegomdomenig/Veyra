# Critique: truth and novelty (first hour, FH)

*2026-12-22, independent critic. 2012-2017 only. "/" is gross / cost in bp. I took 12 logged looks at the trade store (CF23's heavy auctions, CF39); `gap` isn't filled for auction entries, so FH-06's "unpaid" sort is still untested.*

**In short.** Two to test as own ideas (01, 03), one order check (13), six with a changed rule (05, 06, 02, 08, 09, 04), five to drop (07, 10, 11, 12, 14). The most common fault: leaving early although the parent's rows are as good or better at the close, where the exit is cheaper.

| Id | Verdict | Score | My gross / cost | Trades a year |
|---|---|---|---|---|
| FH-01 | keep, exit changed | 7.5 | 10 / 5.5 | 390 |
| FH-03 | keep, merge with PX-02 | 7 | 20 / 3 | 115 |
| FH-05 | repair | 5.5 | 5 / 4.7 | 500 |
| FH-06 | repair | 6 | 7 / 3.6 | 800 |
| FH-09 | repair | 5.5 | 8 / 4.5 | 200 |
| FH-04 | repair, merge | 5 | 50 / 13 | 50 |
| FH-02 | repair | 5 | 5 / 3.5 | 3,200 |
| FH-08 | repair | 4.5 | 6 / 3.5 | 400 |
| FH-13 | keep as a diagnostic | 4.5 | 1 / 0 | 500 |
| FH-07 | drop (a report line on PF43) | 3 | 6 / 1.9 | 630 |
| FH-12 | drop | 3 | 3.5 / 4.7 | 800 |
| FH-10 | drop | 2.5 | 5 / 7.6 | 100 |
| FH-14 | drop | 2 | -1 / 2.5 | - |
| FH-11 | drop | 1.5 | 0.5 / 0.6 | 57 |

## FH-01 The lonely print: keep

- **Payer:** clear. A blind market-on-open order pays, and it can't look at its neighbours. The sign follows from the story.
- **Objection:** two thirds of the prints (838 of 1,245) are lonely, so the witness removes little. If lonely beats shared by 6, the lonely group beats *all* prints by only about 1-2. The gain therefore rests on the parent at 1 sigma, entered ten minutes late, and that is thin: EV13 10.0 at 09:35. LL58's 52.5 is another population (2.5 sigmas).
- "62.5% of pairs lean the same way" may show an industry factor, not unlabelled news.
- **Exit:** CF39 (heavy, no news, ranks 1-500, entered 10:00) has 3.9 after 30 minutes and 13.7 at the last bucket. The auction also saves about 1.5 of cost.
- **Repair:** main leaves MOC. Report the gap in three bands (1-1.5, 1.5-2.5, over 2.5 sigmas), so that LL58's tail can't carry the mean. Test together with FA-07 (same auctions, sorted by surprise).

## FH-03 Sell the way the rule demands: keep, merge with PX-02

- **The drift is real, the reason isn't shown.** PF45's names that opened 8-10% down, *not* locked, lose 34.2 (t -1.8). Openers below the level lose 43.7 (t -2.0). NE68 has 26.2 at 4-8% down. That is a slope in the size of the gap, not a jump at the law.
- **What is left:** NE68 at 8% down makes 70.0 to the close, 37.7 of it by 10:30. So about 32 remain at 10:30, not 40, before the fills choose the bouncers.
- **The same names are better sold before the bell:** a market-on-open short is legal until the first print and collects all 70 at 5.3. FH-03 is a second unit.
- **Same trade as PX-02** (10:00-15:15, ranks 1-2000). One test, two windows.
- **Repair:** kill on the line where unfilled names count as zero, under 10. Offerings apart (EV31: buying them at 10:00 loses 28.5, so they may be the whole effect).

## FH-05 The volume that did not go home: repair

- **The story doesn't give the sign.** High volume with a still price means that buyers and sellers are equal. The patient order can as well be the holder *selling into* the gap.
- **Neighbours failed:** PF48, flow without a move after news, 2.6 (t 0.6); TS37 price still, 3.1 at 7.0; EV54 1.4 to 6.3. The support (EV12: -0.8 to 10:30, 16.1 to the close) is all 2,000 ranks; no close row exists for ranks 1-1000.
- **Repair:** let the event give the sign. Only events with a direction of their own (results against expectation, guidance, rating, dividend) that agrees with the gap; volume held or decayed is then the only sort. Report four cells: held/decayed x agrees/disagrees. Dead if held less decayed is under 4 among those that agree.

## FH-06 The closing auction's debt: repair

- **The clock is half right.** CF23's heavy auctions, ranks 1-500, no news: 5.7 from the auction to 10:30 (t 3.8). From 09:35 on it is 2.2 by 09:50 and 3.9 by the last bucket. So about 3 come before 09:35, 5 by 09:45 and 7 by the close (my subtraction). Leaving at 09:45 costs a point more than the auction and gives up 2.
- **Missed neighbour: FL95**, the real parent. Fading unexplained closing auctions from the next open makes 8.8 to the first close (t 3.3, cost 4.1) and 14.4 over three sessions.
- **Opposite story:** the 43% that went on the wrong way overnight are where a closing buyer was right. "Unpaid" selects them.
- **Repair:** the unpaid share as a sort of FL95/CF23, ranks 1-500, market-on-open, out MOC. Two bands: 0 to half repaid (main), further the wrong way (apart). Kill: first band less repaid under 4.

## FH-02 Opening beta: repair

- **For:** a trait known the day before, a mechanical payer; new against LL8.
- **Objection:** the prize is measured against the beta of the next half year, which says nothing about *when* it arrives. LL8: 5.7 from 09:35, 0.3 from 09:45, 2.8 to the close for the sector form. PF43 also says that the index gives back part of its own pre-market move by 10:30, which pulls the laggards back.
- **Repair:** gaps over 1 night (64 days), out MOC at 3.5, same 50 names. First number: the share of the deficit closed by 10:30, by the close and by the next close. Kill as written.

## FH-07 The index moved alone: drop

- **The witness is contradicted by a row we own.** If confirmed macro news shouldn't revert, release days should fade less. TS14: following loses 4.8 on release days and 4.2 on others. No difference.
- The authors say that it can't be proven in four years. One line in PF43's report is enough.

## FH-08 The night went too far back: repair

- **The story was turned round after the prices were seen.** The talk first argued that a gap down after a rise goes *on*. The tape and the move to 09:45 then reversed it. Both sounded good: that is the trap.
- **The seen table is weaker than the file says.** Gap down after a rise +0.09 sigma to 09:45, after a *fall* +0.07: main less control is nil on that side. Only gaps up differ (-0.11 against +0.01).
- **Repair:** no rule of its own. Sort TS27's existing fills by yesterday's direction, gaps up and down apart, out MOC. It lives only if both sides differ by 4, and the bar is 2018-2021, because the sign was seen.

## FH-09 Let the spread halve first: repair

- **Refuted as written.** TS30 with a 15-minute range, the test of "decide later", makes 0.2 (t 0.1) against 8.0 with the same stop. Ranks 1-1000 make 1.9.
- **Core worth saving:** PF44's list (first five minutes over 10 times normal, news, ranks 1-500) makes 17.7 to the close and 7.6 by noon. So most of it comes late.
- **Repair:** PF44's 1,520 trades, still beyond the edge at 10:15, entered then, out MOC. About 200 a year, cost 4.5. Control: same names back inside. Kill under 8.

## FH-10 Sold only by households: drop

- By the authors' count households explain about 4 bp, and the queue is over by 09:40. We buy after the cause has ended, for 7.6.
- TS96 without news yesterday: -5.6 (138 trades). F-07: the retail gap shrank from 38 to 6 on clean samples. PF28: 3.6.

## FH-04 The lock shuts: repair, merge

- The bounce is real; the hour, the witness and the law are not shown. MS-01, OF-03 and PX-06 test the same event, MS-01 with the better question.
- **Wrong exit:** TS60 makes 41.5 in 60 minutes at 28.3, but 72.7 to the close at 18.0. The rule picked the dearer and smaller one.
- Control (a) isn't clean: names locked since yesterday also fell yesterday.
- **Repair:** one test with MS-01/OF-03, all hours, out MOC; "before 10:45" and "siblings didn't fall" are two sorts in its table.

## FH-11 Nobody wants to own ten o'clock: drop

- The published 9 bp runs from the previous close to 09:55, most of it overnight. Nineteen minutes have no claim on it.
- The macro pair counted SPY's 10:00 bar: 5.8 bp on figure days against 4.9. Hardly any uncertainty resolves.

## FH-12 SPY did the moving: drop

- It comes from a control read afterwards, at another hour (13:00), with another exit. Direct tests: LL64 4.2 (t 1.6), LL78 2.0 to 2.5. 27 days a year.
- BG-05 and ET-11 trade the same state. PF6's own control at 13:00, on fresh years, is the right test.

## FH-13 No limit just inside a whole dollar: keep as a diagnostic

- The story gives a sign and the placebo ($x.37) is right. But FL80 and TS52 show that whole dollars were worth no more than their placebos inside the session, and this sign was seen to 09:35.
- One table on TS27's stored fills; no rule, no slot. If it holds, the parent gains 1 bp.

## FH-14 Two shifts: drop

- **The arithmetic is against it.** LL25 nets 10.7 to the close (14.8 / 4.1) and 3.6 to 10:30 (12.5 / 8.9). NE60: 4.4 against -0.8. Those rows hold all sizes. In ranks 1-500 leaving early may pay (L-09: 11.4 after five minutes, 9.5 to the close), but that rule is L-09's already.

## Duplicates

- **One event:** FH-04, MS-01, OF-03, PX-06. **One trade:** FH-03, PX-02.
- FH-06 belongs to FL95/CF23: its payer is yesterday's closing order.
- **Order of testing:** FH-01, FH-03 with PX-02, FH-06 as a sort, FH-09 on PF44's list. FH-08 and FH-13 come free with one table of TS27's fills.
