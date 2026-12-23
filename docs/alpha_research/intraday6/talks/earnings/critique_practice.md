# Critique of EA: practice

*Independent critic, 2026-12-22. "/" is gross / cost in bp, 2012-2017 only. "Counted": by me from day tables, 5-minute bars up to the entry, call clock, releases, headline figures, flow and customer links; never a price after the entry. No look at the trade store.*

**Faults that recur**
1. *Noise is never computed.* The parents' t-values imply that one trade swings about 250 bp (NE1), 220 (NE6), 90 (EV61, night only), 400 (TS105), 600-700 (NE11, NE68, LL29). "Error" below is that over the root of the trades. EA-02, 08, 09, 10 and 13 can't tell their forecast from zero.
2. *Parents that measured something else* (EA-03, EA-13, EA-02).
3. *The auction deadline.* NYSE closing orders had to be in by **15:45** (`cutoff`, 60% of member days). A rule that looks at 15:45 can't trade them: decide at **15:40**.
4. *When the call's hour is known.* 5% of 10,168 session calls had their 8-K accepted after 09:25. Require the 8-K before the *entry*, not before `c`.

| Id | Verdict | Score | Gross / cost | Trades a year |
|---|---|---|---|---|
| EA-01 | keep, new kill lines | 7 | 14 / 10 | 350 |
| EA-07 | repair | 7 | 10 / 6 | 380 |
| EA-04 | repair | 6.5 | 6 / 4.5 | 650 |
| EA-05 | repair | 6.5 | 6 / 4 | 285 |
| EA-06 | repair | 5 | 5 / 3.5 | 240 |
| EA-02 | repair | 4.5 | 4 / 3.5 | 110 |
| EA-12 | repair: step 1 only | 4.5 | 8 / 8 | 200 |
| EA-08 | repair: a cut of LL77 | 4 | 4 / 2.3 | 95 |
| EA-03 | drop | 3.5 | 4 / 5 | 87 |
| EA-10 | drop | 3 | 12 / 4.5 | 41 |
| EA-13 | drop | 2.5 | 7 / 9 | 55 |
| EA-09 | drop | 2.5 | 3 / 4 | 32 |

## EA-01 The call says the same as the gap: keep
- Look-ahead clean. The subtraction holds: 16.4, error 4. But 43% of that remainder are calls after a day that hadn't moved; nobody knows which half pays.
- Counted 2,084 (theirs 2,473), 1,044 in ranks 1-1000. Any adverse wait gives 1,125 cases for variant 1, over half the sample: "against" needs a size (0.5 unit).
- **Objection:** NE1's large half earned 4.7. Without the contradictions about 6, not 9, at a cost of 6. The trade still lives in small names.
- **The kill lines don't work.** Error in ranks 1-1000 is about 6: "under 8" is a coin toss. Of 1,888 placebo name-days perhaps 400 trigger: error 13, so they can't show "half as much".
- **Repair:** judge against reporters whose call is over (NE1's control had 4,229 trades), same gap and trigger; the placebo hour is only reported. Dead if all ranks earn under 10 or the difference is under 8.

## EA-07 An order for the time before the appointment: repair
- Best rescue of the file: strong parent (21.4, t 4.4, control 5.8), killed only by cost. A resting offer is also the legal short under Rule 201.
- **A coder must ask:** which unit, which price, one order or two?
- **Repaired rule:** calls 10:30-15:00, 8-K accepted before 09:50, ranks 1-2000. Unit = normal sector-relative move from 09:50 to `c`-5. Fair = 09:50 price moved by beta x sector ETF, renewed every five minutes. Bid 2.5 units below, offer 2.5 above; a fill cancels the other. Cancel at `c`-5 and at any story, rating or 8-K. Out at market at `c`+60 (NE6's exit); the resting exit is the variant.
- On 5-minute closes, unhedged, I count 1,788 that reach the limit (795 in ranks 1-1000); their 2,822 presumably counts touches. A fill needs a trade *through* it: about 380 a year.
- NE6 sold what was *still* far away; we also own what keeps running. 10, not 12; error 4.5, testable. Cost: half a spread 5.0 (my mean over session calls) + 1.

## EA-04 The call that ends too late: repair
- **As written untestable, and untradable on the NYSE.** At 15:40 I count 390 cases with results out before the open, 65 a year. Error about 10: a forecast of 13 is t 1.3, a "matched difference under 5" half an error.
- The idea is a *dose*, so trade the whole dose. **Repaired rule:** calls starting 10:00-15:00, first 45 minutes over 1 unit (30 after 14:45), two thirds still there at **15:40**; closing auction, out in the next opening auction. Variant: out at 10:30 (cost 7). Report by hours left.
- Counted 3,896, 1,936 in ranks 1-1000: 1,805 start at 10:00-10:29, 1,300 at 11:00-11:29, 390 from noon.
- Control: reporters whose call was over, same day's move (NE1's row: -3.6 to the next close). Dead if the difference is under 5. The gradient is reported, not a kill.
- Gross 6 (NE1 from the auction: 9.1, t 2.1, but to the next *close*).

## EA-05 The call-backs: repair
- Look-ahead clean; the best control here.
- **Counts:** 20-24% of names pass one deviation, not a third. With `retail_ok`: 384 / 389 / 523 / 546 / 469 a year in 2013-2017, about 285 in ranks 1-1000. Evening callers: 220, not 560.
- **Cost:** no size is given; 5 fits ranks 1-1000 only, all ranks cost about 7.
- **The exit contradicts the story.** If the tone is in tonight's notes, the opening auction has it; holding to 10:00 pays half a spread for noise.
- **Power:** a difference of 3 has an error of 3-4.
- **Repaired rule:** ranks 1-1000, closing auction to the next *opening auction*, flow over 1 deviation. The test, morning minus evening callers, uses outer thirds of the flow of *all* name-days (10,500 against 4,400 before `retail_ok`), matched on the move to 13:00. Dead if under 3.
- Drop variant 2: with two signs allowed in advance, one always "wins".

## EA-06 Sold to the opening crowd: repair
- The parent's cost of 21 says it lives in small names. Payable rows: TS26 with news, ranks 1-1000, **3.3, t 1.3**; EV54, first half hour against the gap, followed: 3.0, t 0.6. Same sign, a quarter of the size.
- The limit adds 14 bp when filled, but the 14% it misses are the best ones.
- **Repaired rule:** as written, with unit = normal sector-relative move from 09:45 to 10:55 and the limit moved with the sector ETF. The limit must beat the same names sold at market at 09:46. Strike variant 2 (it needs EA-03).
- Error about 4; cheap to test.

## EA-02 His money back: repair
- **An unmentioned row stands against it.** PF59: a results gap *against* the last ten sessions, joined at the open, earns **+15.4 to the close (t 3.2)**. A holder at a loss who sees a gap up is often this case, and EA-02 sells it.
- The parent (14.8) runs to the third close, never on results days.
- About 110 fills a year in ranks 1-1000; error 10-12 on a forecast of 8.
- **Repaired rule:** the splitter first. Gaps up over 1.5 nights, ranks 1-1000, *joined* at 09:46, to the close and the third close: zone with holders at a loss (681), in profit (204), clean sky (2,699), matched on gap and ten-session return. Only if the first earns 10 less than its match does the resting offer follow (0.3 of the normal move 09:45-11:30).

## EA-12 The pessimist on the telephone: step 1 only
- Bold and free. But a firm has about five session calls in three years: the error of a variance share is 1% or more. "Under 2%" can't separate 1% from 3%.
- Session calls with a printed hour and results before the open: 1,850 a year, not 2,700.
- **Repaired step 1:** moves cut at 3 units; correlation between the means of a firm's odd and even session calls, 2012-2017, against 500 random shuffles of firm names. Below the 95th percentile: stop. No step 2 this round: 600 trades have an error of 9.
- Leave evening calls out: after-hours prices bounce with the spread, itself a trait of the firm.

## EA-08 Rest when the private round is over: a cut, not an idea
- Counted 378 name-days a year, so 95 fills; error about 5 on a forecast of 6.
- **Repaired rule:** three labels on LL77's own fills (call last evening, this morning, neither), ranks 1-1000. The evening group should beat the morning group.

## EA-03 The silent sag: drop
- **The parent is the opposite cell.** EV55's 30.9 is for gaps that *held* until 10:00 (its code allows a loss of a quarter unit). A sag of 25-60% is what it mostly excludes.
- The nearest row says the sag goes on: EV54 "against the gap", 2,321 trades, +3.0 to the close for going *with* the sag. NE2's -14.0 has t -1.0.
- NE13's fade ran to 11:30; buying at 10:56 stands in its way.
- Honest gross 4 (PF23: 3.9) at 5. The good part, a sag that a call answers, is variant 1 of EA-01. EA-06's table should show the path to the close.

## EA-10 Printed at nine: drop
- **Most "late" releases were early.** Of 1,248 first stamps between 08:51 and 09:24, 900 are SEC filings; for 708 the figures had been in a headline before, in the median **84 minutes** before.
- Truly late (first figures headline 08:50-09:23, both on one side): 248 in six years, 128 in ranks 1-1000.
- Error on those 128 is 35 or more: "just enough to test" is wrong. A label on NE11, no more.

## EA-13 What the customer says he will order: drop
- **The forecast exceeds the whole effect.** Counted 448 supplier trades from 314 calls. Revenue share x the customer's move, what the supplier should do by the rule's own logic, is **15 bp in the median**. Forecast: 18.
- LL29 needs two or three *daily* volatilities, another event. LK60, the honest parent, earns 6 with a control of 4.9.
- Error 25-30.

## EA-09 Cover before he speaks: drop
- Counted 192 openings with a call from 10:30, 67 in ranks 1-1000. Error about 30 on a gain of 8: no outcome would change a mind.
- The resting bid fills when the stock falls on, which is NE68's profit.

**Order of testing:** EA-01 and EA-07 (one family with TR-04, 07, 08); EA-04 and EA-05 (one closing-auction table); EA-12 step 1 and EA-02's splitter; EA-06; EA-08's label.
