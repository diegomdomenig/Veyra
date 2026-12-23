# Critique of FH: practice

*Independent critic, 2026-12-22. "/" is gross / cost in bp, 2012-2017 only. "Counted": by me from day tables, 5-minute bars, pre-market prices and news, without returns.*

**Looked at:** three cuts in the trade store, all of CF23's fade of heavy closing auctions (by rank: gross, 15 and 60 minutes). By accident I saw ten-year figures quoted in `intraday4/ideas/price_flow.md` and `flows.md`, and one line of `r3_confirm.py` (no number); not used.

**Faults that recur**
1. *Counts made with the opening print for rules that decide at 09:27.* A trade between 07:00 and 09:25 exists for 64% of ranks 1-200, 31% of 201-500, 19% of 501-1000. FH-06 and FH-08 lean on a price that mostly isn't there.
2. *Controls that don't separate* (FH-03, FH-04, FH-05, FH-02).
3. *Gross taken from a neighbour's best cell.*

| Id | Verdict | Score | Gross / cost | Trades a year |
|---|---|---|---|---|
| FH-01 | keep | 7.5 | 9 / 5.5 | 390 |
| FH-06 | repair | 7 | 9 / 4 | 400 |
| FH-03 | repair | 7 | 18 / 3 | 115 |
| FH-08 | repair | 5.5 | 9 / 4.8 | 830 |
| FH-07 | keep, as a weight | 5.5 | 7 / 1.9 | 630 (210 bets) |
| FH-09 | repair | 5.5 | 10 / 4.5 | 150 |
| FH-05 | repair | 5 | 5 / 4.7 | 345 |
| FH-04 | repair | 5 | 35 / 12 | 60 |
| FH-02 | repair | 4.5 | 4 / 4.4 | 1,500 (30 days) |
| FH-13 | keep, order rule | 4.5 | +1 / 0 | 400 orders |
| FH-11 | repair | 4 | 1.5 / 0.6 | 50 |
| FH-10 | drop | 3 | 5 / 7.6 | 150 |
| FH-12 | drop | 3 | 4 / 4.7 | 700 (25 days) |
| FH-14 | drop | 2 | -3.5 on the parent | - |

## FH-01 The lonely print: keep
- Look-ahead clean: print by 09:33, siblings read 09:36, entry 09:45.
- Counted: 1,294 no-news prints a year over 1 sigma and 1.5x, 558 with a spread under 8 before the witness; 390 after it is believable.
- **Objection:** LL58's 52 bp belongs to gaps over 2.5 sigmas; only 55 a year of those have a spread under 8. The rest leans on EV13 (10.0, entered 09:35). Ten minutes' delay costs something: 9, not 12.
- Cost is overstated: these names have a median spread of 5.7 in the first half hour, 4.0 in the second: 2.9 + 2.0 + 0.6 = 5.5.
- Fix before coding: no trade when fewer than three siblings have opened. Report 1-1.5, 1.5-2.5 and over 2.5 sigmas apart; if only the last pays, this is LL58 again.

## FH-06 The closing auction's debt: repair
- **The selector hardly selects.** Of 1,158 no-news candidates a year, 44% have a pre-market trade; for the others "repaid" is zero by construction. The rule calls 84% unpaid and disagrees with the opening print on a third. The 890 uses the print, unknown at 09:27.
- **The exit is wrong for the names that pay.** CF23's fade by rank: 1-200 **10.0 (t 5.0) at 5.3**, 201-500 4.2 at 6.7, 501-1000 4.5 at 8.6. In ranks 1-200 the hour after 09:35 still earns 7.6, only 3.9 of it in the first 15 minutes. Leaving at 09:45 throws away about half.
- **Repaired rule:** ranks 1-200, closing auction over 4x, move over 0.15 sigma from 15:50 to the print, no news: market-on-open against it, out 10:30, sector hedge. "Unpaid" is only a sort, where a pre-market trade exists. Control: same displacement, auction 0.7-1.5x.
- 404 a year, over half of all candidates on ten days: judge by days. Cost 1.2 + 1.4 + 1. I picked the rank cell from five, and CF23's trigger (move since 15:00) differs: 2018-2021 must confirm.

## FH-03 Sell the way the rule demands: repair
- Counted: 194 opens a year at or under -10% with news. The 192 is right.
- **The control breaks.** Of 176 names a year opening 7-10% down with news, 53% touch -10% by 10:00: they are locked while we quote. Use those still unlocked at 10:00 (about 85), cancel at a touch of -10%.
- **Gross:** NE68 (8% down with news) has 70 from the auction to the close, 37.7 of it by 10:30: about 35 is left at our hour. The 43.7 has t -2.0. Resting orders after own news lose 12.6-17.3 (EV160). So 18 on fills.
- **Repaired rule:** as written; offer = midpoint rounded *up* to a cent (one-cent spread: the ask); easy-to-borrow names only; the headline counts unfilled names as zero.
- About 690 fills at some 350 bp of noise: error 13. Good story, legal order, weak proof.

## FH-08 The night went too far back: repair
- **As written it is another trade.** With the own pre-market price as fair, the limit sits 0.3 nights beyond the *indicated* gap: FL28 (5.0 / 7.6), not TS27. Counted: 1,029 triggers a year on pre-market prices, but the print goes 0.3 further in only **103**, not 400. Names without a pre-market trade never trigger.
- **Repaired rule:** TS27's own order: fair = last close moved by beta x sector ETF (or SPY) at 09:25, limit 1.35 nights away (TS27's "2 units"), only names whose residual moved over 1 sigma yesterday, only the side against that move. Out 10:15 under 8 bp, else MOC. Control: the side *with* yesterday.
- Counted: 833 fills a year against 850 in the control, a fair test.
- About 120 orders rest each morning for 3-4 fills: $3 million of buying power at $25,000 each. Rank and cap them.

## FH-07 The index moved alone: keep, as a weight
- Clean and cheap; all inputs live by 09:27. But 630 trades are 210 bets.
- PF43 made 5.9 (t 2.8) on every day, 8.0 on its selected days; 9 assumes the witness works.
- With 45 bp of daily noise "better per unit of risk" can't be decided. One line beside PF43, accepted only if the explained part earns clearly less.

## FH-09 Let the spread halve first: repair
- **Misread number:** TS30's "ranks 1-1000: 1.9" redraws the top 20 *from* those ranks and has the tight stop. Compare it with 8.0, not 17.7.
- **The filter works against the idea:** beyond the edge at 10:15 with a spread under 14, 66% are in ranks 1-1000, 30% in 1001-1500.
- "A minute later loses nothing" says little about 40 minutes: 5.2 of 8.0 was made by noon.
- **Repaired rule:** the clock on PF44's list: ranks 1-500, first five minutes over 10x normal, news, break in their direction. Still beyond the edge at 10:15: enter, out MOC. PF44 made 17.7 (t 2.5) at 9.8, and only 7.6 by noon, so little is lost by waiting. Cost 2.8 + 1.7. Control: the same names at the break. 253 a year, perhaps 150 still valid.

## FH-05 The volume that did not go home: repair
- **The condition picks something else.** Counted relative volume, first and second half hour: main 1.26 and 1.66, control 2.3 and 1.47. "Volume held" mostly means "nobody cared at the open".
- **The base rate is zero:** EV13's news gaps, followed from 09:35: 0.4 to 10:30, -0.3 to the close (23,885 trades). EV12's 16.1 is on all 2,000 ranks; FT1's 8 needs gaps twice the expected size.
- **Repaired rule:** relative volume at least 1.5 in 09:30-10:00 *and* no lower in 10:00-10:30. Control: at least 1.5, then under 0.6 of it. Counted: 346 against 908 a year.

## FH-04 The lock shuts: repair
- Counted: 61 a year on 32 days; one day holds 35 of the 366. Control (a), already locked, has 59 events in six years: it can't refute anything.
- **Exit:** 60 minutes pays two dear crossings. TS60 made 41.5 in 60 minutes, 72.7 to the close, where leaving costs 1.2.
- **Repaired rule:** same trigger, out MOC, at most five a day, first come. Decide on control (b).
- TS60's placebo made 37.3: a pass confirms the bounce, not the law. Close to PF45 (ranks 1-500: 40.2 / 11).

## FH-02 Opening beta: repair
- **The prize is not a debt.** The trait is overnight beta less *daily* beta. A stock that moves little at night and much by day has a permanent deficit and owes nothing at 09:30. B said so in turn 4; realised daily beta doesn't answer it. The quiet-morning control is zero in both worlds.
- LL8 made 5.7 on SPY's gap from 09:35, its main rule 0.3 from 09:45.
- **Repaired rule:** measure the catch-up. Per twentieth of the old trait: slope of the open-to-10:30 return (less beta x SPY's) on SPY's gap, previous 500 sessions; buy the 50 names in the groups with the largest slope, entry and exit as written. No positive slope: stop.

## FH-13 No limit just inside a whole dollar: keep
- Free, and testable on TS27's fills. The limit moves *away* from fair, so report fills lost beside bp gained. Worth nothing unless a limit-on-open rule goes live.

## FH-11 Nobody wants to own ten o'clock: repair
- **The window isn't clean** (from memory, check): subscribers had consumer sentiment at 09:55 until the end of 2014; Markit's PMIs come at 09:45 on ISM days; control day -1 has the Chicago PMI at 09:45.
- **Repaired rule:** ISM, job openings, new home sales; buy 09:46, sell 09:59; sentiment only from 2015. Controls: days +1 and +2.
- An error near 1 against 1.5: worth an hour, not a slot.

## FH-10 Sold only by households: drop
- The file's own evidence says no: households explain 4 bp of the first five minutes, others go on selling until 10:30, and at 09:40 the queue is gone.
- 900 trades can't show a difference of 5. Use yesterday's loss as a sort in FH-01.

## FH-12 SPY did the moving: drop
- Counted: 23 days a year without each year's first 60 sessions, in line with 27.
- LL64, the honest neighbour: 4.2 (t 1.6) at 6.1. PF6's 7.6 is a control held to the close. 5.5 against 4.7 leaves nothing even if true.

## FH-14 Two shifts: drop
- Leaving at 10:30 gives up 2.3-2.5 and pays about 1.2 more than the auction: 3.6 bp lost for certain. The second shift's few trades a day can't use the freed capital. A question for the portfolio stage (L-09, PF38).
