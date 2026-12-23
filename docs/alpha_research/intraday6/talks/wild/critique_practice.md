# Wild: critique from practice

*Independent critic, 2026-12-23. My counts: 2012-2017 unless a year is given, no returns after an event. SE = standard error, backed out of gross / t of the nearest tested row and scaled to the number of trades: rough, but it shows which kill lines decide nothing.*

**Three faults run through the file.**
1. **Kill lines smaller than the error:** WC-01, 02, 03, 05, 06, 07, 12.
2. **Two rules don't do what the text says:** WC-04 (depth), WC-05 (filter). Both can be mended.
3. **Archives without the minute of publication:** WC-03, 11, perhaps 10. A date isn't an entry time.

| id | verdict | score | gross / cost (my guess) | trades a year |
|---|---|---|---|---|
| WC-04 | repair | 8 | 6 / 2.2 | about 4,000 |
| WC-01 | repair | 7.5 | 8 / 6 | 290, twice that repaired |
| WC-08 | repair | 6.5 | 6 / 5.5 | 800 on 20 days |
| WC-05 | repair | 6 | 15 / 5.5 | 900 |
| WC-12 | repair | 5.5 | 25 / 13 | 430 at -6% |
| WC-02 | repair | 4.5 | 9 / 5.3 | 320 |
| WC-03 | repair | 4 | 12 / 7 | 10 |
| WC-06 | drop | 2.5 | 5 / 6.5 | 250 |
| WC-07 | drop | 2 | 5 / 6.5 | 14 |
| WC-09 | drop | 2 | 8 / 8 | 35, on 6 days |
| WC-11 | drop | 2 | 6 / 11 | 100, 12 bets |
| WC-10 | drop | 1.5 | 8 / 7 | 10 |

## WC-01 · repair
- **Arm A can't be coded as written.** The gap is known when the auction prints; the order must be in by 09:28. Use the pre-market price at 09:25 (`E.gap_seen`); no price, no trade.
- **"Cause known by 16:00" lets the answer in overnight:** 8.6% of the no-cause names get one before 09:25. They belong to neither arm.
- **Count:** arm A 189 a year, not 288 (89 in 2012, 370 in 2017).
- **Many have a diagnosis: their industry.** Before day two's filters, 38% of the no-cause fallers sit on days with five or more, 29% with two or more others of their sector. The fullest days are the rotations of November 2016, June and November 2017.
- **The -35.4 isn't this trade.** It is three sessions, over all falls close to close or in this morning's gap; of the falls dated yesterday only 31% are session falls. The nearest one-day row is TS95, losers that fell by day, open to close: -2.9, t -1.5. Sober: arm A 5-7 at 5.
- SE of B minus A is 12-15; "under 8" is a coin toss.

**Repaired rule.** Residual to the *sector ETF*, session fall of 2.5 deviations, at most two such names per sector and day, ranks 1-2000, cause window to 09:25, gap at 09:25. The 2 x 2 as proposed. Kill: arm A under its cost, or B minus A not positive in four of six years.
LK26's silent rows are now in the trade store: split them into session falls and gaps *before* anyone writes code.

## WC-02 · repair
- The main cell has 38 trades in 2014 and 99 in 2017 (inside the tick pilot). SE about 10; a kill line of 8 decides nothing.
- PF39's sign was seen on 2012-2021, as the authors say. New is the second day, and PF39's long side loses there: 10.6 at the next open, 6.4 at the next close.
- Execution is fine. Add "not locked from yesterday".

**Repaired rule.** All no-cause falls of 3 deviations at 15:40 (224 in 2014, 423 in 2017), sold at the close; private net selling against buying is the split, not the filter; both exits reported. Run it as the evening leg of WC-01. Neither end is in the session.

## WC-03 · repair: a gate, not yet a trade
- **The minute isn't in the archive,** only a release date. The volume curve comes from cases the desk wrote about.
- **Events:** name-days with a headline on an appeals court *and* a patent, 10:55-12:30: 41 in six years, median rank 54. There one patent rarely moves the price by 30 bp. Ten material cases a year is generous: 60 trades, SE 25 or more, spread over five cells.
- **Comparable:** EV53, rulings and probes to the same close, 7.9 (t 1.4). 30-40 is a wish.
- "The patent must matter" is judged with hindsight.

**Repaired rule.** Two plain cells only (owner's win destroyed: sell; owner's loss reversed: buy), companies under $10bn. Enter two minutes after the stock's volume first exceeds three times its 10:30-10:59 level, 11:00-12:00; no surge, no trade. Closing auction. Build only if one month of the page shows real posting times and the full list has 15 such names a year.

## WC-04 · repair, the best idea of the file
- **The depth is wrong.** The median absolute bar of a fat-tailed series lies far below its deviation. Even with the 0.6745 correction, 6 day units are a median **1.8** (2014) and **1.7** (2017) of LL77's deviations, 10th to 90th percentile 1.0-2.8, not 2.5. At 2 deviations LL77 earns 2.0 at 2.1: nothing.
- **Count** (ranks 1-1000, no own cause, fair value without the sector): the state on 59 name-days a session in 2014 and 43 in 2017, with 31,000 and 17,000 touches a year. Supply is ample, so the depth can go up.
- **Fills:** the news that made the dip may arrive after the fill. Report fills with a story within 30 minutes separately.
- "One position per name": say that a fill cancels the opposite order.

**Repaired rule.** State as proposed. Limit at the *larger* of 3 LL77 deviations and 6 day units (day unit = median |5-minute residual| so far today / 0.6745). Out at fair value or the closing auction. Control: same depth, hour and ratio of today's to normal volatility, no hole yet. Kill: not 2 above the control, or not 2 above cost. The bar is LL77's row at 3.5 deviations (8.2 at 2.4).

## WC-05 · repair
- **The filter empties the rule.** "Quarters with more than 12 shocked names left out" fits 4 units. At the rule's 2.5 units the median quarter of an hour has 30 shocked names per side in ranks 1-1000, 63 in 1-2000 (2014); only 10% and 2% of the quarters survive.
- It rescues nothing: LL57 pays without it. SE of top minus bottom third about 5.4; a kill line of 4 can't work. Expect 15 against 13.7, not 17.

**Repaired rule.** Shocks at 3 units; weight each joint shock by 1 / (names shocked in that quarter of an hour), no cut at 12. Rank J within fifths of daily correlation, over all LL57 / LK64 text pairs. Verdict on the slope across thirds in six years, and on variant (a). A cheap sort of an existing trade list.

## WC-06 · drop
- **Its flow condition did nothing as a filter:** PF57 "own flow not against" 4.7, every laggard 4.8. Flow that can't move the price, TS68: 0.2-0.4 on 93,639 trades. After an order ends, FL84: 0.3.
- By the authors' count (38% passive, 41% aggressive) a wall is noise.
- SE 3.3, for a difference 4.7: "4 above both" can't be read. If PF57's trades are open anyway, split them once by volume over 2x.

## WC-07 · drop
14 events a year, SE above 20 against a hoped-for 12, and the comparable row is negative (NE48 -2.4). Make it a column of FA-13, without an ID.

## WC-08 · repair
- **Count confirmed:** 121 thin sessions (15-24 a year), known at 11:00.
- **Who is absent?** 69 fall in August, November and December. February, March and May add 37: after a wild month an ordinary day looks thin against a 21-session median. That is calm after a storm, not an empty desk.
- **The evidence comes from early closes** (12.2 for the fade, 14 sessions in my panel, sign already seen). Don't pool them with full days.
- FL85 (lunch, 2.4 to the close) and PF31 (calm 2.6) argue for a small number. But the SE by day is about 2, so its kill line works. Charge 1 bp more for the spread of a thin day.

**Repaired rule.** Thin = trades 09:30-11:00 under e^-0.2 of *both* the 21- and the 63-session median, full sessions only. The 20 largest residuals per side in ranks 1-600, no own cause, netted sector hedge, closing auction. Control matched on VIX. Kill: not 4 above it, by day.

## WC-09 · drop
Eight storms, six names that move together: eight bets, no result can be told from luck. "Insured value of that stretch of coast" is no dataset we hold, so the rule can't be coded. The advisory averages model runs that reinsurers bought hours before. Median ranks 521-992; in and out at the market with hedge 8.

## WC-10 · drop
Headlines naming the Register: two member name-days in six years; duties, payment rates or fuel quotas, 11:10-11:45: six. From general knowledge, not our data: large payment and fuel rules usually come with a press release. Probably under the authors' own kill line of 20 a year. Count one year of filings first; until then there is nothing to test.

## WC-11 · drop
State archives rarely carry the minute, so "ten minutes after the last publication" would be assumed: look-ahead. Median ranks 1059-1844, cost 10-13; ISLE is in the universe on 398 of 1,509 days. Twelve bets a year for eight scrapers, and a gross without any row behind it.

## WC-12 · repair
- **Thresholds from the future:** thirds "within the same hour" need the whole sample. Fix the cuts from previous years.
- **Power:** a third of PF45 has SE 21, a difference 30; "under 25" can't be judged. The 90-minute exit costs 7-8 more and cuts short a trade that pays to the close.
- Keep PF45's entry five minutes after the touch. Its subset was chosen on 2012-2021, so 2018-2021 judges only the split.

**Repaired rule.** PF45's -6% row (7,855 trades, 20.0 at 12.6), its entry, closing auction. Share of the fall in the three worst completed 5-minute bars, cuts per hour from the two previous years. Kill: top minus bottom third under 15, or top third under 25.

## Order
LK26's split first, then WC-04 at the repaired depth, WC-08, and the sorts WC-05 and WC-12. No data build before a month of the court's real posting times.
