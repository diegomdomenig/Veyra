# Macro: critique, lens PRACTICE

*2026-12-22, independent critic. Counts are my own from the five-minute panel 2012-2017 (moves inside the event bar, none after an event). "Noise" figures are unsigned standard deviations over all sessions, or marked (guess). No trade was priced, nothing after 2017 was opened.*

## Three faults that run through the file

1. **Pair arithmetic mixes legs and pairs.** The engine books each leg as its own trade and `gross` is per dollar of each leg (`_cross.net`, `r3` statistics). LK64's 10.5 at 5.3 is therefore 21 per *pair* at 10.6. MX-01 has a median split of 34 bp *between* two names. If all of it closes, each leg earns 17. "12" means 70% closes; the kill line "under LK64's 10.5" means 62%. LK64's splits are two *daily* deviations, several times larger, and give back a small part.
2. **The ruler (R5) takes a slope difference for a reversal.** "Day slope minus slope in the bar" can come from the *mix* of days: the day slope is dominated by nights and other news. It is an upper limit of the prize, not a forecast. MX-02, 04 and 10 rest on it.
3. **Small event counts are quoted without their noise.** At least six of the twelve can't reach t 2 on 2012-2017 even if their own forecast is exactly right.

Also: the **2012 statements came at 12:30 (5) and 14:15 (3)**, none at 14:00. MX-01 and MX-08 say "the 14:00 bar". Read the minute from `fomc.parquet` (`_macro.fomc`). Minutes are at 14:00.

---

## MX-01 · Twins at the market's minute: REPAIR, 6
- **Objection:** fault 1. Honest gross for both legs is 4-6 a leg (25-35% of the split) against 5.5-6.5: under water.
- **My recount** (same filters, my reading of "unit"): 587 trades after the cap on 164 days, median split 37 bp, quartiles 28 and 50. So 100-140 a year. Splits over 40 bp: 43 a year; over 60: **17**; over 80: 6.
- **Repair:** one stock was hit, so pay for one stock. Main = only the leg that moved more against its *sector fund* in the bar, faded, sector fund as hedge, auction exit; split at least 30 bp; statement minute from the table. It collects the whole displacement for one stock's cost (LK64's loud leg: 13.4 at 7.8). Both legs: variant. Kill: under 7, or within 3 of the with-habit half. Pool the oil minute (MX-11) into it.
- **Numbers:** 8 at 6.5, about 90 a year. Look-ahead clean: the habit uses earlier sessions only, provided a split earlier *the same day* is excluded too.

## MX-02 · Refiners at the oil report: REPAIR, 6
- **Objection:** fault 2, and power. The pair's scripts look names up by ticker; MPC, PSX and HFC are stored as `MPCw`, `PSXw`, `HOC`, so **three of the largest refiners were missing**.
- **Recount with them:** slope on XLE next to SPY in the Wednesday bar 1.27 (1.36 without them), other days .87, close to close on days without a report .67 (.62). The fact survives, a tenth smaller. But XLE's median bar is 23 bp at 2 units and 28 at 3, so the *whole* prize is 14-17, not 15-20, and 12-15 assumes all of it comes back the same day. I'd say 7.
- 181 Wednesdays over 2 units, refiners along on 144. The basket against XLE has a daily noise of 140 bp, perhaps 85 from 10:35 (guess): error 7 on 144 days, **10 on the 65 days left by the second line**. The filtered version can't be proven.
- **Repair:** run the plain drag first; it needs no EIA file, only the publication calendar. Fetch the file only if it makes 6. Then use the second line as a *contrast* (imports and remainder against runs), not as the main sample. Trade it if imports + remainder, less their four-week means, point the way USO moved and exceed half of the absolute change in stocks. Ids as above. ALJ was never in ranks 1-1000 and CVI only in 2013; both are majority-held (thin float, borrow): leave them out.
- **Live:** the balance table is out at 10:30, but the site is slow at that minute; decide at 10:35, no trade without the table. Cost 5.5 is right.

## MX-03 · The round trip: REPAIR (light), 7
- **Objection:** all names of an event stand on one side (all stuck low, or all high), hedged with SPY. If energy didn't recover, this is one sector bet of 25 names. And the leg isn't defined well enough to code.
- **Repair:** (a) at each five-minute close t from 10:15 to 15:10 look at the last 36 bars: U = the extreme, S = the opposite extreme *before* U; |S-U| at least .7 daily sigma; price at t within .1 of the leg from S; then 60 minutes of rest. (b) The name's sector fund must itself be back within a quarter of its own leg; hedge with the sector fund; at most five names a sector. (c) Control: the same hole-only displacement at the same clock time when SPY has recovered less than half.
- **Numbers:** 5-6 at 3.5 (ranks 1-500 midday: half a spread 1.6, auction 1.2, hedge). Perhaps 350-450 names a year after (b) on 27 days; the days are the sample, error about 3.5 (guess).

## MX-04 · Crop report at noon: REPAIR, 5
- **Objection:** 35 noons. A basket of three chicken names has some 70 bp of noise to the close (guess), so the error is 12 and the forecast 10-14: t of 1 if right. Under the testing brief's floor of 150 trades. The missing 25, 15 and 9 average 16; 10-14 assumes nearly all of it arrives. PPC had rank 1,559 in 2012, 1,281 in 2013, 813-952 later, and one holder with three quarters of the shares; SAFM 1,214 in 2013, then 738-880. Cost 5.5-6, not 4.5.
- **Repair:** use *every* report noon since January 2013 (about 70), no threshold, position proportional to the fertiliser bar (capped at 3 units). Same tilt on non-report noons as control. This doubles the sample.
- **Numbers:** 7 at 5.5, 42 name-trades a year. Dates are announced ahead: no look-ahead.

## MX-05 · Bank scare handed back: REPAIR, 5
- **Objection:** sign turned after seeing it; 102 nights in clusters. SPY from close to 10:30 on nervous nights has some 75 bp of noise (guess): error over 7, and four more years bring about 68 nights. At 10 bp, 2018-2021 can't prove it either. The mirror also made 9.2, so the excess over drift is smaller than 23.7.
- **Repair:** drop the TLT condition (138 events, nearly the same result); main exit = the *tested* next close, 10:30 as the variant; control matched on SPY's move that day *and* the previous VIX close, banks not broken. Judge the difference only.
- **Numbers:** 10 at 1.7, 23 a year.

## MX-06 · Jury on yields, bond still: REPAIR, 5
- **Objection:** 9 a year. TLT's noise from 12:00 to 15:00 is 35 bp, so 55 events give an error of 4.7 against a forecast of 4-6.
- **Repair:** three of four votes and none opposed, 12:00, TLT under half a unit: I count **147 events, 25 a year**, error 2.9. Unanimity becomes the variant.
- **Numbers:** 3 at 1.0. Visible only if the truth is near 6, but cheap (funds alone), and it answers who waits for whom.

## MX-07 · Bond day with a veto: DROP, 2
- The veto almost never speaks. TLT over 1 unit at 12:00: 412 days; unanimously against: **9** by my count (25 by theirs), 21 with three votes. At TR-13's own 1.5 units: **2 of 189**. Even 25 days (6%) move the mean by under 1 bp, and the kill test has an error of 7-12.

## MX-08 · After a jump the difference is noise: REPAIR, 7
- **Objection:** 7 at 6 is a wash, and 7 is LL64's best cut, not its mean (4.2). On statement days LL18's near twin lost 3.3 on 5,442 trades.
- **But** it's the only door of the alibi house with real power: 313 days, 50 balanced names; error 1.5-2 (guess). Test it *first*.
- **Repair:** auction exit as main; ranks 1-200 (half a spread 1.4, times 1.5, plus 1.2, plus fees: 3.5) with 201-500 as variant; the **ten** largest a side with a residual of at least 20 bp; statement days *out* of the main rule, reported apart; the largest residual must have the same sign against the twin where one exists. Fix the day slope: 120 sessions, daily returns, next to SPY.
- **Numbers:** 5 at 3.5, about 900 a year (guess; at most 1,500).

## MX-09 · Credit doesn't answer: REPAIR, 4
- **Objection:** 84 events. SPY's 60-minute noise is 18 bp on ordinary middays and about double after a jump (guess): error near 4 for a forecast of 3-5 and a kill line of 3.
- **Repair:** use all 776 jumps (my count; 784 theirs). HYG's share of its implied move, in thirds: lowest third faded, highest third followed, 60 minutes; the difference is the test. Error of a third about 2.
- **Numbers:** 2.5 at .8, 85 a year. HYG's tick is about 1 bp and its implied move only some 3 units, so the share is noisy: use its volume-weighted price in the bar, not the last print.

## MX-10 · The creep: DROP, 2
- The prize is at most 8, the forecast 4 at 3, on 120 trades in six years; XLU against SPY over two and a half hours has some 35 bp of noise (guess), error 3. None of the seven walk-against-jump differences is significant. MX-06 asks the same at a third of the cost.

## MX-11 · Twins at the oil minute: DROP as an idea, 2
- 72 trades in six years, none in 2013-14; the same mix-up of legs and pairs. A reported cell of MX-01.

## MX-12 · Builders at new home sales: DROP, 3
- No sign, no mechanism chosen. The proposed judge is blind: 25-33 events in 2005-2011, when builders swung 3-4% a day; with some 200 bp to the close (guess) the error is 35-40 bp, so |t| of 2 needs over 70 bp against a hoped-for 20-40. It would be dropped by construction. Keep the finding in R1.

## Findings R1-R7
R1-R3 are useful; R3 (XLF's tick) should reach every tester who measures banks by the minute. **R5 needs the words "at most".** R6's order should be: **MX-08, MX-03, MX-01 (one leg), MX-02 plain, MX-06**; then 05, 04, 09. MX-01, 03 and 08 remain one effect: if MX-08 and MX-03 both fail, don't test MX-01.
