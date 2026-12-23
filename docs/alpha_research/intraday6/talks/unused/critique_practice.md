# Unused data (UD): critique, lens practice

*2026-12-22. Independent critic. [m] measured in the 2012-2017 table, [c] counted by me from prices, volumes, quotes and filings up to the decision or fill minute (no later return), [g] my guess.
I rebuilt the pinned list; no forbidden file opened.*

**General**
- **The pinned list can be rebuilt [c]:** 22,358 target-days in 454 names (they: 26,047 in 567), 14.8 a day, 199 detector mornings (they: 189). One fund slips in (XLF, spin-off of September 2016): stocks only.
  Consideration is unknown on two thirds of the days.
- **The seller is real, "every day, every hour" isn't [c].** Mean signed share to 15:30 is -6.2%, but the daily deviation is 22% and 38% of name-days aren't net sold. Blocks are 14% of volume and 40% of the effect; without them -4.3%.
- **Pinned targets aren't that cheap [c]** (1,075 name-days in the quote sample): quoted spread at midday 3.4 median, *4.9 mean*; 10:00-10:30 3.7 / 5.5; first half hour 4.5 / 7.4. A market exit costs 1.7-2.5, not 1.5. The engine charges by size rank:
  give these names their own spread.
- **Fees** (.2 a side) are missing everywhere.
- **Money, not bp, is the limit.** With the engine's cap of a tenth of the minute, a fill at 12 bp averages **$14,000** and 39% get the full $25,000 [c]. UD-01 at 3-4 bp net is some $5,000 a year.

| id | verdict | score | gross [g] | cost | trades a year |
|---|---|---|---|---|---|
| UD-01 | repair | 8 | 4.5 | 1.6 | 1,075 |
| UD-04 | repair | 7 | 25 | 8 | 450 |
| UD-02 | repair | 7 | 9 | 3.7 | 33 |
| UD-03 | repair | 6.5 | 5 | 2.8 | 350 |
| UD-06 | repair | 5 | 2.5 | 2.8 | 1,000 |
| UD-11 | repair | 5 | 4 | 1.6 | 370 |
| UD-05 | repair | 4.5 | 5 | 4.5 | 1,000 |
| UD-13 | repair (filter) | 4.5 | 0 | 0 | 0 |
| UD-08 | repair (one cut) | 4 | 4.2 | 5.4 | 6,000 |
| UD-09 | repair | 4 | 5 | 3.3 | 200 |
| UD-07 | drop, a line in UD-01 | 3 | 3 | 2.1 | 88 |
| UD-10 | drop | 3 | 2 | 2.5 | 35 |
| UD-12 | drop, an alert | 3 | 10 | 18 | 15 |
| UD-14 | drop | 2.5 | 5 | 9 | 160 |

## UD-01 · The lone dip: REPAIR, test first
- **Count [c], lone:** 2,357 / 1,780 / 1,228 / 635 a year at 5 / 8 / 12 / 20 bp; without a story or 8-K since the last close **1,075** at 12. No name or day dominates.
- **42% of the fills come 10:00-10:30**, when the session VWAP is half an hour old and still holds the opening. Report from 10:30 apart: 619 a year.
- **12% aren't limit fills:** the price already stood below the limit when it was set.
- **Pierced and back:** in 55% of fill minutes the VWAP is above the limit, in 9% by over 5 bp (14% at the 20 bp bid). A stray print can create such a fill.
- **Repaired rule:** limit from the VWAP at the end of the last five-minute bucket, checked with the "lone" state every five minutes, cancelled at a story. *New order only if the last price is above the limit.* A second count of fills requires the minute's
  VWAP at or below the limit. Killed under 3, broken deals in, *in the 10:30-15:30 part too*.

## UD-04 · The customer falls in the session: REPAIR
- **Cost is wrong.** LL29's suppliers at 12:00 were charged **9.7**, in the closing auction 5.4 [m]. 5 is the auction's price. Say 8.
- **Count [c]:** 2,722 supplier events at 2.5 on **1,745** customer-days (5,510 at 2.0; 1,431 at 3.0), against 1,394 on 593. The rule names neither the look-back of the deviation nor how long a 10-K link lives, so two coders get a factor of two.
- **The arithmetic warns:** share x move has a median of 43 bp at 2.5 [c]. LL29's 55-75 is *more* than the whole claim. 25 is honest.
- **It overlaps LL29** (12:00 and close). Show the trades whose shock starts after 10:30 *and* that LL29 lacks.
- Shorts: small suppliers held three nights; drop those under Rule 201 or dear to borrow.
- **Repaired rule:** residual deviation over 60 sessions, links up to 400 days after `known`, share x move at least 40 bp, one entry per supplier in three sessions, enter at the market; second arm: same trigger, *closing auction the same day*. If the auction
  arm earns as much, the session entry is worth nothing. Mean by customer-day. The enlarged graph (6.2 [m]) only as a control.

## UD-02 · Deal morning: REPAIR (small)
- **"Bid at the midpoint" can't be tested:** we have no quotes by minute. Enter at the 10:30-10:35 VWAP.
- **Cost [c]:** ten such mornings in the quote sample, spread 10:30-11:00 median 4.2. So 2.1 + 1.2 + .4 = 3.7.
- Inputs are known at 10:30. Volume is no limit here.
- 33 a year on 199 mornings: a mean under 8 can't be told from the drift. The median rule is right. Exclude ETFs and names already a target.

## UD-03 · The signed price in the opening auction: REPAIR
- **Count [c]:** with the fair start 2,800 openings (plain close 3,158), without an overnight story 2,408, after the pre-market filter 2,123: **354 a year**, not 667.
- **The pre-market filter is empty:** 91% of the remaining mornings have no pre-market print. The story filter does the work: only 3 openings worse than -150 bp are left (of 25), so the tail is about .5 bp, not 2.1.
- **Size:** limit-on-open fills are capped at 5% of the auction. All trading of the first minute has a median of $183,000, so under $9,000 a fill.
- As many open 12 bp above (3,020): bounce is most of it. TS27's 12.2 to the close [m] was earned at two *units*, a much larger dip.
- **Repaired rule:** out in the closing auction (main), 11:00 as variant at 1.2 + 2 + .4. Killed under 4 or if calm stocks earn half.

## UD-06 · The fund's own receipts: REPAIR
- **Cost [c]:** quoted spread, mean of 09:35 and 15:50, over the funds named: **2.7** (IBB 6.2, GDX and ITB 4.2, KBE 3.6), plus fees 3.1. More than the forecast.
- The file is complete for every fund and dated right [c].
- FT21 was entered *in the opening auction*; at 09:35 part is gone.
- **Repaired rule:** eleven funds (XLB, XLE, XLI, XLK, XLP, XLU, XLV, XLY, IYR, SMH, XRT; 2.0), two against two, in at the opening auction, out at 15:50 or in the closing auction (2.4 + fees); 09:35 as variant. Cap at 5% of the opening auction. Killed
  under 2.5. Its value is the answer about FT21.

## UD-11 · The seller's last hour: REPAIR
- **Count [c]:** 804 fills a year before "lone"; **54% of them in the first five minutes**, because the price stood below the limit at 15:00 already.
- 53 a year fill after 15:45, when no closing order can be sent on the NYSE: the variant "out in the closing auction" must stop at 15:44.
- **Repaired rule:** only names above their limit at 15:00; some 370 a year. Five names a night at most. Compare with the *same names held overnight without a dip*, or the drift is taken for the effect.

## UD-05 · The makers' delta: REPAIR, last in the queue
- **The file can't show what the story needs.** 13F holds long options only, at quarter end, public 46 days later. At an expiry the reported front strikes have been dead for one to four months: what is left is a trait, "many options for its volume".
- **Data break [c]:** lines fall from 38,000 (June 2015) to under 20,000 from 2016; `suspect` rises from 1-2% to 13-22%. Form thirds within the quarter, suspects out.
- Relatives: FL76 -.3, TS63 -.6, FL79 .3 [m]: no expiry effect anywhere.
- **Repaired rule:** ranks 1-500, closing auction, all weeks; report big less small book first (large sample). The expiry difference is read only if that is over 1.5.

## UD-08 · No dip where a finished buyer stood: REPAIR, one cut on stored trades
- **The forecast is too high.** FT21's 5.2 [m] belongs to 5% tails, over two sessions, .9 of it at night. From 13:00 to the close that leaves about .9 in the tails, perhaps half in thirds. The gap will be near 1, not 3 [g].
- Even kept trades at 5 don't pay 5.4. Only the interaction could; it takes an hour and the error is .8. Report ranks 1-500 with the closing auction. Under 2: closed.

## UD-09 · The wrong side crosses: REPAIR
- **Not codable:** by "median of the same half hour over 20 sessions" I count **4,136** half hours on 3,019 name-days in 367 names, against 834 and 1,652.
- **Repaired rule:** volume over 5 times `dv20` of its buckets *and* over $1m, signed share over +.5, blocks taken out, first case per name in ten sessions, not in the first five sessions after the deal. Then only the count of ends over +200 bp against the mirror.
 

## UD-13 · Two standing rules: REPAIR (half)
- **Pinned targets out of every other book: yes**, free and known before the open.
- **The buy-in rule rests on nothing:** -9.7 to 10:30 has t -.9, +13.6 has t 1.8, and one session early or late gives 6.7-7.0 [m]. Only count it on stored trades.

## Dropped
- **UD-07:** 88 fills a year, difference error 1.5 on a gap of 2. Its exit at the market costs 1.7-2.5, not 1.5. A line in UD-01's table.
- **UD-10:** 207 days with the gap limit [c], 35 a year. IWM against SPY was charged 2.9 in LL16 [m]. 3 bp at an error of 2.
- **UD-12:** "no trade by 10:00" also catches sleepy names: name-days empty to 10:00 are 2.6 times those empty to 14:00 [c]. 15 trades a year at 12-20: an alert.
- **UD-14:** FT12, the same shape, 2.5 at 9.6 [m]; one year seen, a third noise.

## Order
UD-01 with 11 and 07 as lines, UD-03, UD-02 (one list, one build); then UD-04; UD-06; UD-08's cut; UD-05 and UD-09 if a run is free.
