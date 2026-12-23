# Critique w2_blank: practice

*2012-2017. "Counted" = my own counts from the parquet files, triggers only, no return after an event. Gross / t / cost in bp from the result tables. "Guess" = mine.*

**Two faults that run through the file.** (1) *The gap that isn't visible at 09:25.* BL-01 and BL-03 decide at 09:25 but were counted from the opening print. Of openings beyond 1.5%, only 23% show it in the last pre-market price for institutions' names (64% haven't traded at all), 56% for household names. (2) *Finding 5 lives in news.* F453's own cut: gaps without news make 14 (t 1.5), twins without a gap 8.3. BL-01 allows no news.

| Idea | Verdict | Score | Gross / cost | A year |
|---|---|---|---|---|
| BL-02 | repair | 8 | 35 / 9.5 | 1,000 (some 500 with a night) |
| BL-03 | repair | 7 | 20 / 5 | 720 short, 340 long |
| BL-01 | repair | 6.5 | 8 / 5 | 110 votes |
| BL-05 | repair | 6 | 20 / 14 | 455 |
| BL-06 | repair | 5.5 | 15 / 8 | 330 (145 "absent") |
| BL-04 | repair | 5 | 5.5 / 4.3 | 1,570 high |
| BL-07 | keep, as a free cut | 5 | +3 on old books | 0 new |
| BL-08 | drop | 2.5 | 5 / 4.5 | 700 |

## BL-01 · One gap, two kinds of owner: repair

**Counted.** I get their 4,821 pairs and 2,507 votes from opening prints. With the last price before 09:25: **861 pairs, 327 days, 658 votes** (483 without oil); at 2%, 311. Only 58% of the 861 then really open beyond 1.5% on both legs. The error goes from 5-7 to 10-13 bp, so a kill at 8 can't be read on the trade itself.
**Forecast** 8, not 15: F453 without news makes 14 on one leg, at deeper gaps.
**The 10:00 variant** knows both openings, but costs about 8.5 a pair (ranks near 370 and 780, half a spread and an auction each), and half of F453's gain is over by then (19.2 of 36.0).
**Repair.** Split it. *Measurement:* pairs from the opening prints, open to close, called not tradable, with the control mornings and the share-growth column; this decides owner against news, kill at 8 stands. *Trade:* the 09:25 rule, reported beside it, no kill of its own.

## BL-02 · One ticket through the first night: repair

**Wrong sum in (b).** EA-07's 24.7 leaves at minute 45 unless the call agrees. Its cost tells how often it stays: 9.9 lies between 5.9 (all to the auction) and 11.3 (all out at market), so **about a quarter stay**. The night adds about 4, not 14.5: 28, not 39.
**Wrong sum in (a).** The 14.5 was earned by calls of which two thirds still stood at 15:40: 1,119 trades against EA-01's 1,833. Where the day stood against the call, the night made -20.7 (F436).
**(c)** is sound (21.0 and 10.8), though the night was measured in all ranks, the entry in 1-1000.
**Repair.** At 15:40 decide per ticket. (a), (b): stay only if the move from the last close to 15:40 is over one daily deviation on our side and two thirds of the call's move stand; else closing auction. (c): always stay. Kill: the added night, on tickets that stay, under 5.
**Numbers.** (a) 41 / 10.5, (b) 28 / 9.9, (c) 31 / 8.6; some 185, 140 and 170 nights a year. One auction replaces the other, so no extra door; the price is capital and gap risk: report the worst night.

## BL-03 · The company at the counter: repair

**Counted at 09:25, splits taken out, offering news removed:** growers 4,344 on 1,279 days, shrinkers 2,032, flat 3,822. The counts hold.
**Not F453 again:** only 599 of 4,428 growers sit in that day's five deepest gaps. But 65% are gaps *up*, where F453's household mirror earned 8 when sold, and the median gap is 3.4%, where F453 made 18. So 20, not 30. The flat control will earn much of that too: I expect a difference of 5-8 against their line of 12.
**A coder will ask:** "splits out" (use the `split` column: without it split names show 93% growth), "mergers paid in shares" (no field says so: drop the words, keep the cap at 50%), date of the count (the filing, not the cover).
**Capacity.** Median rank 682; two thirds of the tickets exceed 5% of a usual opening auction. Borrow is unknown before 2018 and worst in these names.
**Repair.** Main: short side only; the long side (8 at 5) is a report. Match flat names by gap *side and size*, retail third, volatility. Kill at 8 with the right sign in both gap directions, not 12. The day's volume is a fingerprint, not a filter: it isn't known at entry. Variant 3 (150 a year at 9) is the only one with a door in the session: keep it.

## BL-04 · The night table by kind of word: repair

**The drawer is not LW-01's.** F454's "company" drawer is narrower. **Deal stories and FDA news are in "others" (2.9), and 10-Qs in neither by name.** So 4.7 bounds nothing, part of the high list comes from the poorer drawer, and the kinds must be drawn afresh, results and calls taken out first.
**Counted** with the rule's own move (sector-relative, 15:40, no results or call): high **9,408**, low **4,526**. Error of the difference 2.2 confirmed; a true difference of 5 passes a line of 5 every second time.
**Money.** 5.5 at 4.3 is no trade alone, but a filter for the night book and a cause test.
**Repair.** One priced table of the night by kind, all kinds, no trade. Kill: rank correlation between note rate and night under .3 over kinds with 300 nights, *or* high less low under 4. Friday's split is free. Row two (evening results, no call, over three deviations, against, closing auction to open) takes BL-08 in.

## BL-05 · The crowded emergency room: repair

**Counted from 5-minute bars:** 1,392 falls on 755 days, 1,349 rises on 692 days, control 6,834. Theirs reproduce; no day holds more than 11.
**The number it follows from is soft.** 62.9 with five earlier fallers is **25.8 without its six best days**, worst year -40.
**Forecast too high.** Falls of 6% make 20.0 at 12.6, a flat depth of 4.5% 8.7 at 12.2 (FA-02), rises of 8% sold 19.8 at 13.9. At 5% the control is about 10-12, not 18, and the crowded room perhaps 20, not 32.
**Repair.** Touch at 6% (cases still counted at 5%), otherwise as written; "no item" up to the entry minute, not the touch. Open cases include names *with* news. Kill at 10 stays, on falls and rises pooled; both must have the right sign. New and cheap: run it.

## BL-06 · Did the buyer come?: repair

**The input is faulty.** "Non-retail" flow = all less retail mixes two ways of signing trades (tick rule and sub-penny digit), which agree on little more than half of the prints. The clean fields aren't built. Where private owners buy the dip this *produces* "absent".
**Counted, ranks 1-1000 as the rule says:** 866 absent, 600 came: **144 a year, not 200**. Plain tick-rule flow under -3% finds 793, of which 744 are the same names. Use it.
**Locked names are out, and they were the best:** 72.8 from the auction against 20.8 unlocked (F453).
**Repair.** Main: *every* household name that opened 4-9% down and isn't locked, sold at 10:01, closing auction (1,985 in six years, 330 a year): nobody has priced finding 5 from ten o'clock by retail share. Flow (plain, 09:35-10:00) is a cut. Kill: main under 12 at 8. With an error of 15 the flow cut decides nothing.

## BL-07 · The sag in books that nobody cut: keep, as a free cut

No new cost, and it can kill the word "sag". PF23 was read *without a hedge*, by side, in wild names: part of a sag there is the market from 13:00. Repeat it on the hedged version first. And LL57's names come from cheap pairs, so wild household legs will be few: **count them before reading, and don't decide under 500 legs a cell.** PF33 has refuted half already.

## BL-08 · The second evening: drop

**Counted:** evening results beyond three deviations at 15:30: 8,466 by my clock; without a call today 6,217; never locked **4,185**, 700 a year, 46% of them in ranks 1-1000.
The part inside the session is already priced: news days -1.2 (TS41), late flow -.5 (TS78). What pays, if anything, is the night (-4.3 at 4.1, perhaps 7 beyond three deviations), and a closing auction buys that more cheaply. Move it to BL-04.

**Order I would test:** BL-02, BL-07, BL-01's measurement with BL-03 on one table, BL-05, BL-06, BL-04.
