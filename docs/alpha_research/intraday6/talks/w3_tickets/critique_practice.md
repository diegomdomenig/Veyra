# Critique, practice: w3_tickets

*2026-12-23. I counted flows and events for 2014-2017 (pay dates 2012-2017) from the parquet files, ranks 1-1500, over $5. No return was looked at.*

## The whole file

**1. The cushion is too thin to be a cushion.** On results-day movers called "leaned" or "along", the small net less habit is a median **3.2 bp of the volume to 15:40**, about $43,000 against $153m traded (90th percentile 10.6 bp). All retail net is 54 bp, 17 times as much.
The authors dropped programme days for being 0.2% of a day's volume; this is 0.03%. Small tickets can't "absorb part of the news"; at best they **mark** something (attention, holders at a loss).
So every lean idea needs a second row, sorted by net retail *shares*. If tickets sort and shares don't, the payer's story must be rewritten.

**2. The lean is not dice.** With 130 to 180 tickets chance alone gives 0.06, the very cut used. But the lean from even and from odd 5-minute buckets correlates at 0.57 (results days) and 0.53 (13:00), so the full measure has a reliability of about 0.7. The sort is real.

**3. Gaps in the definitions** a coder would have to ask about:
- *Habit* must cover the **same hours** as the lean (to 10:30, 13:00, 15:40): the small ones sell at the bell and buy later. Sum buys and sells over 60 sessions, at least 20; first usable day January 2014.
- *Programme day* needs volume and tickets **up to the decision minute**. As written it can read the whole day.
- *Item*: B counted any article. With the file's own definition (own story, 8-K, rating, release) the cells change, see RT-04.
- A's counts for RT-01 use tickets of the whole day, not up to 15:40, and RT-06 counts the real opening, not the 09:25 price.

## Idea by idea

**RT-01, cushion taken away: repair, 8.** Known at 15:40, order in by 15:50, cost 3.7 is right.
- Recounted at 15:40, days with a release: today 7,193 (3,017 leaned / 1,593 along), evening 6,697 (2,915 / 1,475).
- A quarter of the leaned shorts have already traded 10% down (12.5% of all leaned rows). The engine drops them: about 660 leaned trades a year, not 860.
- 17 against 5 is too generous. LW-01 makes 12.0 over ranks 1-2000 but 9.3 in ranks 1-1000, and the 30-ticket filter leaves a median rank near 600. My guess: 13 against 6. Leaned moves are also larger (3.0 against 2.6 deviations).
- *Repaired:* one slope over both groups with a dummy for the group ("half as large in the evening" can't be read with an error of 4), inside thirds of move size, locked shorts out. Dead if the pooled leaned less along is under 6 or t under 2, or if the evening slope is below -4. Net shares beside it.

**RT-02, the bell remembers: repair, 7.** The best trade in the file; it doesn't need the law.
- "It can use 2012" is wrong: with four own pay dates needed I find 3 cases in 2012 and 379 in 2013.
- Over 0.75%: 1,412 in 2014-2017, **350 a year** (0.75-1% 843, over 1% 569). Most are in the lower band, where PF41 suggests about 4 to 6 and not 14.5. So 12 at 4.7, not 15.
- 62% of all high-memory payers fall on days with eight or more of them. Errors must be by day: nearer 5 than 3.
- PF41's short from the open makes 1.8 on days with eight or more payers and 10.4 on others. The day leg at 10.6 of cost is no trade. A double order ($50,000) is a median 3 to 4% of the swollen auction, but over 10% in nearly a third of the cases.
- The rival is retail share, not only yield: PF41's nights over 1% make 19.5 above its median and 0.9 below.
- RB-09 in the bell area is the same trade with another meter. Run both as one family.
- *Repaired:* night leg only, over 0.5% yield, ticket by memory. Dead if top less bottom third by memory is under 5 inside halves of retail share *and* inside yield bands. The day leg is a column, on days with fewer than eight payers.

**RT-03, deepest gaps by past lean: repair, 5.** Known at 09:25, cost right.
- The rule ranks inside thirds of retail share, but the counts (2,041 / 961 / 713) are thirds of everything. Inside the household third their sample gives 310 a year; with 100 tickets as the only filter I get 6,137 names in four years, 510 a year.
- The trait foretells today's lean at 0.25, and today's lean is 3 bp of volume. A spread of 60 against 20 doesn't follow; I'd say 50 against 40, with an error of 22. ST-02 already holds these trades.
- *Repaired:* distance under the 250-day high is the **main** row (2012-2017, no odd lots), as a slope inside ST-02's trades with volatility held equal; past lean is the second row. Dead if the slope has the wrong sign or t under 1.5. It is a weight, not a new trade.

**RT-04, one o'clock: repair, 7.** The best test of the law. Bucket 41 is known at 13:00, entry 13:01, cost 5 to 5.4 right.
- With the file's own definition of item I count 61,136 stretches: without an item 15,252 leaned / 13,299 along; with one 4,879 / 3,243 (8-K, rating or release only: 3,457 / 2,101). Error of the interaction 2.6 before clustering by day, say 3.
- A kill line of 6 is larger than the whole effect of PF23 (3.9 to the close). The law can be true and still fail.
- "None, leaned" is a subset of PF23. "Item, leaned, followed" at 5 for 5 is no trade: PF23 *faded* with news still makes +1.8.
- *Repaired:* run it on PF23's trades plus the item cell. Judge to the next open (cost 4.7 to 5). Dead if the interaction is under 4 or t under 1.7, or if both slopes have one sign. Trade only the no-item half: 8 at 5 to the next open.

**RT-05, the duel: repair, 5.**
- PF39's control says it already: the same rise with retail under twice its norm makes 0.0 at 5.2 over 12,004 nights. Outside frenzies there is little to split. My count without an item: 3,545 leaned / 3,220 along, 800 a year; I'd guess 5 at 5.4.
- Frenzies alone (125 a year) can't be decided, and RB-02 splits the same PF39 nights by the morning's queue: one family, one bar.
- *Repaired:* a second table of RT-01's module; as a trade only a weight inside PF39's 3x form without news (surprise over +0.06 full, under -0.06 none). Dead under 8 there.

**RT-06, gaps up beyond three deviations: drop, 3.**
- It is NE68's mirror again: of 1,021 cases I count (not 1,367) 61% gap over 8%, median 9.3%; 63% are results.
- 14% carry a merger story: targets pinned at a price, which don't "go on". The rule doesn't exclude them.
- Against it: F453's mirror -2.0, CF11b's mirror -15.2, F458 no slope by retail share on gaps up (-2.1). For it: one number with t 2.0. Honest forecast 5 at 5.3.
- With an error near 20, a line at 20 is a coin toss. Keep one row (gap in deviations, targets out) in F458's mirror table.

**RT-07, downgrades from half past ten: repair, 5.**
- I count 2,542 with 20 tickets: 731 leaned, 942 along. **24% of the leaned are under Rule 201 by 10:30** and can't be sold at the market: 555 left, about 140 a year.
- CR-01 sells the same names in the opening auction (household half 34.1 to the close). Whoever trades that is already short; this can only be a second unit.
- My guess: 10 at 6, error about 11.
- *Repaired:* a column on CR-01's downgrades of all crowds: 10:31 to the close by lean, locked names out. A second unit only if the slope is 10 and leaned names make over 12.

**RT-08, one count, two signs: drop, 3.** By its own account an error of 20 on a guess of 35, from a count with a median of 3. F453 already carries the number of deep gaps (`many`) beside each trade: read that column, no module.

**RT-09, savers buy what they know: drop, 3.** The cause is a surprise of 0.02 to 0.03 in odd lots, a fraction of the 3 bp above. CF16 found nothing in retail names after falls of 1.5% (-1.7, t -0.5, sold open to 10:30). 18 days a year, 4 in 2017. My guess: 3 at 5.

**Order:** RT-04 and RT-01 in one module with RT-05's table; RT-02 with RB-09; RT-03 and RT-07 as columns on ST-02 and CR-01, read through the pooled slope.
