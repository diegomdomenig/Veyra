# Orders that waited for the bell (w3_bell): ten ideas

*2026-12-23. A wrote, B checked and corrected (event counts are now B's, after all filters: `q27.py` to `q30.py`). 2012-2017 only; every number of ours is a **count or a flow**, no return was looked at. Returns quoted come from the result tables and docstrings.
Conversation: `conversation.md`; scripts: `data/research/intraday/r6/pairs/w3_bell/`.*

## What we know now about the columns

1. `op_*` is what the wholesaler matched and kept: 3-4% of the opening auction. It stands *in* the print, it does not push it. The print's side can't be read from it.
2. The queue is a trait of the name (0.85 over 60 days), unrelated to the retail share once divided by retail prints. Only today's queue over the name's own habit is news.
3. **A queue without a reason recruits, a queue with a reason is spent.** Silent gaps up, public buys less sells by count at midday: +0.02 with a short queue, +0.13 over 4x (still +0.13 without the robot).
   Large gaps up with an item: +0.02 to +0.04 whatever the queue. After gaps down a queue over 4x means that the usual dip buyers don't come (midday 0.00 against +0.03; with an item -0.01 against +0.02).
4. `cl_big_vol` has **no use alone**. The side of lonely closing blocks can't be read from the flow (53.5% agreement with the name's other block days, 54.4% in names without blocks), nor does an event that gives the side
   help (next day's flow with the move 0.63 against 0.61% of volume). `cl_n` is desks, not the public ($15,000-44,000 a ticket). A guaranteed close is a finished trade.
5. **These columns do not explain the deep gaps.** Three stories fell on flows or gap sizes: waiting dip buyers, holders who sell once they have heard, a print too shallow for the news.

## Words and rules for all ideas

- **w** = `op_n` - `op1_n`/2 (the control counts two cents). **Habit** = mean of w over the 20 sessions before (at least 10 of them). **Queue** q = w / max(habit, 1). *Long*: q 2.5 or more and w at least 5; *short*: q under 1 **and habit at least 1**.
  43% of name-days have a habit under 1, mostly beyond rank 700: there an empty line says nothing, so such names can be long but never short, and stay out of controls and slopes. The slope is taken on log(1 + q), q cut at 8.
- **Years: 2014-2017** (odd lots reach the tape in December 2013; the habit needs 20 sessions of the new regime). Four years only, errors of 8 to 15 bp in cells: **judge slopes, not cells.** 2012-13 may be shown apart, never pooled.
- **Cleaning (RB-10):** w = 0 where `op_vol / op_n` is under 20 shares; mornings with more than 60 silent surges (w 10 or more and 4x habit) left out; openings at .00 and .50 left out; `retail_ok` names only (in the tick pilot a cent beside the print doesn't exist, so the control fails too).
- **Clock:** the row lies on the bucket of the stock's *own* auction and closes five minutes after it. It is known at `open_t` + 5; earliest entry `open_t` + 6. 22% of openings with a gap over 2 sigma print after 09:32, 6% after 09:35.
  The bucket looks finished to `check_lookahead`, so the module must build this delay itself and say so.
- **Silent:** no story, 8-K, rating or insider form since the last close, known by 09:25. **Item:** at least one of its own.
- Ranks 1-1500, over $5, no early close, $25,000, own industry fund as hedge at its beta (overnight beta for nights). The queue is on the tape after the opening auction: **no idea can use this morning's queue for an order in this morning's auction.**

| Id | Idea | Enters / leaves | Gross / cost | A year |
|---|---|---|---|---|
| RB-01 | The gate: queue times silence, one test for all | `open_t`+6 / next open | 8 / 9 | 1,180 (test) |
| RB-02 | Tonight's buyers were in line this morning | closing auction / next open | 14 / 5.4 | 365 |
| RB-03 | Don't sell what was already queued for yesterday | open / close | 26 / 5.2 | 920 |
| RB-04 | Loud mornings, ranked by who had waited | 10:00 / next open | 11 / 6.5 | 510 |
| RB-05 | The crowd's dip | 13:00 / next open | 11 / 5.5 | 220 |
| RB-06 | A second unit where the public bids and nobody had waited | 10:00 / close | 20 / 10 | 150 |
| RB-07 | The queue with a reason is spent | 09:41 / close | 9 / 8 | 260 |
| RB-08 | The empty bus | 10:00 / close | 10 / 7 | 140 |
| RB-09 | The name's own reinvestment | closing auction / pay-day open | 8 / 4.7 | 440 |
| RB-10 | The robot, the wall and the clock (rules) | - | 0 / 0 | - |

---

### RB-01 The gate: queue times silence
- **Story:** the evening customer decides after dinner. If the news gave him the reason, he and all like him are filled at 09:30 and gone. If nothing we know gave it, somebody is telling the public about the stock, and people go on hearing it: today, tonight, tomorrow. On the other side
  are owners who sell into a small rise and dealers who are short to the crowd. It lasts because the count is on nobody's screen, and the trade is too small for a fund.
- **Rule (test):** all names with a gap over 1 sigma and 1.5%, up or down, ranks 1-1500. Return from `open_t`+6 (at the market) to the next opening auction, times the sign of the gap. Regress nothing: thirds of queue, *long less short*, inside equal gap size (three groups) and equal return of the first five minutes (three groups),
  once in silent mornings, once in item mornings. Two numbers and their difference.
- **Forecast:** silent +8, item -2, difference 10. Error about 5 (a year after cleaning: silent 1,180 long, 4,750 short; with an item 1,080 and 1,850).
- **Dead**, and RB-02 to RB-05, RB-07 and RB-08 lose their common story with it, if the difference is under 5 or the silent number under 4. Then nobody rescues them one at a time.
- **Variants:** out in the closing auction; gaps up alone.
- **Arithmetic:** as a trade 8 at 9: no trade. **Column:** `op_n`, `op1_n`, `op_vol`. *Why shares bought and sold wouldn't do:* among names bought equally hard in the first ten minutes, midday flow is +0.04 with a short queue and +0.24 with a long one.
- **Data:** have. **Nearest:** TS38, PF8 (retail before the bell, by volume). New: who had decided before anything was to be seen.

### RB-02 Tonight's buyers were in line this morning
- **Follows from** PF39 (frenzy bought in the closing auction, sold in the opening one: 10.6 / 3.7 / 5.4; without news 21.1). Contradicted if it fails: that this night is paid by new evening orders.
- **Story:** the night pays because a new line forms before the next bell. A crowd that was in line *this* morning recruits by night: tomorrow's queue is long again in 43% of silent frenzies if today's was, in 21% if not. A frenzy born on the screen at eleven has no evening. The payer is tomorrow's market order.
- **Rule:** PF39's trades exactly, in the 3x form (10.4 / 4.9, 2,300 a year before our filters). At 15:40 this morning's queue has long been known. Buy in the closing auction where it is long, out in the opening auction. Ranks 1-2000 as PF39.
- **Control:** the same frenzies with a short queue; the slope inside thirds of the *gap share* of the day's rise, because long-queue frenzies mostly rose in the gap (2.1 against 0.5 sigma) and that split needs no queue.
- **Weak spot (B):** 78% of the long-queue frenzies have an item of their own, and by point 3 a queue with a reason is *spent*. So the slope must live in the silent ones (81 long, 196 short a year); forecast there 26 against 14, with an item 10 against 8. If it lives in the item half instead, the night may pay, but not for our reason.
- **Dead** if long less short is under 8, or if the slope vanishes inside equal gap share.
- **Variants:** silent only; weight by log(1 + q) instead of a cut.
- **Arithmetic:** after cleaning 2,050 frenzies a year, 365 with a long queue, 413 with a short one: **14 at 5.4, 365 a year**. Error of the difference 8-9. **Column:** `op_n`. The frenzy itself is the bought-and-sold part; it can't tell a flutter from an audience.
- **Data:** have. **Nearest:** PF39, P5-07. New: the reason to expect a line at our exit.

### RB-03 Don't sell what was already queued for yesterday
- **Follows from** S-01 (noticed yesterday, up, net bought, sold open to close: 23.9 / 6.1 / 5.2, 6,920 trades). The idea with the most trades behind it.
- **Story:** a noticed stock sags when successors fail to come. Where a line stood *yesterday* morning, one stands today about twice as often (31% against 16% after cleaning and with the floor on the habit; 48% against 25% before), and the public goes on buying. That is the half not to be short.
- **Rule:** S-01's list at 09:25, less names whose queue **yesterday** was over 2.5. Opening to closing auction. No extra cost.
- **Control:** the names left out, sold the same way; the same number left out at random and by yesterday's retail volume (which any quant would use).
- **Dead** if the names left out make over 15, or retail volume sorts as well.
- **Reported beside it:** the same trades by *this* morning's queue (forecast 30 short, 8 long). It explains, it can't be traded, unless long-queue names lose over 7 from 09:36: only then would covering pay for its half spread.
- **Arithmetic:** S-01 has 1,150 a year; a fifth was queued yesterday: **26 at 5.2, 920 a year**, an improvement of 2-3. Small, but free, and the names left out are 230 a year: their own mean has an error near 10. **Column:** `op_n` of the day before. **Data:** have. **Nearest:** S-01, S-05.

### RB-04 Loud mornings, ranked by who had waited
- **Story:** the public buys the first ten minutes on twice its usual trades, without news. Mostly a flutter: midday flow +0.06 and nothing tomorrow. Where a line had stood it is +0.14 to +0.16 at midday, +0.09 to +0.13 after, +0.08 to +0.09 tomorrow, and the evening brings twice the trades in 24% against 10%.
- **Rule:** silent; public prints of the first ten minutes at least 10 and 2x normal, imbalance over +0.2; ranks 1-1000. **At 10:00** buy the long-queue names, at the market, out in the *next* opening auction: the day and PF39's night on one half spread.
- **Control:** short-queue names with the same return from the open to 10:00 (thirds); the same trade at 09:41. **If only 09:41 pays, it is the echo of the opening, not a crowd.**
- **Dead** if long less short is under 8 from 10:00, or the long names are under their cost.
- **Variants:** out in the same closing auction; mirror (public *sells* loudly, long queue, sold).
- **Arithmetic:** 510 long a year in ranks 1-1000 (1,310 short as control). Half a spread at 10:00 2.5-3.7, auction 1.2, hedge 1.5-2: **11 at 6.5**. Net retail buying is about 1% of the day's volume, a push of 10-20 bp, part of it gone by ten. Error 9.
- **Column:** `op_n`, with the sides from the first two buckets. **Nearest:** TS38, PF14, F-05. New: the first ten minutes *and* the evening before them.

### RB-05 The crowd's dip
- **Story:** the public has bought all morning and the price is lower. Somebody large sells into it. He finishes; the crowd is still there this afternoon (+0.17 after a long queue, +0.11 after a short one) and tomorrow (+0.10 / +0.04).
- **Rule:** 13:00, silent, ranks 1-1500: price at least one sigma under its open against the industry fund, public prints over 1.5x and net buying over +0.1. Rank by queue; buy the upper quarter at the market, out in the next opening auction.
- **Control:** the lower half by queue, equal stretch. And the same pattern **with an item**, where NI-01 says a fall into public buying goes on: the sign must turn. If silent and item have the same sign, the queue is a reversal score with a new name.
- **Dead** if the slope over the 890 a year with a habit of 1 or more (upper quarter less lower half) is under 6 beyond PF23's own score.
- **Variants:** out in the same closing auction; entry by limit half a unit lower.
- **Arithmetic:** PF23 gives silent stretches 6.4 to the next open; **11 at 5.5** (half a midday spread 2-5, auction 1.2, hedge 1), 220 a year; the upper quarter begins at q 1.65. Truly long queues are 130 a year (107 with a habit of 1 or more): a column. Error 11.
- **Column:** `op_n`. **Nearest:** PF23, FL74, TS75. New: which dip buyers have friends.

### RB-06 A second unit where the public bids and nobody had waited
- **Follows from** ST-02 (twenty deepest gaps, public's names, sold open to close: 49.9 / 6.8 / 5.4), F453's clock (19 of 36 done at 10:00) and NI-01 (public bought the first ten minutes: 22.3 still to come; sold: 7.8).
- **Story:** we don't know why these falls last, only that they last where the public bids. After a long queue that bid is missing (midday flow 0.00 and -0.01 over 4x, else +0.03): the fall has nobody to feed on and is over sooner. So more where the bid is, no more where it isn't.
- **Rule:** ST-02's names (top 15% by retail share in their size group), not locked under Rule 201. At 10:00: queue under 2.5 *and* public net buying since the open: sell a **second** unit at the market, out in the closing auction. (A wrote queue under 1: that leaves 84 a year.) The first unit from the auction isn't touched.
- **Control:** the same second unit in long-queue names, and where the public was selling. **Reported, not traded:** the first unit's return after 10:00 where the queue is over 4x (leaving costs half of a 17-23 spread, so it pays only if they *lose*).
- **Dead** if under 20, or under 12 more than the names where the public was selling. If long queues fall *further*, the story is wrong and the sort may not be turned round on these years.
- **Variants:** all twenty gaps, without the retail cut; entry 09:41 instead.
- **Counted by B:** 725 deep gaps a year in the public's names, 531 not locked by 10:00, 346 after the cleaning; with a bid 84 (queue under 1), 65 (1 to 2.5), 37 (long). So **four years can't decide the queue's part**: error of the main 18, of the difference to 37 a year over 35.
  Judge the bid alone first (NI-01 at ten o'clock, 185 against 161 a year), then one slope on the queue over all 346.
- **Arithmetic:** 150 a year. Half a spread 4-7 in ranks 1-1000, up to 11 beyond, auction 1.2, hedge 1.5: **20 at 10**.
- **Column:** `op_n`; the bid itself is only shares bought and sold. **Data:** have. **Nearest:** ST-02, NI-01. New: the clock, that it is an addition, and the queue as a slope.

### RB-07 The queue with a reason is spent
- **Story:** an own item before the bell, a gap up, a long line. Everybody who wanted it because of the news has it at 09:30. Midday flow is no higher than after a short line (+0.03 against +0.02), though the item was louder. The price paid for a demand that has ended.
- **Rule:** own item, no results due, gap up over 1.5 sigma and 1.5%, queue long, ranks 1-1000. Sold at 09:41 (never before `open_t`+6), out in the closing auction.
- **Control:** the same with a short queue, at equal gap and equal volume before the bell; results apart from other items.
- **Dead** if long less short isn't at least 10 (sold), or under its cost. Prior against it: gaps up, bought, make -2, so there is little to begin with.
- **Variants:** at 10:00; ratings alone (EV122's upgrades).
- **Arithmetic:** 260 a year without results (416 short as control), 170 more with results due (a column); half a spread 4.5-6.5, auction 1.2, hedge 1.5: **9 at 8**. Error 10-12. At one point over its cost it is a test of the story's second half, not a trade. **Column:** `op_n`. **Nearest:** EV72 (5.7 / 1.6), M-04. EV72 took the loud first half hour with and without a line for the same thing.

### RB-08 The empty bus
- **Story:** the day after a frenzy (public prints 3x, up 1.5 sigma), no item since. In 40% of cases nobody came: queue under habit, public flow 0.00 / +0.01 / +0.02 / 0.00 through the day against +0.04 / +0.06 / +0.04 / +0.03. Yesterday's buyers don't sell, they miss their successors. The payer is whoever still quotes yesterday's price.
- **Rule:** queue against the habit from *before* the frenzy, under 1. Ranks 1-1000. Sold at 10:00, out in the closing auction.
- **Control:** the same mornings with a long queue (must not be sold); equal rises without a frenzy. **Dead** if under 10, or long and short queue are within 8.
- **Variants:** 09:41; silent frenzies apart (91 a year); only names that opened above yesterday's close.
- **Arithmetic:** after cleaning 190 a year, 140 in ranks 1-1000; half a spread 3-4, auction 1.2, hedge 1.5-2, borrow not counted: **10 at 7**, error 14. It is RB-03's short side seen in the morning: **count both as one discovery**, and run it only if RB-03's table by this morning's queue has the forecast sign.
- **Column:** `op_n`: that orders are *missing* stands nowhere else. **Nearest:** PF14, S-01, S-05.

### RB-09 The name's own reinvestment
- **Follows from** PF41: the night before the pay date 14.5 / 10.7 / 4.7 at yields over 1%, only 4.0 / 5.1 at 0.5-1% (7,494 nights).
- **Story:** brokers reinvest dividends by orders that wait for the pay-day opening. The side is known, a rarity in these columns. How much is reinvested is a habit of the name's owners. The payer reinvests automatically and never sees the price.
- **Rule:** regular dividends of 0.5-1%, announced before the ex-date. Mean log queue on the name's last four pay dates (at least three); upper third. Bought in the closing auction before the pay date, sold in its opening auction.
- **Control:** lower two thirds; the same cut by yield x retail share, and by the *auction's* own past surge on pay dates (it rises from 0.67 to 1.04 of its mean). **Dead** if the upper third isn't 5 above the others or either of those sorts as well. Then it is a weight nobody needs.
- **Variant:** the short after it, open to 10:00 (PF41: 12.9 at 10.6 for yields over 1%).
- **Arithmetic:** 440 a year in 2015-17; long queue on the next pay date in 24% of the upper third against 15%: a weak trait. **8 at 4.7**. Error 5.
- **Column:** `op_n`, `op_vol`. **Nearest:** PF41, FL59, E-01. New: the dose, measured in the name.

### RB-10 The robot, the wall and the clock (rules, no trade)
- **The robot:** an automatic adviser rebalances thousands of small accounts at the open. On its mornings 150-210 names have a silent surge at a median of 5-10 shares a ticket, and the same names come back (overlap 13-32%, chance 3%). It has no opinion. Counted: of 5,000 silent surges a year 20% stand on the 43 mornings with more than 60, 18% have a mean ticket under 20 shares, together 30%.
- **The wall:** openings stand at whole dollars in 11% of large gaps on news (3% of all openings), equally in names with low and high waiting habit. A queue there is resting limits of all owners. Following at the wall was buried in the first-hour talk (FH-13 survived).
- **The clock:** see above; also for F453, F458 and every rule that will read `op_*`.
- **Use on the household share (counted by B):** the table holds tickets under 100 shares, not under 20. Odd lots are 25% of retail prints in 2014 and 43% in 2017, so the share by *prints* drifts towards small accounts. Measured in round lots only (above and below the line), 26% of name-days change their third.
  But of ST-02's names (top 15%, twenty deepest) 90% stay in the top 15%: **ST-02 needn't be re-read.** Rules that use thirds of the household share over several years should show the round-lot version beside it.

---

## Rejected
- *Two publics explain the deep gaps*, *the bids are used up*, *who has sold can't sell again*, *the print too shallow for the news*: refuted on flows and gap sizes (points 3 and 5).
- *Guaranteed close, faded*: PF3 (1.1). *The client comes back tomorrow*, *the client is done*: the side can't be read. *Closing block as witness beside news*: flows equal. *Heavy auction by block share*: any quant's cut of FH-06.
- *Guaranteed open*: openings with blocks stand no further from the last trade (0.36 against 0.34 sigma).
- *Adding to EV21's short on a long queue*: sells before the buyers have finished. *Covering S-01 at 09:36*: pays half a spread for a gain that isn't shown.
- *The wholesaler refused the queue* (missing line = one-sided customers): squared imbalance 0.135 against 0.118, nothing in large gaps.
- *The neighbour's queue*: no contagion (7.2% against 6.4%). *The market's queue as fear*: follows yesterday's gain and long weekends. *Weekend dose*: +25%, a column.
- *PF45 by queue*: some 70 fallers a year with a long queue, error about 40 bp: a column. *LD-12 by queue*: the public isn't in risers that start in the session. *Newly adopted names*: two thirds of the jump in the habit is gone a month later. *Evening news against morning news*: lost its reason, any quant has it.

## Order of testing
RB-10's cleaning first, then RB-01. If it passes: RB-02 and RB-03 (no new cost), RB-04 and RB-08 in one pass, RB-05, RB-07. RB-06 and RB-09 stand on their own and may run whatever RB-01 says; RB-06 last, it is the thinnest.
RB-01 to RB-05, RB-07 and RB-08 are **one** discovery.

## Checked by B
- **Recounted** with every filter at once: RB-01 to RB-08 and the clusters. RB-06 fell from 400 to 150 a year, RB-07 from 460 to 260, RB-08 from 290 to 140, RB-02 from 450 to 365. RB-01, RB-04 and RB-05 held. RB-03's and RB-05's counts use my stand-ins for S-01's list and for the stretch (raw move since the open, no fund taken off); RB-09's counts are A's and unchecked.
- **Changed:** the floor on the habit; RB-06's rule and what may kill it; RB-10's test, now answered by a count.
- **Costs** agree with the table of `brief.md` (half a spread at the hour of entry, 1.2 in the auction, hedge 1-2). Borrow isn't in any short here (RB-03, RB-06 to RB-08).
- **What could fool the tester:** (1) reading `op_*` before `open_t` + 5; (2) a long queue mostly means a rise in the gap (median 4.9 sigma against 1.1 in RB-02), so nothing counts that isn't shown inside equal gap; (3) the queue fell from 2015 to 2017 (5.1 to 2.9 a day) while closing prints rose: show the slope by year.
- **All forecasts are guesses of ours, and so are the errors** (they assume a residual move of 3-4% a trade and independent trades; crowded days make them larger). The only facts are flows, and the public's flow has so far moved prices little.
