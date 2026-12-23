# Critique "micro": practice

*2026-12-22. Counts for 2012-2017, no return after an event, no look into the trade store. "My gross" is a guess from tested relatives. Errors: gross / t of the nearest tested row, scaled by the root of the count.
`critique_truth.md` not read.*

## Faults that touch several ideas

1. **The one-tick test misses half of the one-tick names.** Checked against the monthly quote sample (143,696 name-days, truth = quoted midday spread under 1.3 cents):

| Known before the open | says "one tick" and is right | finds of all true ones |
|---|---|---|
| model, midday row (the file's rule) | 91% | **54%** |
| model, closing row | 69% | 91% |
| **the name's own median, last three samples** | 87% | **83%** |
| price under $15 | 66% | 35% |

   The other half sits among the "wider" names. *Repair for MS-01, 02, 03, 05, 12:* own midday median of the last three samples (before the session, at most 100 days old) under 1.3 cents = one tick; over 3 cents = wide; between = reported apart; no sample (2-3%) = left out.
2. **MS-03's count used another spread than its rule.** 7,219 name-days seem to come from the *closing* row (7,828 before the filter on new triggers). By the midday row as written there are 4,402, by the names' own spread 3,877.
3. **Kill lines under the noise:** MS-01, 02, 03, 06, 08, 10.
4. **The lottery lies in small names.** Of the 407 treated names, 0 are in ranks 1-300, 3 in 301-600, 28 in 601-1000, 376 in 1001-2000.
5. **"Down 8% and never 10%" is look-ahead** if coded as written. TS60's placebo only asks that 10% isn't reached before the decision. Then 40% (no news) to 49% (news) of the placebos lock later the same day: the placebo is diluted by the event itself.
   Report it to 60 minutes, and with an exit when the lock comes.

## Verdicts

**MS-01 · the lock that bites: repair, 8.5.** Best idea here: a law, a dose, a cheap test, known in time. *Counted:* no news 986 one tick, 830 between, 1,423 wide; with news 1,166 / 1,065 / 2,023. So 165 a year without news, not 250: 59 in 2013, 392 in 2016, and all of them weigh like about 155 independent days.
*Objections:* to the close the errors are about 35 (one tick) and 29 (wide), 45 for the difference, more after the placebo's split: "25 above" is a coin toss. One-tick names cost $7, wide ones $26, so it is also a test of price. Size: a tenth of three minutes' volume cuts half of the orders, $17,000 on average.
*Repair:* own spread; verdict on the **60-minute** exit with news and no-news together (error of the difference about 14, after the placebo about 18); alive if one tick beats wide by 30 and the placebo's split is under half of that. The close stays the trade. Second cut: $5-15 only.
My 60 at 12.

**MS-02 · did the sellers vanish: drop as an idea, 4.** Under 0.4: 257 one-tick cases without news, 43 a year; error about 70 to the close. No threshold can be judged.
*Keep as a cut of MS-01:* volume of the five minutes after the trigger minute over the five up to it, halves at the median, news and no news together, 60 minutes.

**MS-03 · the gate, sold the evening before: repair, 6.5.** *Legal point, solved for NYSE:* its Rule 7.16(f)(8) (text as filed in 2019, [SEC exhibit](https://www.sec.gov/files/rules/sro/nyse/2019/34-85176-ex5.pdf)) reprices short orders in the closing auction to one cent above the last bid and never fills them at or below it.
But the usual supplier isn't shut out either, he sells one cent higher: the push is a tick at most, and the 25 must come from the free day. Nasdaq's text is still open.
*Objections:* 3,877 name-days x 45% fills = 290 a year, not 540. The error is about 15, so "dead under 15" is one error. Names of $9 that fell 10% two days ago: Alpaca lends only what is easy to borrow, and the test can't see that.
*Repair:* first cut M-01 itself by own spread (4,409 trades exist: free). Go on only if one tick beats wide there. Report night and day apart, and names off the threshold list with market value over $1bn as the borrowable half. The long use (holders of MS-01 sell here) needs no loan and is the part I'd trade first. My 18 at 6.

**MS-04 · the hiccup: repair, 6.5.** Clean inputs, a new state, 660 a year. *Objection:* the gross isn't honest. "A fifth to a quarter of the step" has no parent: LL83 gets 2.1 out of jumps of six and more units, TS44 1.0-1.4, both far below a tenth. Cost: three quarters of the events are in ranks 201-500, where
half a spread is 1.9-2.0; with auction and hedge 3.8, when the target is met inside 4.8, not 3.3 mixed. The kill line of 2 is about one error.
*Repair:* main exit = closing auction, target as variant. Enter only if at least 15 bp of the step are left (about 60% of cases, by the file's quarter points). Judge the state on ranks 1-700 (1,228 a year), trade 1-500. Say that volume is summed over the 24 buckets. My 2.5-3 at 3.8.

**MS-05 · the far cent: repair, 4.5.** *Counted:* 47 names a day in ranks 1-1500, falling from 66-68 (2012-13) to 27-33 (2016-17); so 3,200 fills is right for the average and 2,000 for today. *Objection:* the cap looks at the wrong auction. We leave at the next **open**, and that is small:

| ranks | closing auction | opening auction | 5% of the smaller, at most $20,000 |
|---|---|---|---|
| 1-500 | $3.1m | $0.72m | $19,400 |
| 501-1000 | $0.97m | $0.21m | $11,600 |
| 1001-1500 | $0.37m | $0.08m | **$4,800** |

   It pays in the last row and lost in ranks 501-1000 at $10-20. One bp net on $10,000 is one dollar. "A few late orders decide the cent" also means that ours does.
*Repair:* size by the smaller of the two normal auctions; own spread; ranks 1-500 / 501-1000 / 1001-1500 shown apart; dead if 1-1000 don't pay. Cut CF38's control first. My 4.5 at 3.7.

**MS-06 · dear names belong to the auctions: repair, 5.5.** A free sort. *Objection:* the error of top minus bottom third is about 5 in LK48, 4 in NE37, 9 in EV111, 8 in PF24; only TS88 and CF38 come near 2. "3 bp in four of six parents" is decided by luck.
Dear names also have the small auctions, so the gain is on less money. *Repair:* one number: top minus bottom third, averaged over the parents with weights of one over squared error (error about 1.3); alive over 3. Show it per dollar filled at 5% of the smaller auction. Not a session trade. My guess for LK48's top third: 26 at 4.9.

**MS-07 · one list for every fade: repair, 6.5.** The rescue the owner asks for. *Objections:* (a) names are chosen by a measured spread and then charged the *same* measurement: with a persistence of 0.55-0.69 that books luck as saving. (b) By the file's own correction the list hardly sorts; the value is in volatile names with a decent spread and in names the model
misjudges. (c) The exit is the weaker one: PF23 beyond 2.5 deviations earned 5.6 at 6.3 to the close, **7.8 at 4.5 to the next open without a hedge**. *Repair:* choose by the last three samples, charge the **next** sample; the two controls as written; two exits fixed now, closing auction and next open, hedge netted over the list in
both. My 6 at 4 (close), 7 at 3.7 (next open).

**MS-08 · the lottery: repair, 5.** *Objection:* it can't judge its best hopes. PF23's and PF6's list (ranks 1-600) holds **three** treated names, LL57's (1-1000) 31. For MS-01, 484 treated events of which half can feel the law give an error over 50 against an expected rise of 25-30.
*Repair:* don't borrow parents. One plain fade of its own, only for the lab: ranks 1001-2000, price over $15, no news, the 60-minute move less beta x sector beyond one unit at 11:00, 13:00 and 14:30, against the move, VWAP to closing auction and VWAP to VWAP after 60 minutes; treated (376) against the rest, after minus before. Then read MS-05, 06 and 07 by it. No trade.

**MS-09 · the burst that stays awake: drop, 2.** 1 at 4.2 by its own estimate, and joining lost in every row of TS67. Keep it as MS-04's mirror.

**MS-10 · down again under yesterday's lock: drop, 3.** 15 at 20 loses on purpose. As a control: 657 cases, error about 20 at 60 minutes against a line of 25. Keep the row in MS-01's table, but don't let it decide.

**MS-11 · jumps that leave home: drop, 3.** 3.5 at 4.2 is a loss before the test; with a midday spread of 3-4 and the hedge it is nearer 4.8. LL83's pool is 2.1, and this area counted three times that debts to the sector aren't paid. Error of the difference about 2.3 against a line of 3. If LL83 reaches the store, one cut answers it.

**MS-12 · hit when value is already there: repair, 6.** Costs nothing, helps live. *Objections:* the VWAP of five minutes inside one cent is mostly the share of buyers, not value; that may help, but it isn't the story told. PF23 doesn't trade under $20 (its list starts there), so the example saves nothing there. New quotes aren't needed: **the data are here.** `quote_spreads_u2000` has the midpoint at every bucket's end and the spread: 1.23 million five-minute buckets (10:30-15:30) of one-tick names at $5-20, 421 names a session, 72 sessions; effective round trip 7.6 bp.
*Repair:* step one is a table: place of the bucket's VWAP (plus beta x sector) inside the quoted cent, in thirds, against the midpoint's change over the next five and ten minutes. Alive if the outer thirds differ by 2 bp. My saving 1.5 on whatever trades there.

## Order I would test

1. Cut M-01 and TS60 by the names' own spread (MS-01, MS-03; MS-02 and MS-10 as rows). One module, the whole law.
2. MS-07 with the next sample as cost. 3. MS-04 with MS-09 as mirror. 4. MS-12's table and MS-06's single number, both nearly free. 5. MS-08's own fade. 6. MS-05 last.

MS-01, FH-04, PX-06 and the flow area's copy are one event: one test.
