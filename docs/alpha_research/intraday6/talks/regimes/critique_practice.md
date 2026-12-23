# Regimes: critique, lens PRACTICE

*2026-12-22. 2012-2017 only, no returns computed. Counts are mine, from `bars5`, the norms and the trade store without its result columns; "table" is `results_2012_2017.tsv`. "My" numbers are sober guesses, gross at cost.*

## What is wrong across the file

1. **Resting orders need buying power; fills don't.** RG-01's list fills 127 orders a night (507 still nights, 64,165 fills), about 5% of what must rest: some 1,150 names x 2 sides x $25,000 = **about $57 million of open orders**.
   RG-05 has some 380 orders resting at any moment, $9.5 million. Brokers normally reserve buying power for open orders. From memory, to be checked: Alpaca does, and also refuses a short sale while a buy order in the same name is open.
2. **LL57's 16,372 "events" are legs, not pairs.** `diverge` writes two rows a pair and nets them per name. So about 1,370 pairs a year, 5-6 a session, not 11. Counts of RG-04 and RG-06 halve.
3. **LL57 has no exit "back within half a deviation".** The module's docstring says it was left out, because a name sits in several pairs at once. 13.7 is to the *closing auction*. The theses change the exit and keep the number.
   Selling at 15:50-15:55 costs half a spread (1.4-2.0 beyond rank 200) against 1.2 in the auction.
4. **States confirmed.** 13:00 state: 191 sessions, 143 with a quiet tape (thesis 190 and 138), 20-29 a year. Still / middle / away at 15:40: 531 / 640 / 204 sessions of 1,375 with norms.
5. **Look-ahead:** clean everywhere. All inputs are bucket ends, volume norms or earlier sessions. Retail to 15:30 for a 15:40 order is fine.

## Verdicts

**RG-01 · rest only when the index stands still: repair, 5.5.** Counts right, 3.62 of cost right. *Objection:* buying power (point 1). With $2 million of orders the whole list earns about $1,000 a year at +1.4 net; the full list would need $57 million.
Second: fills are lopsided, 77 net of 127 on an average still night, so the SPY/IWM hedge is large, and it can only be sent after the auction result, in extended hours. 53% of the fills lie beyond rank 1000; in 1501-2000 only 55% of the ticket fits.
*Repair:* keep the three-band test and its CF34 control as a **measurement**, unchanged (one tag on stored trades). As a trade: ranks 1-1000, one order a name, on the side of PF36's score at 15:40, the strongest scores first until open orders reach twice the equity; |M| <= 0.3.
Report gain per dollar *resting*. My 4.5 at 3.6; about 10,700 fills a year on paper, some 350 with $2 million.

**RG-02 · moved, not jumping: keep, 8.** Best of the file. 143 sessions x 38 names = 900 trades a year confirmed. Cost 4.4 is what the engine charged this very book (PF6, no hedge, next open).
*Objection:* 24 days a year, and the main number was seen. The jump control has 48 sessions; two errors at best. *For the coder:* recompute the 5% tails as in `chosen`; drop short sales that are `locked`; weight by day beside weight by trade; show SPY up and down apart, because a book of 19 buys and 19 sells still
carries beta overnight when the tails are high against low beta. My 8.5 at 4.4.

**RG-03 · the door at one o'clock: keep, 7.5.** The marginal cost is 1.3, not 5; everything is known at 13:00. *Objection:* the names that leave PF36's tails by 15:40 (at least 13%) pay half a spread *plus* an auction and get no night: about 2.9 for 2.5-3 of gain. They must be inside the
difference, not a footnote. PF23's own tails make 3.9 to the close; score beyond 1.5 is a wider cut, so 2.5 rather than 3.
*For the coder, two gaps:* "1.5 units" = 1.5 cross-sectional deviations of `S.score` (as in `book(z=...)`), not `D.vol`; retail = (buys - sells) / volume since the open, ranked over names with `retail_ok`. Short side: not `locked`. My +2.5 at +1.4, 2,000 a year.

**RG-04 · couples nobody writes about: repair, 7.** *Counts:* a quarter of 1,370 pairs = **about 340 pairs (680 legs) a year**, so "700" is right only for legs. *Objection:* 16 is hope. The mixture is 13.7 and contains 69-80% named couples; for unnamed to make 16, named must make about 13: that is no visibility effect, and the kill line "above named" would pass on luck
(error of the difference 5). *Repair:* LL57's code untouched (times, netting, **closing auction**), both cells priced, tag from `edges_news_bz` with `known` before the session. Matching on the smaller leg's rank and on depth in bp stands. Kill: unnamed under 10, or less than 5 above named on 2012-2021. My 14 at 5.8.

**RG-05 · bands while the index is still: repair, 7.** *Counts* (LL77's rule rebuilt for 2013 and 2015, ranks 1-200, no news filter): 5,050 and 5,600 fills in the still state, 26-27% of all; per order still fills nearly as often (0.30-0.34% against 0.37-0.44% when away). So **about 4,500 a year, not 3,000**.
*Objections:* (1) $9.5 million resting. (2) The second step is dead on arrival: SPY is within half a 5-minute unit of its fill price in 47% of cases after 5 minutes, 28% after 15, 21% after 30, while a further whole unit of the stock has to happen in that time. (3) The exit at the market adds half a spread to all trades that don't reach fair value.
*Repair:* drop the second step; exit limit at fair value, else closing auction, as LL77; at each 5-minute decision only the 160 orders nearest to their last price in units ($4 million at $25,000); report gain per order as well. My 8 at 2.3.

**RG-06 · twins in a moved market: repair (as a tag), 4.** *Counts* (proxy pairs: same SIC2, correlated over 0.6, LL57's two thresholds; 2013, 2015, 2017): first gaps between 11:30 and 14:30 with the state on are 3.5-4.5% of a year's events: **about 55 pairs a year, not 200**. If the scan *starts* at 11:30, as "first signal between" may also be read, about 115, but then 43-48% are old gaps
already standing at 11:30: another trade. With 330-700 pairs in six years the error is 8-11 bp, and the kill line "4 above calm" is a coin toss. *Repair:* no module of its own. Tag every LL57 trade with |SPY from 10:00 to t| over `D.vol(30, t)`, at all hours from 10:30, and read the *slope* over four bins; closing auction. My 15 at 5.8.

**RG-07 · the permit list: repair, 5.5.** *Wrong number:* LK65 "three of four" is 4.6 at 6.6; 5.0 at 6.8 is "all four agree". PF33's entry comes after 13:00, at its own clock, so it can't be in one 13:00 netting; it is a separate order. *Objection:* the thesis takes the poor version of its books. To the **next open without hedge** the same books already clear: LK65 all four 7.6 at 5.7, PF23 beyond 2.5 7.8 at 4.5.
*Repair:* two books, LK65 (all four agree) and PF23 in ranks 601-1000, netted by name with RG-02 taken out, moved and quiet tape, no hedge, main exit next open, second the close. Kill: under 1.4 times ordinary. Only after RG-02 holds. My 9 at 6.3, 900 a year on 24 days.

**RG-08 · three questions at 15:40: repair, 6.** Free decision, inputs in time. *Objection:* the money cell can't be read. 530 second units a year, one night each: error near 2.3 against a line of 4 and a base of 2.9. And the condition that starves the cell, "healed", carries weight 0 in its own rule.
*Repair:* drop "healed". Two votes, retail and habit, both by sign. Both against: closing auction. Both for: second unit market-on-close (about a quarter of the names, 9 a day, 2,300 a year; error about 1.1).  Kill: second unit under 3.5 or not 2 above names with split votes. Don't count again a unit that PF36 buys the same evening. My 4.3 at 2.6.

**RG-09 · left on the beach: drop, 3.5.** *Objection:* its own arithmetic gives 4-6 to the close at a cost of 5; the rest "must come later", held one-sided through a night, in ten names that all fell (129 of 185 days), hedged with SPY. LL79's 31.8 has t 1.7; its close is 2.0; TS59, the mirror case on 141,424 trades, is -0.1. The error is as large as the effect.
"Largest distance over 1.5 units" isn't codable (unit up to which minute?). Cheaper: tag PF23's own 13:00 trades with "SPY went and came back". My 4.5 at 5.

**RG-10 · the peer trade that has arrived: drop, 3.** 250-300 positions a year x +2 net x $25,000 = about $1,400 a year. The error of a three-hour difference on 1,600 positions is near 2.3, the kill line 1.5. NE65's better exit is the *next* close (31.5 against 23.1): its winners go on, which argues against selling them at 13:00.
My +1.5 at +1.0.

**RG-11 · basket day with a still index: repair (as RG-02's control), 5.** *Objection:* as a trade it is PF23 on 17 days a year at 7.5 against 6.8 on any day: no gain, an error of 2.6, and a kill line ("no higher than ordinary days") that passes half the time if nothing is there.
*Repair:* no trade. In RG-02's run a 2 x 2 table, S13 over 1.5 or under 1, fund share over or under 1.25, day-weighted, all four cells to the next open; the answer is the *difference of the two margins*. My 7 at 4.5.

**RG-12 · our own ruler is too long: drop, 2.** It refutes itself: 13-15% too long, healing equal before and after, "ordinary pay on more fills". 2,000 fills x 1.3 net = $6,500 a year before the buying power of point 1, for a rebuild of all norms. If wanted: k = 2.2 instead of 2.5 in names 6-20 sessions after a jump says the same without new norms. My 3 at 2.3.

## Order I would test

RG-02 (with RG-11's table inside), RG-03, RG-05, RG-04 (with RG-06's tag inside), RG-08, RG-01 as a measurement, RG-07 only if RG-02 holds.

## The law, seen from the desk

The two halves aren't equal in dollars. Choosing at 13:00 on 24 days uses under $1 million a day and earns about $9,000 a year at my numbers. Waiting needs tens of millions of open orders to earn its few points on every fill. The first half is a trade; the second a filter for orders we rest anyway.
