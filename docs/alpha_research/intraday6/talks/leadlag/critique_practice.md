# Critique of "leadlag": practice

*Independent critic, 2026-12-22. (K) = my own count on 2012-2017 or 2013/15/17; (M) = tested trade; (G) = guess. No price after an entry was read. The LD-02 count reads 09:30-09:35, before its entry.*

## Four faults that touch several ideas

1. **The "guidance" is not guidance.** The count behind LD-11 (1,387 sources, 2,667 flat peers, shares 5.4% and 5.8%) comes from the kind `+mid` in `events_more`, which is *names in mid-session movers lists*. Rerunning the talk's script gives `+mid` 1,387 / 2,667, the same numbers. Real guidance is `story` with tag `guidance`, no results in the last week. LD-03 and LD-10 must use that tag too.
2. **The learned slope has no history.** `D.history` starts in 2011. The share of source-peer pairs with 6 past events is 16% in 2012, 47% in 2013, 72% in 2014, 85-92% later (K). "Data: have" is wrong for 1,250 sessions; daily residuals back to about 2005 must be built, or 2012-2013 say nothing.
3. **LL32's 19 bp was earned with a filter the new rule drops.** LL32 trades only pairs whose slope has t of 2 or more. Of LD-03's trades 30% would pass (K). The subtraction is also approximate: main keeps one trade per name and day, so some news shocks are displaced by 09:45 trades.
4. **Open orders need buying power.** LD-01 rests buys and sells in some 250 names: 500 orders of $25,000, $12.5m outstanding for a book of $1m. Place an order only when the price is within one deviation of its limit.

## Per idea

**LD-01 · Resting orders in well-explained names: REPAIR, 7.5**
- The frequency holds: 2,310 / 3,733 / 2,876 first fills in April-December of 2013 / 15 / 17, about 3,400 a year with 40 a day (K). The order lies 72-78 bp from fair value.
- 20-29% of the fills fall on ten days, up to 171 on one. In 5-7% the price is already through when the order would be placed.
- 27% of the fills come in the first five minutes: at 10:30 the 60-minute average contains the opening, while the deviation is measured from 10:00.
- Holes: fixed or moving target; price already through.
- *Repair:* 11:00-15:00; deviation scaled by the usual volatility of that half hour; order only within one deviation of the limit; none if already through; target fixed at the fill. Test LL77's anchor on the same names and days.
- 7 gross (G), 2.4 cost, 2,500 a year.

**LD-02 · Unexplained gap: REPAIR, 7**
- The talk counted 3,341 without the rule's own conditions. With neighbours printed: 3,087. With three quarters still standing at 09:35: **1,459 in six half-years, 490 a year, not 1,000** (K).
- The median gap has lost 27% by 09:35. The three-quarters rule therefore removes the gaps that are coming back and keeps those that have not: what remains stands at 106% of the opening gap.
- 823 have a heavy auction. LL58's gross without the heavy auction falls from 52.5 to 35.9 (M).
- Cost: half of 8-9 at 09:36 (dearer than the half hour's median, dearer still after a gap), half of 5 at 10:30, hedge 1: 8, not 7.
- *Repair:* enter when at least half and at least 50 bp stand; report the classes 50-75%, 75-100%, over 100% apart; heavy auction as main, all auctions as the variant.
- 12 gross (G) at 8, 550 a year in all auctions.

**LD-03 · Noon account: REPAIR, 7.5**
- By the written rule 7,627 trades in six years: 238 in 2012, 1,005 in 2013, 1,400-1,700 a year after (K). Not 700.
- The debt is not the peer's own noise: the source's part has a median of 34-69 bp, the own move 19-28 (K).
- Median half-spread 2.5 at rank 515, so cost is 2.5 + 1.2 + 1 = 4.7, better than the 6 stated.
- Gross: LL23 leaves 4.8 at noon with a fixed slope (M). Nine needs the slope to double it.
- *Repair:* history from 2005; main with pair t of 2 or more as in LL32, shrunken slopes as the variant; guidance by the right tag; say that "source's mean slope" is over its ten peers. At least 4 half-spreads.
- 7 gross (G) at 4.7; about 380 a year with t, 1,300 without.

**LD-04 · Resting on the side of the debt: KEEP, 6.5**
- Clean and tradable: few names a day, the debt is known when the order is placed.
- Adding LL77's 2.0 to all of LD-03's gain counts too much: a fill at 14:30 has little of the day left.
- Power: 1,500-1,800 fills give a standard error of about 3; right against wrong side has one of 4, so the kill of 6 bp is only just readable.
- 8 gross (G) at 2.6, 280 a year.

**LD-05 · Lone faller: REPAIR, 7**
- Inputs and costs are right; a buy, so Rule 201 does not matter.
- Too few to judge as written. PF45 has t 3.2 on 2,546 trades, a standard error of 12. 695 trades have over 20, and the kill "1.3 times the herd" cannot be read.
- "Median of ten text peers" needs a minimum: the count used four.
- *Repair:* main = ranks 1-1500 (1,349 events by the talk's count, not rerun), ranks 1-1000 as the cut; at least four peers with a price; judge lone against herd over both sides together with LD-12. Report the headline stop (14% of the trades) as a difference on the same trades.
- 25 gross (G) at 13, 225 a year.

**LD-06 · Loud leg by level and explained share: REPAIR, 6.5**
- LK64's code already requires 1.5 deviations of level. So "level beyond 1.5" *is* the parent (13.4), and "under 1.5" is a new population that nobody has traded.
- "No cell with 12 or more" among four cells is a kill that luck passes: the parent's error is 2.1 on 4,119 trades, about 4 per quarter.
- *Repair:* main = parent plus the report exclusion, top half of explained share, one number. Kill: not 4 bp above the bottom half. The under-1.5 cell is the control.
- 13 gross (G) at 7, 350 a year.

**LD-07 · Heavy breakout by a stock's nature: KEEP, 7**
- Best-powered test on the page: 21,107 parent trades, so a difference of 5 bp has an error of about 2.3. One line of code on PF33.
- Against it: ranks 1-300, where explained share is highest, gave 7.0 against 8.4 for all (M).
- 9.5 gross (G) at 6.5, 1,400 a year.

**LD-08 · Old fades where the spread is half: REPAIR, 6**
- The premise is mostly rank. Inside ranks 601-1200 the well-explained names have a half-spread of 2.85 against 2.8-3.7 for the other fifths; inside 1-600 1.50 against 1.5-2.3 (K). The saving is 0.3-0.8 bp a side, not half. And ranks 601-1200, "where the gain is", hold only 45-79 of the names.
- "Limit at the mid" cannot be tested: we have quotes for one session a month. The nearest thing, a limit at the last price, cut LL51 from 3.4 to 1.3 (M).
- *Repair:* make variant (c) the main rule: PF23's score beyond 2 deviations at 13:00, ranks 1-600, well-explained, marketable, no fund hedge, sold in the next opening auction (parent 6.8 at 4.5, t 12.1; beyond 2.5 deviations 7.8, M). Control: other names matched by *half-spread*. Kill: net not 1.5 bp better than the parent's.
- 7 gross (G) at 3.5, 1,800 a year.

**LD-09 · Closing auction priced by neighbours: REPAIR, 4**
- CF38's 13,981 fills lie on 30 days, five a year; about 310 a year are in well-explained names (K: 333 / 295 / 311). With MSCI days 450 at most, on nine dates, not 25 (the S&P review falls on the expiry day).
- Kill of 2 bp: unreadable on 30 dates.
- An own price of 15:15 carried by betas is staler than the 15:40 price it competes with. "Usual print gap" is not defined.
- NYSE's cut-off was 15:45 in these years.
- *Repair:* run it as a paired variant of CF38 over all its names, anchor = own price five minutes before the cut-off plus the neighbours' later move, only names with explained share over 0.4. Auction to auction, not what the owner asked for.
- 9 gross (G) at 3.5, 450 a year.

**LD-10 · Pair slopes at the first print: REPAIR, 5.5**
- The best net on the page and LD-03's control, but auction to auction and near LK41 and LK48.
- Hole: "less the peer's own pre-market move": only a quarter of LK20's peers had a pre-market price (3,000 of 12,361, M). The rule must say what a missing price means.
- *Repair:* no pre-market trade = own move zero, reported apart; history and t filter as LD-03; same events as LD-03, one run.
- 19 gross (G) at 4.5, 1,000 a year.

**LD-11 · Guidance in the middle of the day: DROP, 1**
- The evidence is movers lists (fault 1). With real guidance stories, 10:00-15:00: 72 sources in six years pass one daily deviation within five minutes; 160 flat peers in ranks 1-1200, **32 with a slope of 0.05 on six events** (K). And 450 a year was the count before that condition and in all 2,000 ranks.
- 5 a year. Real guidance belongs in LD-03's sources.

**LD-12 · Lone riser, sold: REPAIR, 4**
- Net of the parent is 6 (19.8 at 13.9, M). The lone risers without news in ranks 600-1500 are where shares are hardest to borrow, and we have no borrow data before 2018.
- *Repair:* no idea of its own: the mirror line in LD-05's run, ranks 1-1500, without names on the threshold list or above the highest modelled borrow rate.
- 17 gross (G) at 13, 200 a year.

**LD-13 · The leg that pays the correction: DROP, 3**
- Its own arithmetic gives 13 against the 13.4 of the plain loud leg.
- 120 sessions give a pair perhaps 15-25 gaps, 8-12 a quarter; the share has a sampling error of about 0.15, so a rank correlation of 0.3 between quarters is close to impossible even if the trait is real.
- Keep the table as a label inside LD-06, over 750 sessions of daily gaps.

## Order
LD-07 first (it also tests what LD-01, 02, 06 and 08 share), then the give-back table, LD-03 with LD-10 and LD-04 on one set of events, LD-01, LD-05 with LD-12, LD-02.
If LD-07 and the table fail, only LD-08 as repaired survives of that family.

*Not checked: the talk's explained-share table, LD-06's events by cell.*
