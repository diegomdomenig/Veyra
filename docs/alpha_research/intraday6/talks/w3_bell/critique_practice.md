# Critique w3_bell: practice

*2014-2017. "Counted" = my counts on the engine's own trade lists (S-01, ST-02, PF41) joined to `a_clean.parquet` (no tick-pilot filter, only news as "item": good to about 15%); keys and costs, no returns. bp throughout; guesses are mine.*

**Three faults that run through the file.**
1. *Counts on stand-ins.* On the real lists RB-02, RB-03 and RB-06 move by a quarter to a factor of two.
2. *What is left after 10:00.* Tested relatives are mostly over by then: EV21 16.5 of 23.6 by 10:30, PF8 9.4 of 9.8. RB-04 and RB-08 assume otherwise.
3. *A long queue follows yesterday's riser* (2.2 times after 4 sigma, their own count), and yesterday's risers fall by day (EV21, S-01, SH-10's grid 19.1). Equal gap doesn't remove that. Every queue slope also needs **equal return yesterday**.

| Idea | Verdict | Score | Gross / cost | A year |
|---|---|---|---|---|
| RB-01 | repair | 7.5 | 6 / 9 (test) | 1,180 |
| RB-02 | repair | 7 | 12 / 5.4 | 280 |
| RB-10 | repair | 7 | rules | - |
| RB-06 | repair | 6.5 | 17 / 12.5 | 340 |
| RB-09 | repair | 6.5 | 6 / 4.7 | 380 |
| RB-05 | repair | 5 | 9 / 5.6 | 220 |
| RB-03 | repair | 4.5 | 25 / 5.2 | 1,000 |
| RB-04 | repair | 4.5 | 6 / 5.4 | 510 |
| RB-07 | drop | 3 | 6 / 9.5 | 260 |
| RB-08 | drop | 3 | 6 / 7 | 120-140 |

## RB-01 · The gate: repair
**Counted:** silent long queues 566 up, 661 down (their 1,180 holds), on 851 days; the 20 fullest days hold 23%, so cluster errors by day.
**Objection.** Half the test is falls, but RB-06 says a fall with a long queue ends *sooner*, RB-01 that it goes on.
**Repair.** Up and down apart; **gaps up decide**, gaps down are reported. Add thirds of yesterday's return in sigma to the matching (gap x first five minutes x yesterday). Kill lines stay, on the up side.

## RB-02 · Tonight's buyers were in line: repair
**Clock is clean:** queue known by `open_t`+5, order in by 15:50, no extra cost.
**Counted,** with PF39's own trigger rebuilt (retail buys to 15:40 over 3x the 60-session *median*, net bought, up 2 sigma by the close as stand-in): 2,460 a year, 2,100 clean, **278 long**, 417 short. Silent: 79 long, 242 short.
Gap share: 174 of the 278 sit in the top third; the lower thirds hold 41 and 63.
**Error.** PF39 gives 250 a trade, so long less short has 10, inside silent names 16. "Dead if under 8" is less than one error: a coin toss.
**Repair.** Decide on **one slope of log(1+q) over all 2,100 trades**, inside thirds of gap share and of yesterday's return. Alive if positive in silent names *and* in three of four years; dead if zero or negative.

## RB-03 · Don't sell what was queued yesterday: repair, as a column
**Counted on S-01's real list** (1,134 a year): queued yesterday **11%, 127 a year**, not a fifth and 230. Today's line stands in 24% of those against 14.5% of the others, not 31 against 16; an *empty* line is equally common in both (31 / 30%).
**Arithmetic.** If the 127 make 8 instead of 24, the rest gains 2. Their mean has an error of 14: the kill line at 15 decides nothing.
**Repair.** Swap test and report. *Test, not tradable:* S-01's trades by **this** morning's queue (166 long, 329 short a year; forecast 8 against 30, error 15), as a slope. Only if that holds is yesterday's queue used, as a weight. No kill on the left-out cell.

## RB-04 · Loud mornings: repair
**Objection.** 11 from 10:00 isn't honest. PF8 (the public bought before the bell) had 9.4 of its 9.8 by 10:30. Its night is PF39's only if a frenzy follows: 24% of cases.
**Repair.** Pay no spread: same names, bought by **limit-on-close, decided 15:40**, out in the next opening auction (5.4), names already in RB-02 left out. Report 09:41 and 10:00 to the close beside it. Dead if long less short is under 6 by night.
For the coder: first ten minutes = clock buckets 0 and 1, names open by 09:33; normal = 20-session mean of those buckets.

## RB-05 · The crowd's dip: repair
**Objection.** (a) The trigger is a second home-made reversal score beside PF23. (b) "The sign must turn" with an item is already answered: PF23 with news still pays +1.8, and NI-01 is about overnight gaps, not falls since the open.
**Cost** holds (PF23 to the next open 5.6).
**Repair.** Take PF23's own 13:00 buys with public net buying over +0.1 and 1.5x prints, silent; one slope on log(1+q), habit 1 or more, inside thirds of PF23's score and of yesterday's return. With an item: *smaller*, not opposite. Dead under 6 from top quarter to lower half. Drop the limit variant.

## RB-06 · A second unit where the public bids: repair
**Counted on ST-02's own household list** (chosen at 09:25 from pre-market prices, as traded): **1,031 a year**, not 725. Not long: 842; of these with public buys over sells in the first two buckets: 469; long with a bid 102. Take off their 27% lost to Rule 201: **about 340**, not 150. A name with a habit under 1 or a dirty morning simply has *no proven long queue* and stays in.
**Cost is too low.** After deep gaps spreads are wide: F453's exit at 10:00 cost 13.0 with one auction and a hedge, NI-01's bought class at 09:41 15.6. Take **12.5**, not 10.
**Gross.** F453 has 47% left after 10:00: 23 of ST-02's 49.9, NI-01's bought class 22 from 09:41. Guess 17.
**Repair.** Main: ST-02's household names, not locked at 10:00, public net buying since the open by shares, sold 10:00-10:02 at the market, out in the closing auction, whatever the queue. Queue only as a slope on it. Dead if under 17, or under 8 above the same unit where the public sold. Ranks 1-1000 (74%) apart. Borrow must be charged.

## RB-07 · The queue with a reason is spent: drop
One point above cost by its own table, and the cost is too low: names that just gapped 1.5 sigma at 09:41 pay 9-10, not 8. The best relative (EV72, 5.7 / 1.6) mixed both kinds; upgrades *rise* after the open (EV122 +3.2). The item half of RB-01 asks the question without a new trade.

## RB-08 · The empty bus: drop
**Counted:** 120 a year (theirs 140), 12 of them in S-01's list. The effect is mostly gone at 10:00 (EV21 keeps 7 after 10:30). 6 at 7 before borrow, error 14: it can neither win nor lose. RB-03's repaired test asks the same with three times the names.

## RB-09 · The name's own reinvestment: repair
**Counted:** 1,460 nights a year at 0.5-1%, 1,143 with three earlier pay dates, **upper third 380**. A long line on the next pay date in 17% of the upper third, 5% of the lower. The trait persists weakly (rank correlation 0.31) and isn't the retail share (0.12): good.
**Missed:** the upper third is simply **large** (median rank 446 against 1,151), and the pay night is better in large names (ranks 1-500 at over 1%: 23.0 against 14.5).
**The error is better than they think:** PF41 made 4.0 with t 5.1 on 7,494 nights; for 1,500 against 3,000 that is 2 to 3, not 5.
**Repair.** Thirds of the trait *inside* three size groups (1-500, 501-1000, 1001-1500); retail share above the median beside it (at over 1% it sorted 19.5 against 0.9, so it is the rival to beat). Dead if under 4 above the lower two thirds inside size, or if nothing is left inside halves of the retail share. No short variant: 12.9 at 10.6 is taken.

## RB-10 · The robot, the wall and the clock: repair, then use
- **20 shares is the wrong unit.** Counted (5 or more prints, ranks 1-1500): the rule wipes out 6% of name-days under $20, 24% at $100-200, 37% at $200-500, **82% over $500**. Use *under 20 shares and under $1,000 a ticket*.
- **"More than 60 surges" looks ahead.** Of 37 such mornings in the news-only panel, 25 are known from openings by 09:30, 35 from openings by 09:34. For entries before 09:45 count only surges known at the entry minute; from 10:00 the day's count is fine.
- **Clock:** right. Only 1% of ST-02's household names open after 09:35, so `open_t`+6 costs little.
- The one-cent control is sound: over a third of `op_n` in only 6% of long queues.

## Order
RB-10's fixes, RB-01 (up side), RB-02, RB-09, RB-06. RB-03's column and RB-05's slope only if RB-01 passes; RB-04 last.
