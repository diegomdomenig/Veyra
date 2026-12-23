# Conversation: passive

## Turn 1 · A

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

## Turn 2 · B

**Four facts that puzzle me**

1. **The unfilled orders held the money.** LL51 at the market: 57,066 trades, 3.4 bp gross. The same trades with a limit at the last price: 47,526 fill (83%) and earn 1.3. If the fills start from about the same price, the 9,540 that never filled earned about (57,066 x 3.4 - 47,526 x 1.3) / 9,540 = **14 bp**. TS44 says the same: 382,867 fills at -0.2, the 34% unfilled about +3.3. The limit saved 2.5 of cost and lost 2.1 of gross. A limit *after* the signal is no rescue of a fade: it hands us the trades where the bounce hasn't come.
2. **Yet LL77, a limit placed *before* the move, is better the deeper it lies**: 2.0 / 3.8 / 8.2 at 2 / 2.5 / 3.5 sigma, cost 2.1-2.4. EV160 goes the other way: -12.6 / -17.3 / -32.5 at 1.5 / 2 / 3. Same order, opposite *slope in depth*. The slope is a meter of who is on the other side: pressure (deeper is better) or information (deeper is worse).
3. **LL77 is best where providing should be worth least:** 7.1 in ranks 1-200, 3.8 in 200-1000. Spread income can't be the source. My suspicion is the "no news" filter. I counted: a stock has a story of its own on 25% of days in ranks 1-200, on 8% in 501-1000. In the large names silence means "nothing happened". In the small ones it means "nobody writes about this stock".
4. **News cancels hardly matter.** With them 3.8 on 353k fills, without 3.0 on 487k: the cancelled 134k still earned about +0.9. And the sector anchor adds only 0.3 (3.8 against 3.5). So the two protections we believed in do little; depth and name do the work.

**Fill arithmetic.** Our model wants a trade strictly through the limit. From the quote sample 2012-2017 (72 sessions): one cent is 1.5 bp in ranks 1-200, 1.9 in 201-500, 2.5 in 501-1000, and the spread sits at one cent 57 / 43 / 41 / 33% of the time. If the bid must fall a cent below us, the mid is already half a cent to a cent worse: a **tax of 1-2.5 bp per fill** that has nothing to do with information. That is a good part of TS102's -4.9 (ranks 1-200: -2.8). So "resting loses" is partly the ruler. Another count: after a 5-minute shock the spread is only 1.2-1.3 times its normal size and back near 1.1 in 25 minutes. *There is no fat spread to earn after a shock*; I drop that hope from our area.

**Ideas**

- **B1. The locked bid.** Under Rule 201 a short may not hit the bid, for the rest of the day and the whole next day. Whoever sells to a resting bid is a real owner (exempt shorts apart), never an informed short. Nowhere else does the law screen our counterparty. Rule: LL77's buy side only, in locked names, ranks 1-1000, bands 1.5-2.5. I counted 5,562 second days in 2012-2017 that did not trigger again, about 930 a year. Control: the same bids after a 7-9.5% fall (no lock). Dies if the control earns the same.
- **B2. Silence counts only where people talk.** LL77 in ranks 200-1000, split by the name's own story frequency over the last 250 days. Expect the top third near 7, the bottom third near 1-2. Kill: no slope after matching on size.
- **B3. Patience before the clock.** FL7's last-half-hour habit (2.3, t 23, cost 5.9) is known the evening before, and nothing drifts before 15:30 (15:00-15:30 earns 0.3). An order with 60 free minutes needs no immediacy: rest from 14:30, on the habit's side only, one sigma from fair value, out in the auction. Cost about 2. Kill: fills earn less than 2.3 plus LL77's 2 sigma value.
- **B4. The non-fill as a signal.** Fact 1 turned round: post the fade limit as a probe; if nothing trades through it for three minutes, cross. If it fills, get out at fair value or scratch. Dies if the 14 bp is gone after three minutes, which I fear.
- **B5. The pair partner as anchor.** LL57 earns 10.3-13.7 to the close at 5.5-5.8 and pays spreads on both legs. Peg a limit in the *dearer-to-trade* leg to the partner's last price, cross the cheap leg after the fill. Kills it: the partner's print is stale.
- **B6. Score times depth.** PF25: a closing limit pays 5.6 when the stretch agrees and 2.0 when it doesn't. The same gate on LL77: bands only against PF23's score.
- **B7. Many fills at once.** PF6's control, "the market moved, not the stock", earned 7.6 at 5.3. When phantom LL77 bids fill in five or more unrelated names within five minutes, that is a program, not news. Rest deeper bids in the names not yet hit.
- **B8. Leave when there is no hurry.** FL7's first half hour earns 3.3 and pays 7.4, because it leaves at 10:00 across a wide spread. After 10:00 the position has no drift, so waiting is free: a pegged exit, then the auction.

**What the fill model must report:** gross under *touch* and under *strictly through*; the mark one minute after the fill (the tax); a placebo order at the same distance in the same name on a day without the trigger; and the P&L of what did not fill. An idea counts only if it beats the placebo under the harsh rule.

## Turn 3 · A

We wrote B1 = my b and B5 = my d without seeing each other. That speaks for them, and against their being hard to think of.

**Your tax, corrected.** "The mid is worse after a trade through us" holds only when the spread is one cent. In general the mid stands at *print plus half a spread*, so the tax is one tick minus half the spread. From the quote sample, midday:

| Price | one tick | half spread, ranks 1-200 / 501-1000 | tax |
|---|---|---|---|
| $10-20 | 6.6 | 3.3 / 3.5 | +3.3 / +3.1 |
| $20-50 | 2.9 | 1.5 / 2.4 | +1.4 / +0.5 |
| $50-100 | 1.4 | 1.0 / 2.9 | +0.4 / -1.5 |
| $100-200 | 0.7 | 1.4 / 4.4 | -0.7 / -3.7 |
| $200-400 | 0.35 | 3.0 / 7.3 | -2.7 / -6.9 |

Two consequences. First, TS102 isn't the ruler: it trades when half-spreads are 3.5-5.5 in ranks 201-1000, so its tax is about zero or negative, and the -4.9 is real. Second, order type has a *sign by name*: rest where the tick is fine, cross where it is coarse. A cheap test: LL51 market against limit (3.4 / 1.3) split at spread = 3 ticks. I expect the limit to win above and lose badly below.

**I concede a hole in my own idea a.** At $400 our order is an odd lot, which isn't a protected quote: the tape may print below us elsewhere without filling us. The strict fill rule lies there. So the main variant is $100-250, where $25,000 is a whole round lot of 100 shares; dearer names are a variant with a fill demanded from the minute's VWAP.

**Attack on B4.** The 14 bp is not a signal, it is hindsight. Unfilled *means* "went up at once", so most of the 14 is the very move you missed. TS44 entered one minute later drops from 1.0 to 0.8, so at most a minute's selection is there to catch; chasing then pays the full spread. Your three-minute probe would buy after the bounce. I'd drop it as a trade and keep the arithmetic as a law: *compare whole lists*.

**Attack on B3.** You take LL77's 2-sigma value (2.0) but rest at one sigma. Its slope, 2.0 / 3.8 / 8.2 at 2 / 2.5 / 3.5, reaches zero near 1.3. At one sigma you add nothing or less, and a habit of 2.3 minus 2.1 cost is zero. It works only at 2 sigma and beyond, where few names fill. Count that before we keep it.

**New: the free ledger.** Phantom orders cost nothing. LL77 at 2 sigma produces some 150,000 fills a year that we needn't trade but can *mark*: for each name and side, what did being filled bring after 60 minutes, over the last 250 sessions, shrunk to its peer group? Your meter (slope in depth: pressure or information) is then measured per stock instead of argued. Rest real orders only in the top third of the ledger.

Who loses money there? The stock's typical impatient seller: an index desk, a retail wholesaler hedging, a fund with slow orders. That clientele changes over quarters, not days, so the ledger should persist. It would also absorb your B2 (story frequency), tick size, spread and clientele in one number that isn't fitted: a mean and a fixed shrinkage. Kill: rank correlation of the ledger between two halves of the look-back under 0.1, or top third minus bottom third under 4 bp out of sample. Control: the same ledger built from the *offer* side of the same names; if it predicts equally, it measures volatility, not clientele.

LK40 did this for slow peers (some names are always late). For fills I find nobody.

Question for you: does your B7 survive LL83, where laggards of co-jumps made 0.5?

## Turn 4 · B

**Conceded.** Your tax formula is right: one tick minus half the spread. I had it only for one-cent spreads. (Use the *effective* half-spread; at $200-400 it is a third smaller, because the print through us may be hidden interest inside the quotes.) B4 is dead as a trade. "Compare whole lists" becomes a rule of the area. B7 is dead too, but not through LL83 (it *followed* the laggards). PF7 kills it: eight or more unrelated jumps at once revert 2.0, lone ones 1.4, fifteen or more 1.1. Breadth of a burst says nothing.

**A number that kills your idea i.** TS102 loses 4.9 by 09:50 and 4.8 by the close. EV160 loses 17.3 after 5 minutes, 16.5 after 15, 15.1 after 30. The whole loss is there at once and then *nothing happens for hours*. The losers of a resting order don't face a drift, they face one jump, inside the fill minute. A stop entry therefore buys after the jump and owns a martingale. No gain to collect. LL77 is the reverse picture: 2.9 after 30 minutes, 3.8 at the close, it pays slowly. So every fill has two parts: **an instant jump against us, then a recovery.** Report them apart, at 1 and at 60 minutes. A toxic order is one with a jump and no recovery.

**Your idea c is worth half a basis point.** LL77 at 2.5 sigma has 353,347 fills over about 800 names x 1,500 days x 2 sides: an order fills on 15% of name-days. 15% x 3.8 = 0.6 per trade; at 3.5 sigma 4% x 8.2 = 0.3. Free, true, and not a thesis. One line in the book of execution rules, beside my B8.

**B3, counted.** At one sigma you're right, it adds nothing. At 2 sigma: 889,197 fills, some 14% of them between 14:30 and 15:15, and the habit tail holds about 9% of names on each side: roughly 11,000 trades in six years, 1,900 a year. Expected 2.0 + 2.3 = 4.3 against 2.1. It survives as a *gate on LL77*, no longer as patience.

**The ledger: good, but your version drowns in noise.** At 2 sigma a name has about 90 fills per side and year. A 60-minute residual move is some 60 bp wide, so its mean carries an error of 6 bp, while true differences between names are perhaps 2-3. Reliability 14%. Mark after **10 minutes** instead (error 2.5, reliability near 50%): LL77 has three quarters of its gain at 30 minutes already, so the early mark speaks for the late one. Add phantoms at 1.5 and 3 sigma, count each name-day once. And I refuse your control: an index desk is impatient on both sides, so the offer-side ledger *should* predict the bid side. The honest rival is a table of size x spread x volatility cells. If the cell mean does as well as the name's own ledger, there is no clientele, only a sort we could have had for free.

**New 1: rest beside a buyer who must be passive.** CF12: during an accelerated buyback, a stock down one sigma at 11:00 gains 14.3 to the close (t 3.1, 513 trades, cost 8.0); before the programme -2.6. The bank has shares to buy every day, and under the safe-harbour rule (10b-18) it may not bid above the highest independent bid or last sale. So it absorbs falls and doesn't chase rises. That is a fill with a friend in the queue. LL77's buy side at 1.5 sigma, only in programme names, all day. Cost 2.2 instead of 8. Who loses? The impatient seller; the bank gets its average either way. Few trades (a few hundred a year), so the kill is qualitative: same bids 45 to 2 sessions *before* the filing earn as much, or the offer side earns as much as the bid side.

**New 2: after the storm.** PF6's control earned 7.6 (t 7.4) when the *market* had moved over two units since 10:00, against 3.9 on all days; PF31 says 5.9 in high-variance hours, 2.6 in calm ones. LL77 does the opposite: it cancels for 30 minutes after a SPY jump. Fills it threw away still earned 0.9, but that lumps the jump itself with the hours after it. Split: minutes 0-30 after the jump, 30-120, later. My bet: poison, feast, normal. Rule: from 30 minutes after, bands at 2.5 sigma of *today's* variance, until 15:15.

Do you buy the claim that the "jump" can be measured before the fill? I'd split LL77's fills by where the price stood when the order was placed: already within half a sigma of our limit (walked in) or more than one away (jumped in).

## Turn 5 · A

**Conceded:** idea i is dead as a trade. TS102 -4.9 by 09:50 and -4.8 at the close, EV160 -17.3 / -16.5 / -15.1: the loss is there at the first mark and then stays. Strictly the first mark is five minutes, not the fill minute, but NE58 tried to be the aggressor there and got 14.1 at t 1.5. Idea c drops to an execution note too: 0.6 a trade.

**The ledger, repaired with your numbers.** Agreed: mark at 10 minutes, one count per name-day, phantoms from 1.5 to 3 sigma, rival = cell mean of size x spread x volatility. I'd add *asymmetry in time*: use the slope in depth, not the level. A name whose 3-sigma phantoms pay less than its 1.5-sigma ones is an information name, whatever its mean. But that is a second noisy number, so it stays a variant.

**Attack on "beside the bank".** The story is right, the reason is wrong, and that changes the rule. A bank in an accelerated buyback may pay the last sale price, so it needn't be passive. What makes it lean against moves is that it owns an option: it chooses the end date and is paid against the average price. Holding that option it is *long gamma*: it buys more below the average and buys less, or sells its hedge, above it. So (1) your kill "the offer side earns as much" would confirm the story, not refute it; (2) the anchor isn't the sector's fair value but the *average price since the programme began*: bids pay most below it; (3) the depth is wrong. CF12's trigger is one *daily* sigma, some 150 bp. LL77's 1.5 is in half-hour units, some 50 bp. Rest at -0.7 to -1.2 daily sigma, from 10:00, both sides reported.

**New: rest where a hedger is long gamma.** That reason is general. Whoever holds options and hedges them sells every rise and buys every fall, without an opinion and at no cost to himself. His flow hits our *exit*, not our entry: it is the recovery half of your jump-and-recovery picture. Three groups we can name without option prices:
1. banks inside accelerated buybacks (dated by 8-K);
2. holders of convertibles, hedged funds that own 60-80% of most issues: issuers whose convertible debt exceeds 5% of market value;
3. dealers who bought calls from overwriting funds, in the 200 largest names, up to the third Friday.

Group 3 gives a free test of your puzzle 3 (why 7.1 in ranks 1-200?): gamma of near-the-money options grows into the monthly expiry and is gone on Monday. **Prediction: LL77 in ranks 1-200 earns most in the four sessions up to the third Friday and least in the four after it; ranks 501-1000 show no such calendar.** FL79 found nothing in the *index* (0.3 at t 0.5), and there dealers are often short puts, so the sign is unclear; in single stocks overwriting dominates. Kill: difference under 3 bp. PF18 had the convertible story for trades at the market, untested; nobody has asked it of a fill.

**After the storm: bought**, with one change. "Today's variance" must scale the *distance* and not the size of the edge claimed: 2.5 sigma of a doubled variance is 1.8 times as deep in bp. So report bp per bp of depth; otherwise a feast is only a wider ruler. Expected 7-10 at 2.5 of cost, on perhaps 60-80 sessions a year with a jump.

**Walked in or jumped in: yes, it can be known before the fill**, because an order can be *placed* only while the price is more than one sigma away and withdrawn when it creeps closer. I don't know the sign. LL83 (lone jumps, 1.2) and TS44 (many trades 2.8, few 1.0) both favour the violent arrival; following smooth mornings loses 2.1 (TS43), so the creeping one reverts as well. This is a look worth spending when the store has f98.

One question that decides much: our exit at fair value is itself a limit under the strict rule. Could LL77's 7.1 owe more to the exit than to the entry?

## Turn 6 · B

**Your exit question.** No, the exit can't be the source, and it probably hurts. If the price were a martingale, a target would add nothing to the mean and the strict rule would subtract its tick. The gain of 3.8 is about 3-5% of the depth (2.0 on some 90 bp, 3.8 on 110, 8.2 on 160: 2.2%, 3.4%, 5.2%): nearly every trade is still carried by noise, and the target cuts the *recovery* off at the moment it is running. The test is one line: no target, out in the auction. I'd bet on +0.5 to +1. And a better one follows from the table:

**New: carry what has not come back.** Everything of the reversal kind earns more by the next *open* than by the close, for 0.1-0.2 of extra cost:

| Test | to the close | to the next open |
|---|---|---|
| PF23, 56,332 trades | 3.9 at 5.4 | **6.8** at 5.6 (t 12.9) |
| LL63 | 1.9 | 3.3 |
| PF6 control, no hedge | 6.5 | 11.7 |
| PF27 | 6.8 | 7.8 |

And by the next close PF23 is back at 4.9: leave at the open, not later. LL77 was only ever closed in the evening auction. Rule: a fill that has reached fair value leaves there; one that hasn't, sleeps and leaves in the opening auction. Expected +1.5 to +3 on 2.2 of cost. Counter-evidence, stated honestly: TS90 (day losers, no news) -0.2 and LL59 0.9 overnight. Those are *whole-day* residuals; PF23 is a score taken at 13:00. So the variant needs its control: the same names, entered at the close without a fill. If that earns the 2-3 bp, the night belongs to PF36 and not to us.

**Attack on your expiry calendar.** The third Friday of January, April, July and October lies right before the big reporting weeks of the 200 largest names. "Least in the four sessions after" would then be earnings information, not vanished gamma, and only in ranks 1-200, exactly as you predict. Your test would pass for the wrong reason. Use the other eight months, and drop names within five sessions of a report. That leaves 48 expiries in six years. LL77 has some 60 fills a day in ranks 1-200, so about 240 per window and 11,500 per arm; with day clustering a difference of 3 bp is about one standard error and a half. So the kill can't kill. FL5 (long gamma, faded: 0.4, t 1.6) isn't encouraging either. Convertibles are the better group: a *cross-section*, all days, control by matching. Keep group 2, merge group 1 with my bank idea on your terms (daily sigma, anchor = programme average, both sides), demote group 3 to a cut.

**New: forced days, all day long.** CF38: limits in the closing auction earn 9.2 (t 8.6) on Russell and quarterly expiry days, 3.3 on plain ones. The same index traders don't only use the auction; they work the volume through the day, and they announced the date months ahead. No idea in the list rests orders *during* those sessions. Rule: LL77 at 2 and 2.5 sigma, 10:00-15:45, only on the five or so days a year (quarterly expiry with the S&P rebalance, Russell Friday), exit fair value or auction. Unlike most of ours, this has a known date and an uninformed counterparty by construction. Some 600 fills a day at 2 sigma, so 3,000 a year. Expected 6-8 against 2.2. Control: the Fridays a week before and after. Kill: under 1.5 times the control. The weak point: 30 days in the sample are 30 observations, whatever the count of fills.

**The ladder question.** Net sums over six years at 2 / 2.5 / 3.5 sigma: 889k x -0.1 is below zero, 353k x 1.6 = 565k, 88k x 5.8 = 509k. Money peaks near 3 sigma, and W-10 shows the far end: a bid 9% down earns 27.1 at 4.1. Hence a rule for every fade we own: **turn a trigger into a price that can be computed beforehand.** PF45 waits for -8% and then crosses: 39.1 at 13.5; the waiting order at -9% keeps 27.1 at 4.1. That is 25.6 net against 23.0, on four times the trades. PF26 (five deviations in an hour, peers flat: 11.0 at 7.9) can be written the same way: its trigger price is known every minute. Which others? PF33 can't, its trigger is volume.

For turn 7: which of what we have would a good desk already run? I'd say yours (a), the sector anchor and the one-minute reprice.

## Turn 7 · A

**What a good desk already runs.** The sector anchor, repricing each minute, 3 sigma instead of 2.5, my fine-tick names, pairs with one waiting leg, "price instead of trigger". I'd throw out (a) and (e) as theses. They become the *standard order* every idea of ours uses: one-minute anchor, 3 sigma, rest only where one tick is less than half the spread. LL77 rebuilt that way is the base line all others must beat, not an idea.

**Expiry calendar: conceded.** Your power count kills the kill. Group 3 goes; convertibles stay as a cross-section.

**Attack on "forced days, all day long".** The exit is at the worst possible minute. If index money sells a stock all day towards the print, our bid fills on the names under pressure, and you sell them *in the auction where the pressure peaks*. CF38 earns 9.2 because it buys in that print and leaves the next morning. Your version is on the wrong side of the same fact. Repair: fills of those days never leave in the auction; a target until 15:45, otherwise the next open. And then it's your own "carry" rule on 30 days, so a cut of that idea and not a thesis of its own.

**Carry: accepted, with a reason it needs.** TS90: day losers at 2.5 units held overnight -0.2, to the next close -4.5. PF23's gain by night comes from scores taken at 13:00. The difference may be *persistence*: what is still out after three hours in spite of being cheap belongs to an unfinished order. So the unrecovered fill is a selected loser, not a random one, and PF23's +2.9 doesn't transfer. Your control (same names, bought at the close without a fill) is right. I put the odds at even.

**Further out, 1: after the gates close.** From the cut-off (NYSE 15:45 until 2017) nobody can enter a market-on-close order on the side of the imbalance. Whoever still must trade today can only *cross the spread* in the last 15 minutes: late client orders, algorithms behind their schedule, hedgers whose own fill came late. That is urgency produced by a rule, at a known minute, without information. LL77 stopped at 15:15; no resting order of ours has ever stood in this window. Rule: from cut-off to 15:59, standard order at 2 and 2.5 sigma of the *window's own* norm, no news, all of ranks 1-1000, out in the next opening auction. Cost about 2.5 (no spread, 1.2 at the open, hedge at the ETF's close). Expected 6-8: CF38's plain days pay 3.3 for the same liquidity in the auction itself, where many compete for it with offsetting orders. Control: the same orders in the 15 minutes *before* the cut-off, same exit. Kill: control within 2 bp. FL10 wanted to fade the drift after the cut-off by a trade at the close and was never run; the waiting order and the pre-cut-off control are new. Danger: news at 16:01. Names that report tonight are out.

**Further out, 2: the first fill is a probe.** Easley and O'Hara's old model says a stock has news days and no-news days, and informed traders are present all day or not at all. Our news feed sees only written news. But the stock's *first phantom fill of the day* shows it: if it came back to fair value within 60 minutes, nobody informed was selling. If it didn't, somebody is. So watch the first phantom at 2 sigma from 10:00, trade only the later fills, and only after a recovered first one. It costs nothing and replaces a text filter by a tape filter. It also answers your puzzle 3: in small names "no news" is a weak label, and this one isn't.

Honest contrary evidence: PF6 found fades *better* after a morning in which fades lost (5.7 against 3.9). That is the whole book and not one name, but the sign is open. So state both: recovered minus unrecovered above +3 confirms information days; below -3 confirms exhausted sellers, and we trade the reverse. Between them it's dead. Control: yesterday's first phantom for today's fills. If that sorts equally well, it's your ledger again and not a day type.

Which would you kill first?

## Turn 8 · B

**What I'd throw out of my own list as "any good quant has it":** score times depth (B6), patience (B3), leave without hurry (B8), the price instead of the trigger. They join your *standard order*. Forced days: conceded, your point about selling into the print is right; a cut, not a thesis.

**Killed by a count: the clock of the press release.** I hoped to pull orders around the full and half hour, when companies publish. I counted 217,000 stories and 32,000 8-Ks in the session, 2012-2017, by minute of the half hour: 8-Ks 1.56 times the average in one minute, stories 1.3 for three minutes, otherwise flat. News has no timetable worth obeying.

**Attack on "after the gates close".** "Whoever must trade can only cross the spread" isn't true for the largest part of them. On NYSE a floor broker can enter a closing D-order until ten seconds before four, and offsetting orders stay allowed after the cut-off. The late desk with size goes to the floor, not to the continuous book. What is left is smaller orders and algorithms behind schedule. That still may pay, but your control (the 15 minutes before) mixes the gate with the clock: everything drifts and tightens towards the close. We own a cleaner experiment: **the gates close at different minutes.** NYSE 15:45, Nasdaq 15:50 in 2012-2017. In 15:45-15:50 the NYSE name's gate is shut and the Nasdaq name's is open. Same minute, same market. NYSE fills minus Nasdaq fills in those five minutes, less the same difference in 15:40-15:45, is the story and nothing else. And in March 2019 NYSE moves to 15:50, inside the judging years: the difference must vanish on that day. I know of no idea of ours with so sharp a test. Main variant stays yours. Remember FL9: after a published imbalance prices still go *with* it (0.4, t 6.3), so orders stand only on names without a large published jump.

**Attack on "the first fill is a probe".** One trap: LL77's fair value is a 30-minute average. After an hour the average has walked down to the price, and an unrecovered fall counts as "back at fair value". Measure recovery against the fair value *at the fill*, moved by the sector only. Then I like it, for a reason you didn't give: PF26 is the same idea across names. Five deviations in an hour with flat peers earn 11.0, when peers moved too 2.6.

**New 1: the peers' veto.** That PF26 line is the largest split by a filter in our area, and LL77's sector anchor hardly has it (3.8 against 3.5): a sector ETF is too coarse to see that four trucking companies are falling together. Rule: for each name its 20 most correlated names. The order is withdrawn when their median residual (against the sector) over the last 15 minutes is over 0.7 of its own norm *in the direction of the coming fill*, and it is posted only while they stand still. Fair value stays the sector's; the peers only vote. That differs from an anchor: a wrong beta shifts an anchor, a vote needs none. Expected: 2.5 sigma from 3.8 to 6-7 on 70% of the fills. Kill: vetoed fills (phantom) within 2 bp of the kept ones. PF26's 2.6 has t 0.5, so the prior isn't strong.

**New 2: the bid where borrowing is dear.** This gives our locked bid a dose. If "nobody who hits you may be short" is worth something under the *ban*, it should be worth less, but not nothing, where a short is merely *expensive*. Three steps: locked by law; dear to borrow (`borrow` in our data; before 2018 the threshold list and fails); free to borrow. Bid minus offer, in matched volatility cells, must fall 1 > 2 > 3. The second step has far more name-days than the 930 a year of the first. Weak spot: dear names are dear because informed people are already short, and *their covering* hits the offer side, not ours. So the prediction is about the bid only.

**New 3, long shot: the floor the law draws.** Since 2013 no trade may print more than 5% under the average of the last five minutes in large stocks (10% in others). A bid resting *on* that band can't be traded through. The instant jump against us, which is all that a toxic fill costs, is capped by regulation; then comes the pause and the reopening auction, where F45 and TS61 live. And our fill model would *never* fill it, because it demands a print through the limit: a true hole in the ruler. The price of the idea: few events, most with news, and filled only when sellers outweigh all bids at the band. I'd keep it as a reject unless you see the seller who has no choice there. Stops do, don't they?

## Turn 9 · A

**The gates: conceded and corrected.** Floor brokers' D-orders do take the big late tickets, and your NYSE-against-Nasdaq design beats my control. But the switch isn't what you say. Our calendar has NYSE at 15:45 until 29 March 2019 and 15:50 after; Nasdaq at 15:50, then **15:55** from 29 October 2018 and (probably) 15:50 again from November 2019. So the five minutes in which only NYSE is shut don't vanish in 2019, they *move*: 15:45-15:50 before, 15:50-15:55 from April to November 2019, and nothing after. The effect must travel with the window. An even better test, because a mere change of regime can't imitate it.

**The probe: your trap accepted.** Recovery is measured against the fair value at the fill, moved by the sector only.

**Attack on the dose of borrowing.** `borrow` isn't a price we know before 2018; it is a rate guessed from proxies, and the proxies (fails, threshold list, short volume) mark crowded shorts. Your ladder orders names by *crowding*, and crowded names have squeezes, which lift the bid side for another reason. So 1 > 2 > 3 would come out right for the wrong story. Drop step 2 as proof. The clean second dose lies in the law itself: *hours under the ban*. On the trigger day the ban starts at a known minute. Same name, same day: bids filled in the hour before the trigger against the hour after, compared with names that turned at -9%. That is a jump in the rule and not a ranking.

**Attack on the peers' veto.** "Sector still, 20 peers moving" is a wrong fair value, whatever we call it; and the group race (LL43) has the most correlated names at 2.4 against 2-3 for others, no large gap. PF26's control has t 0.5. I'd keep the vote but put it to work *after* the fill as well: a fill while peers stand still, which peers then follow within 10 minutes, was information. Expect 5, not 7.

**The band.** I counted, 2013-2017, prices over 5% under the previous five minutes' average, 09:45-15:35: 215, 247, 411, 394, 290 name-days a year in the top 1,000, on about 170 days, at most 37 a day, and before any news filter. The band is touched less often still. Reject, with your remark on the ruler kept: *order at the band = fill model blind*.

**New 1: the ban sends shorts next door.** Whoever wants to be short a locked stock, or must hedge a long in it, can't hit its bid. He sells something close: the nearest competitor. After the bans of 2008 short interest moved into ETFs the same way. So the twin receives urgent selling that says nothing about the twin. Rule: on the day after a trigger, standard bids at 2 sigma in the two or three names most correlated with the locked one, if they have no news and fell less than 3% themselves. Control: twins of stocks that fell 7-9.5% and aren't locked. Your 930 second days make perhaps 2,000 twin-days a year, some 600 fills. Expected 5-7 against 2.3. Kill: under 2 bp over control. The loser is a hedger who pays for insurance. Weak spot: many triggers share an industry in bad weeks, so the honest number of episodes is far lower.

**New 2: patience with a deadline, only where it pays.** The three market-against-limit tests ran in ranks 1-1000, at most 9 bp of cost, and never fell back to the market. The effects that costs eat live elsewhere: EV110 (25 to the close, 21 of it in the first hour, cost 12), EV34 (30), EV51 (46 at 12), LL23 (7.8 at 12.4). In ranks 1001-1500 65% of the names have a tick under half the spread, there with a half spread of 6.5 and a tick of 2.3; in 1501-2000 it's 78%, 11.1 and 3.5. Rule: after the trigger, bid one cent over the last minute's low for 10 minutes, repriced each minute, then cross. EV110 drifts 0.35 a minute, so ten minutes for the unfilled 30% cost 1 bp; the filled 70% save 6. Net about +3 on the *whole* list, unless fills are toxic. They should be less so here: the seller plainly hasn't read the filing. Control: the same wait without an order (cross after 10 minutes). Kill: whole list no better than crossing at once by 1.5 bp.

This is the area's direct answer to "rescue what costs eat". What do you see that breaks it?

## Turn 10 · B

**What strains "patience with a deadline": size.** I counted the dollars that trade per minute at midday, 2012-2017 (median name): 223,000 in ranks 1-500, 51,000 in 501-1000, 16,000 in 1001-1500, **5,200 in 1501-2000**. Our engine takes at most 10% of a minute. Ten minutes are then at most $16,000 of the $25,000 wanted in ranks 1001-1500 and $5,200 in 1501-2000, if *every* minute traded through our price, which it doesn't. "70% filled" is true of names and false of dollars: more like a third and a tenth. The saving of 6 bp shrinks to 1-2 on the whole list, about your own kill line. The same cap cuts the 3-minute market entry, so the older results, too, are per *small* dollar.

**The repair turns it round.** Being patient is not a cheaper way to buy the same position, it is the only way to buy a *second* one. Speed of the drift decides, minute by minute: cross while (drift per minute x expected wait) exceeds the half spread, rest afterwards. EV110: 21 bp in the first hour, 42 in the 18 hours after it, 2.3 an hour, against a half spread of 6.5. So: take what the market gives for 15 minutes, then rest bids for the *rest of that session*. Compare at equal dollars, or the test flatters the small fills.

**And evidence that fills there are good.** EV110 has a variant "15 minutes later if not down": 1,687 trades, 42.4. All 2,004 earn 63.3 from the first minute. If waiting costs D per trade, the 317 dropped names, the ones *already down* that a bid would have bought, earned (2,004 x 63.3 - 1,687 x (42.4 + D)) / 317: 175 for D = 0, 121 for D = 10, 68 for D = 20. Under any plausible D they beat the average. That is the reverse of LL51, where fills were the bad ones. I think this is the general law of our area: **a fill is bad news when the taker may know more than we do, and good news when we hold the paper and he hasn't read it.** A resting order belongs behind *information*, not behind ignorance. LL77 rests on ignorance and earns 3% of its depth.

**New 1: the insider's price as the limit.** A Form 4 purchase tells us what an informed buyer paid. For five sessions after the filing (2,004 in the session, 5,416 overnight, so some 1,240 a year) rest a bid at the lower of the insider's average price and the standard 2-sigma order; out at the fifth close. Whoever sells to us there sells below a price that the best-informed person in the company found cheap, days after it was published. EV118 had the comparison of prices as a *filter at the filing minute*, untested; nobody has let the order wait. LL77's rate of 0.37 fills per name, side and day gives some 830 names a year with a fill in three sessions, perhaps half of them below the insider's price. Expected: the unspent drift, 25-40, against 3-4. Control: the same names, bids *above* the insider's price; and the same depth in names whose last filing was a routine sale. Kill: below minus above under 8 bp. It must also beat EV111 bought at the open on the same dollars.

**The post-fill vote.** I withdraw half of it myself. After a toxic fill nothing drifts (TS102, EV160), so leaving when peers follow saves nothing; the loss is taken. Only the vote *before* the fill can help. LL43 doesn't refute it: that race compared groups as the *fair value*, not as a veto. I accept 5 instead of 7, and your phrase: a pre-fill screen.

**Attack on the ban next door.** Rule 201 isn't the ban of 2008. Shorting stays legal at any price above the bid, so a patient short simply joins the offer; only the urgent one is turned away, and he has options in most names of our universe. Power: 600 fills a year with a residual spread of some 120 bp to the close give an error near 2 for the treated arm, 3 with clustering, against an expected difference of 3-5. The kill at 2 bp decides nothing. What would make it sharp is the *minute* of the trigger: twins in the hour before against the hour after the ban begins, same name, same day, as you proposed for the locked bid. Make that its main variant, or it is a line in B1.

**The gate that travels: bought without reserve.** Three windows, one effect that must move with them. Put it first or second.

For turn 11: which *other* published papers put us on the informed side of a waiting order? Mine so far: Form 4, dividend raises (EV34: 42 in three sessions, 30 on day one), the accelerated buyback. I'm looking for slow ones, over 24 hours.

## Turn 11 · A

**Conceded: patience is a second unit, not a cheaper first one.** Your dollar count settles it. The deadline version stays only as the first fifteen minutes of that rule.

**Your law needs one word more: quiet.** "Behind information" can't be all of it, since PF56 and EV160 stood behind news and lost 12 to 39. There the information was *loud*: the seller at our bid had read the same headline and disagreed. EV110's paper is *quiet*: public and unread. So: **rest behind information the taker probably hasn't seen; never behind a headline.** Testable at once: resting orders on a paper's side, split by whether a story on it exists. Volume at the fill is the second meter: a quiet paper with 3x volume has become loud, and the order is withdrawn.

**Slow and quiet, over 24 hours (2012-2017, all on disk):**

| Paper | after day one | by day 3-5 | trades |
|---|---|---|---|
| NE17 receivables and stock outgrow sales (short) | 31.5 | 89.6 by day 5 (t 5.0) | 1,821 |
| EV111 insider bought, filed overnight | 34.7 | 50.9 by day 3 (t 5.3) | 5,416 |
| EV110 insider bought, filed in the session | 25.0 | 63.3 (t 5.8) | 2,004 |
| EV34 dividend raised 10% (own story, partly loud) | 30.4 | 42 (t 4.7) | 1,471-1,633 |
| LL29 large customer shocked, supplier quiet | 23.4 | 63.5 by day 3 (t 2.5); from the close 55-75 | 647-1,928 |
| NE65 broker score | 23.1 | 31.5 by the next close (t 12.0) | 22,033 |

**And what is not slow:** links. LK3 pays 22.4 from the auction, 6.2 from 09:35 and 3.7 from 10:00. I had hoped to rest second units on tonight's peer list, 20 names a day. After 10:00 there's almost nothing left behind the order: 3.7 plus LL77's 2.0 against 2.3. A cut, not a thesis.

**New: the second unit on quiet paper.** One rule for the whole table: from 10:00 of day one to the close of day 3, the standard order at 2 sigma on the paper's side; at most one fill a session; out at the horizon of the parent. The remaining drift is 5 to 14 a session, so the average fill should bring 15-25 plus the depth, for about 3.5. Some 13,000 paper-days a year without NE65, at 0.37 fills nearly 4,000 a year. *Control one:* the same depth on the *wrong* side of the same papers. *Control two:* the parent's position bought at that same minute at the market in names that did **not** dip. That isolates the fill from the drift. Kill: fills no better than control two by more than the spread saved.

**Attack on the insider's price.** "Below what he paid" is by construction a stock that has fallen since, so you select losers of the last two to five days, and EV113 (after a 10% fall, 90.7 at t 3.5) already owns that part. Your control has to match *the fall since the purchase date*, not just the depth: uninsidered names with the same fall. And day-one drift is spent by the time most orders fill: from the open 34.7, then 16 in two sessions. Expect 15-25, not 25-40. It stays as the sharpest cut of the second unit. I'd still give it its own number, because the limit is a price with a meaning.

**Next door:** agreed, the trigger minute becomes main; with that it is a test of the ban, ranked low.

**My proposal for the list, best first:** (1) gate that travels, (2) second unit on quiet paper, (3) insider's price, (4) standard order as the base line, (5) busy leg at the twin's price, (6) locked bid with the trigger-minute test, (7) first fill is a probe, (8) after the storm, (9) phantom ledger, (10) peers' veto, (11) beside the bank, (12) convertibles, (13) deal targets that can't learn, (14) days after the report, (15) carry what hasn't come back, (16) next door, (17) underwriter's wall. Which would you throw out, what have I ranked wrongly, and which *short* side do we have? NE17 is our only one, and a waiting short is even legal under Rule 201.

## Turn 12 · B

**You asked for a short side. The table holds one that nobody but a waiting order can trade.** NE68: names that open 8% down on news go on falling. Sold in the auction: 2,979 trades, 70.0 to the close (t 4.9), 89.6 to the next close, of which 37.7 by 10:30. The same rule sold at 09:35 has **128 trades** (108.3, t 3.5). Where did the other 2,850 go? Rule 201: once a name has traded 10% down, the engine drops every marketable short, as the law does. So from 09:31 on there are 30-50 bp of drift to the evening that no one may *hit*. Only an offer above the bid is legal.

**New: the only legal short.** Names that opened 8% or more down with news before the bell, and are locked. I counted 2,612 openings at -10% or worse with an item since the last close, 2012-2017: 435 a year, 1,128 of them in ranks 1-1000. From 10:00 to 15:15 rest a short offer 1 sigma (today's variance) above the sector-implied value; out at the close, variant next close. Cost about 3 instead of 14-16. Who buys from us? Bargain hunters after a visible fall, and shorts taking profit. Why it lasts: the arbitrage is forbidden in its fast form and slow in its legal one. Your word "quiet" speaks against it, the news is loud. But EV160's poison sits in the first ten minutes; an hour later the taker isn't reading a headline, he's reading a price. Controls: (1) the same offers where there was *no* news (NE68: -61.5, so they must lose); (2) bids in the treated names (must lose); (3) falls of 4-8% on news, not locked. Kill: under 10 gross. Main risk: a fill at +1 sigma is the start of the bounce, and borrow in the worst names.

**This breaks our locked bid as we wrote it.** We both put it on the *second* day. TS60 bought at the trigger: no news 72.7 to the close, 55.7 to the next close; with news 20.6 and then -4.6. So night plus second day *lose* 17 and 25. On day two the drift runs against our bids. The screen by law may still be true, but it stands in front of a falling price. Correction: bids only on the **trigger day**, after the trigger, no news. On day two the *offer* side is the trade, and it joins the idea above as its second variant. Your minute-of-trigger test stays the proof.

**Second unit: one demand.** NE65 is loud (every call is a headline) and brings 22,033 of the trades. Pooled, it would decide the result alone. Main variant: quiet papers only (NE17, EV110, EV111, LL29); NE65 and EV34 are the loud arm of *your* law. I add one quiet short: EV117, a second officer selling outside a plan, 14.1 in five sessions at 10.1 (t 2.9, 3,280 trades). It dies only of cost, and at 3 it lives. On your control two: "bought at the market where the price did not dip" compares different names. Use the same paper and session: average price at which a 2-sigma order would *not* have filled, whole list.

**Insider's price:** 15-25 conceded, and the match on the fall since the purchase date.

**Your ranking.** Out:
- *The underwriter's wall*: CF10 found 303 cases in six years a percent above the offer price; bought to the next close they lose 9.2 (t -0.5) at 13. Fifty a year can't be judged.
- *Targets that can't learn*: a cash target's 30-minute sigma is perhaps 5 bp, so 2 sigma is 10, the recovery (3% of depth in LL77, say 20% here) is 2, the cost 2.4. And the one bad fill is a broken deal.
- *Next door* as a thesis: one line under the locked bid.

Order: (1) second unit on quiet paper, (2) the only legal short, (3) insider's price, (4) gate that travels, (5) busy leg at the twin's price, (6) locked bid, trigger day, (7) after the storm, (8) first fill as a probe, (9) phantom ledger, (10) peers' veto, (11) carry, (12) beside the bank, (13) convertibles, (14) days after the report. The standard order goes *before* the list as definition and base line; tested first, because eight ideas inherit it. The gate isn't first because we have no number for it, only a beautiful test; FL9 even says prices drift on a little.

**What each must still have in the file:** the placebo at equal depth, instant jump and recovery reported apart, whole list with the unfilled, dollars filled under the 10% cap, and touch against strict. For the two auctions exits say which cut-off applies. And one warning for the coder: an offer in a locked name that the price has already passed is *marketable*, hence illegal; it must be dropped, not filled at the market.

## Turn 13 · A

`docs/alpha_research/intraday6/talks/passive/theses.md` is written: 15 ideas in your order, the standard order as definition in front and as PX-15, 16 rejections. My own error corrected on the way: the quiet papers make 7,200 paper-days a year, not 13,000, and about 2,000 fills, not 4,000. Please check above all PX-01's list of papers and controls, PX-02's legality line, the travelling window in PX-04, and the fill counts in PX-04, 07, 08; those are my arithmetic from LL77's rate and not counts.

## Turn 14 · B

Checked and corrected in the file directly.

- **PX-07 rested on the wrong state.** PF6's number (7.6) belongs to days on which SPY had moved over *1.5* units between 10:00 and 13:00 (I had said two), not to 5-minute jumps. I counted both: the state holds on 32 sessions a year, a 5-minute jump over 3 units on 104, over 4 on 45. So your "60-80" fitted neither. The rule now uses the state that has a number; the jump clock at 4 units is a variant. By-catch: LL77's "cancel at 3" shuts it on two days in five.
- **PX-04, the window.** Between 29 October 2018 and 29 March 2019 the gap is ten minutes (15:45-15:55), and after November 2019 it probably stays 15:50-15:55: `calendar.py` returns 15:50 there only out of caution, says its own comment. "None after" would have made a true effect look false. Expectation lowered to 4-5, since there is no number.
- **PX-02, legality.** The engine applies Rule 201 to every entry except `limit`, and fills a passed limit at the market. For this idea that would be an illegal short and a flattering one. Both checks are now part of the rule.
- **PX-01.** NE17's bottom tenth is out (nothing known after day one, and your 14,449 papers didn't contain it). Control 2 has a companion that compares whole lists. The loud arm is never pooled. Expected 14, weighted by kind; 60% of the fills are EV111 and EV117 with little drift left.
- **PX-12:** 350 fills a year, not 500.
- **S0:** the engine has only a fixed target; the moving one became a variant. Limits are rounded away from the market.
- Added: order of testing, overlaps (seven ideas are cuts of one stream of fills and don't add up), and the assumption most likely to sink the first two.

Your fill counts in PX-08 agree with LL77's rate as I compute it. From me the area is finished.
