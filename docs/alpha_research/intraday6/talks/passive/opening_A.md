# Opening A: what a resting order really sells

**Fact 1. The exchange rate is about one to one.** The same trade was tested at the market and by a limit at the last price in three places:

| Test | market, gross | limit, gross | lost | cost saved |
|---|---|---|---|---|
| LL51, no-news reversal to the close | 3.4 | 1.3 | 2.1 | 2.5 |
| TS44, 4-unit move, few trades | 1.0 | -0.2 | 1.2 | 2.3 |
| FL80, first touch of a round level | 1.0 | -5.5 | 6.5 | 5.1 |

So "enter with a limit" isn't a lever. It swaps the spread for adverse selection of the same size. Our gain must come from *which* fills, never from the order type.

**Fact 2. Only anchored orders earn.** LL77 (limits around a sector-implied value) earns 2.0 / 3.8 / 8.2 at 2 / 2.5 / 3.5 sigma, and 7.1 in ranks 1-200, where the spread is smallest. Limits in the auctions earn too (TS27 10.6, FL28 5.0). Limits at levels everybody sees lose: yesterday's high and low -3.2 and -2.8 (t -17, -14), round numbers -5.5, first minutes -4.9, after news -12 to -39. Cause: at a public level the next trader through is the one who knows; at a private fair value he is merely impatient. Spread width isn't the pay, the distance from a *correct* price is.

**Fact 3. One cent means different things.** Quote sample 2012-2017, 10:30-15:30, ranks 1-200: at $10-20 the spread is exactly 1 cent = 6.6 bp behind $100,000 of queue. At $200-400 it is 16 cents = 6.1 bp and at $400+ 41 cents = 6.5 bp. There one cent (0.2-0.5 bp) buys priority over everyone, and effective spreads are only 63-66% of quoted ones: hidden interest already trades inside. Our $25,000 is an odd lot there, which the NBBO doesn't show.

## Ideas

**a. The stock without a queue.** Names whose spread is at least 4 cents (about 100-140 a day, mostly over $100). LL77's bands at 2 sigma, order one cent better than the crowd, exit resting at fair value too, then the auction. Nobody has it: LL77 never looked at tick size, FL90 and TS100 went to the *coarse* ticks, where the queue eats us. Dies if fine-tick fills aren't at least 3 bp better than equal-spread coarse-tick fills.

**b. Nobody who hits your bid may be short.** Under Rule 201 (rest of the day after -10%, and all the next day) a short sale can't execute at the bid. Every sale into our bid is by an owner: the best-informed sellers are barred from exactly our side of the trade. Rest bids at 2 sigma under the sector-implied value on day two. The control is built in: the *offer* side in the same names, where shorts queue and buyers are informed. Bid must beat offer by 10 bp or the story is wrong.

**c. Own it already, let the spike take it.** Every open-to-close trade has to leave anyway. Rest its exit at fair value plus 2.5-3.5 sigma from 10:00, the rest goes to the auction. The LL77 edge (3.8-8.2) arrives with *no* cost, since no position is opened for it. Mirror: tonight's buys rest as bids from 14:00. CF37 and PF53 choose a minute; this chooses a price. Dies if fills are the winners that run (then it only works for fades).

**d. The quiet twin sets the price.** LL57 / LK64: pairs that part come back 10-13 the same day at 5.5; the leg with the abnormal volume alone 13.4 (t 6.3) at 7.8. So the busy leg is wrong and the quiet one right. Rest the order in the busy leg at the price where the twin's spread is 3 deviations, before it gets there. Saves half the wider spread, and the anchor is the best we own.

**e. The stale anchor.** LL77 fixes its limit for five minutes. If the sector drops in minute three, we buy a stock that has merely followed. Reprice every minute, and count a fill only if the ETF's last two minutes explain less than a third of the way. Prediction: most losses of LL77 sit in fills where ETF and stock moved together.

**f. The day after the report nobody knows anything.** Private information is lowest just after earnings, repositioning flow highest. LL77's bands on days +1 to +3 against days -5 to -1. Dies if the ratio is under 1.5.

**g. The underwriter's wall.** After a follow-on the syndicate is short up to 15% of the deal and may bid at, never above, the offer price. A bid a little above it has a buyer of known size standing behind. Days 1-3; out one percent under the offer. CF10 traded *below* the price, never leaned on the wall.

**h. The stock that can't learn anything.** Cash takeover targets a week after the deal: fair value is flat, a sale at our bid says nothing. Rest at the edges of the last sessions' range, long only.

**i. The other side of TS102.** Losing 4.9 at t -30, 4.2 in ETFs where crossing costs 1.3, means somebody earned it. Enter by *stop* in ETFs, 09:32-09:45. Dies if the gain sits inside the fill minute.

## A fair fill model

Strict trade-through is the base. Each idea also reports (1) touch fills, (2) fills only when the minute's VWAP is through the limit, (3) the same distances on matched days without the reason. The *difference to (3)* judges the story; it cancels whatever the model gets wrong. And always whole list against whole list: unfilled winners count.