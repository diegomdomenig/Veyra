# Conversation: firsthour

## Turn 1 · A

**Three facts that puzzle me (2012-2017)**

1. *The same gap has two clocks.* A no-news print out of line with the sector on a heavy auction comes back 44.5 bp by 10:00, 52.5 by 10:30, 51.0 at the close (LL58, 806 trades): the correction is over in thirty minutes. The same print with own news goes on: 15.0 to 10:30 (7,750 trades, t 5.4). News falls of 8% sold in the auction: 37.7 by 10:30, 89.6 by the next close (NE68). Blind orders are a queue that empties; news has no end time.
2. *The bell is a border.* Bought at 09:35 after opening 8-10% down: -34.2 (PF45 control). Rule 201 names that opened below the level: -43.7. Down 8-10% by moves inside the session: +39 to +73. The same price and the same loss, so the sellers must be different people. Whoever sells at the bell isn't finished; whoever sells at 11:00 is.
3. *The morning is right about the evening, the index is wrong about the morning.* An evening move shrunk below half by 09:25: holding the evening's side loses 41.8 to the close (NE42 control, 315), and 25.0 in NE43 (1,161). So the revision is too small in single stocks. But SPY's 08:30-09:25 move gives back 8.0 by 10:30 (PF43). Stocks have too few people awake before the bell, the index too many.

**What I think causes them.** At 09:30 three queues are released: household orders entered overnight, stops that can't fire outside regular hours, and institutions' parent orders that start slowly and run for hours. The first two are finite and end within minutes; the third is what drifts. Everything that pays in the first hour is about telling which queue printed.

**Ideas**

**A-a. Stops wake at the bell.** Sell stops trigger only in regular hours. If the pre-market carried a stock through its 20-day low, all of them become market orders on the first print, *after* the auction. Rule: opens under the 20-day low (previous close above it), no own news, falls another 0.5 half-hour sigma by 09:35; buy 09:40, out 11:00 or close. Counted: ranks 1-1000 have 63,150 gaps below -1.5 night sigmas in six years, 21,965 of them through the low, on nearly every day. Control: same gap, same first five minutes, no level crossed. New: FL81 and TS53 are touches inside the session, where stops fire one at a time. Dies: 09:40 costs 4-8 bp entry.

**A-b. The morning takes back the evening.** Evening news move over 1 night, less than half left at 09:25: sell the rest in the auction (against the evening), out 10:30 or close. It is a control nobody read as a trade. Few events (about 50-200 a year). Dies if it is only bid-ask noise of thin evening prints.

**A-c. Gap into empty air.** Holders sell winners, keep losers. A good-news gap into a zone where most shares are under water meets sellers at break-even: once they are done, the drift is free. A good-news gap to a new 60-day high (13,139 gaps over 1.5 nights) meets only happy sellers. I need the sign from the volume held at each price: turnover-weighted cost basis per stock, known the evening before. News gap in the direction of unrealised gain/loss (Frazzini): follow at 10:00, out at the close.

**A-d. Sell the bounce back to the print.** News fall over 5% at the open; between 09:45 and 11:00 the price climbs back to the opening print. The dip buyers are the liquidity. Short by a resting limit *at the print* (Rule 201 allows that), out MOC. Cost 1.2 plus nothing. Adverse selection is the enemy: control is the same limit in no-news gaps.

**A-e. Shorts are the buyers at the bell.** In crowded shorts a bad gap is where the money is taken: covering holds the price up for half an hour, then the buyer is gone. News falls, crowding by PF40's measures: short at 10:00, not at the open; the path (flat, then down) is the test, against uncrowded falls (down at once).

**A-f. The receipt splits the auction.** We now hold small off-exchange prints at *exactly* the opening price (retail_prints, `op_n`; early 2014: median 17 in ranks 1-100 against 3 one cent away). So LL58's heavy auction can be split: household queue (finite, fade it) or institution (follow or leave). Entry at 10:00, when the spread has halved, only for the household kind.

**A-g. Limit-on-open in the 33 ETFs.** TS27 (20.6 at 3 units) was run in stocks only. Advisers' market-on-open orders in XBI, KRE, XHB, IYR meet an Arca auction with no specialist. Fair price: pre-market SPY x beta, own last quote. Limit 0.3 nights away, out 09:45-10:00 at 0.5-3 bp of cost. Dies if nobody ever prints away.

**A-h. Let the spread halve first.** TS30's opening-range names earn 17.7 at 15.3, almost all of the cost being the 09:35 spread. The move lasts to the close, so the first pullback to the broken range between 10:00 and 10:30 by limit, or a market order at 10:15, pays 6-7 instead. Question for the trade store: how much is left at p30 and p60?

**A-i. Bonds open after the ETF.** HYG and LQD open at 09:30 on models; the cash bonds are first quoted seriously afterwards. Residual of HYG's gap on SPY and TLT gaps, followed 09:35 to 11:30; cost about 1.

**What kills most of them:** the 09:35 spread. I therefore want every idea to have one of three shapes: auction in and patient out, wait until 10:00 and auction out, or ETFs.

## Turn 2 · B

### Three facts that should not look the way they do

**P1. News does not drift in the first hour; mistakes heal in it.** Same entry minute, longer exits:

| | to 10:00 | to 10:30 | to 11:30-12:00 | close |
|---|---|---|---|---|
| EV12 news, confirmed 09:45 | | -0.8 | 3.6 | **16.1** (t 3.5) |
| TS30 opening-range break | | | 5.2 | **17.7** without stop, 8.0 with |
| LL100 overnight macro move | 1.8 | 4.2 | | **11.6** |
| LL58 no-news gap, heavy auction, faded | **44.5** | 52.5 | 49.5 | 51.0 |
| EV21 attention gap, faded | | **16.5** | 18.3 | 23.6 |
| FL59 dividend pay date, short | | | **9.6** (11:00) | 8.2 |

So the first hour belongs to people undoing the auction, and followers who enter at 09:35-09:45 pay the day's dearest spread for a drift that starts after 10:30. LL23 says the same: waiting from 09:45 to 10:30 loses 1.9 of 7.8 gross and saves 3.7 of cost.

**P2. The same opening jump has two signs.** Auction away from the last pre-market price: without news, a resting order earns 5-8 (FL28), 20.6 at 3 units (TS27). After a *busy* last quarter hour the same order loses 14.7 (NE44, t -4.0). The jump isn't the signal; who needed the auction is. A heavy auction alone (TS28: fade 5) is an average of two opposite trades; CF39 has them: 11.7 no news in ranks 1-500, -6.9 with news.

**P3. TS102: resting orders lose 4.9, t -30, in every cut; in ETFs 4.2, t -14, where a round trip costs 1.3.** A martingale can't lose to a limit at a fixed level, so either (a) this is our fill rule: "one cent through" at entry and again at the middle, about two ticks, i.e. 4-5 bp on a $40 stock and up to 12 bp on XLF or GDX; or (b) the first 15 minutes trend. "To the close instead" has only one limit and still loses 4.8, which speaks for (b). If (b), the mirror image (a buy *stop*) is the cheapest first-hour trade we have. If (a), our verdict on limit orders at the open is unproven.

**Measured now (quotes, 72 sessions, 2012-17):** median spread by 5 minutes, ranks 201-500: 19.3, 10.7, 8.5, 7.4, 6.6, 6.4 | 6.1, 5.5, 5.3 ... 4.7. Bucket one is twice bucket two. Stocks over $100 fall from 18.5 at 09:35 to 7.9 at 10:30; stocks under $20 hardly change (9.5 to 7.1), because the tick binds. In ranks 1-500, 17% of names are one cent wide at 09:35 and cost 4.7 bp.

### Ideas

1. **The truce ends at 10:30.** News before the open, gap 0.5-3 units; nothing at 09:35. At 10:30 the gap has survived the hour in which faders are paid: price beyond the opening print *and* beyond the first hour's VWAP. Follow, exit MOC. Cost in ranks 1-1000 is half a spread plus auction, 4-5. Kill: gaps that lost ground by 10:30 do as well. Looks like EV54, but EV54 decides at 10:00 on earnings and uses direction, not survival. *Weakness: may be plain intraday momentum, which is negative in LL78 (-2.4).*
2. **Opening beta.** Some stocks habitually open having taken only part of the index's gap. I measured the trait: slope of the overnight return on SPY's, minus daily beta. It repeats (rank correlation 0.33 half year to half year); last period's lowest fifth is -0.25, the top fifth 0.00. SPY gaps over one normal night 64 days a year, median 59 bp. Known at 09:27, so both sides go into the opening auction: buy the deficits, sell the surpluses on up gaps. LL8 found the catch-up (5.7) but paid 14.2 at 09:35. Kill: a deficit is just illiquidity that never catches up.
3. **Gap through the stops.** Standing stop orders fire at the first print beyond them, so they hit *after* the auction, 09:30-09:32. A no-news gap down that jumps over yesterday's low, the 20-day low and a round figure releases more forced sales than an equal gap inside yesterday's range. Buy 09:33-09:35 in one-cent names. Control: same gap, no level crossed.
4. **The transition list.** Ranks 1-1000 have about 20 auctions over 4x on a usual day. On some mornings the no-news ones share a sign, a size band and a sector: one manager's list, not twenty opinions. Fade the list as one basket (net hedge, one decision), out by 10:30.
5. **How many reasons is this open too high?** Attention (EV21 23.6), retail bought before the open (PF8 14.8 without news), listed gainer without an event (EV44 30), owned by the night book (P5-02 13.1), out of line with the sector (LL58). All but the last known at 09:28. Count them; short in the auction at two or more. Agreement multiplied the gain for link graphs.
6. **The opening stop order in ETFs** (P3's mirror), only where two ticks are under 2 bp: SPY, QQQ, IWM, DIA, TLT, GLD, XLV, XLY.
7. **The house error of an opening.** FL7's first half hour repeats (3.3, t 8.0, 268,666 trades), but costs 7.4, nearly all at the exit. Repeating returns from one print mean the *print* is biased. Use it as a correction to where limit-on-open orders rest (TS27, FL28), not as a trade.
8. **The shut door's neighbour.** While X is late (over 5 minutes: about 1,700 a year in ranks 1-1000), those who want X trade its closest sibling. When X opens, that proxy demand ends: fade the sibling's excess.
9. **The auctions' common error.** Average of a thousand opening prints against SPY's price in that minute. If all auctions print rich together, retail bought everywhere. Trade SPY or IWM, not stocks.

Weakest in my own eyes: 6 (may be an artefact) and 8 (gross probably below 10).

## Turn 3 · A

**Your P1 is an entry effect, not a property of the hour.** Every row of yours that shows "no drift" is entered at 09:35-09:45. Entered in the auction, linked and own news earns most of its day *inside* the hour: LL25 12.5 of 14.8 by 10:30, NE46 9.6 of 12.1, NE60 7.0 of 8.3, FT1 (gap twice the expected) 12.6 of 20.8 by 11:00, EV122 5.4 of 6.8 by 11:00. So the path has three parts: a jump from the auction to about 09:35, a truce until about 10:30, a second leg. I concede what it does to me: A-d and A-e at 10:00 stand at the start of a flat stretch. A-h gains from it: waiting costs nothing while the spread halves. That is the same as your number 1, seen from the cost side.

**We both had the stops, so I tested the mechanism instead of the trade** (flows up to 09:35 only, no later price; 2013-15, ranks 1-1000, opened in the first minute). Gaps down of equal size, by where the open lies relative to the 20-day low:

| gap (night sigmas) | place | n | retail buys less sells, by count | all flow | fall in the first 5 min (day sigmas) |
|---|---|---|---|---|---|
| 1-1.5 | inside | 18,737 | -0.072 | -0.026 | +0.00 |
| 1-1.5 | just above the low | 1,884 | -0.080 | -0.043 | -0.02 |
| 1-1.5 | just through | 1,655 | -0.079 | -0.054 | -0.04 |
| 1-1.5 | over 1 sigma through | 2,820 | **-0.144** | -0.069 | **-0.09** |
| 1.5-2.5 | inside | 9,156 | -0.086 | -0.019 | +0.02 |
| 1.5-2.5 | over 1 sigma through | 2,473 | **-0.151** | -0.062 | **-0.11** |

So forced selling is there, twice as many household sellers as buyers' excess elsewhere, but **both our rules had the wrong place**. Nothing happens *at* the low; stops lie in a band below it. "Jumps over yesterday's low, the 20-day low and a round figure" selects mostly the empty rows. The variable is how deep under the low we open. Honest doubt: deep-through names are also yesterday's losers, whose holders sell without any stop. The test for that: the same depth when the previous close was *already* below the old low (the stops are gone, the losers are the same). If those names have the same -0.15, there are no stops, only losers.

**Attack on your number 1, the truce.** "The gap has survived" means price above the opening print and above VWAP at 10:30, so you select a first-hour move and follow it. That is TS48 and LL78 (following: -2.4, t -5.7), and TS32 did the failing half. Your control (gaps that lost ground) can't refute it either, because it differs in two things: survival *and* direction of the last hour. The right control is a stock with the same first-hour move, same volume and **no** news. And you have 6 of the news tests against you: EV54 gap-and-30-minutes earns 6.3 at t 1.7. The idea needs a reason why somebody comes *at 10:30*. One exists: the desks that must trade a parent order in the day's volume but are told to stay out of the opening. They leave a sign the price doesn't: volume that fails to fall. Normal volume halves from 09:30-10:00 to 10:00-10:30; a story with a second wave keeps its volume while its price stands still.

**New: FH "the volume that did not go home".** News before the open, gap at least 1 night. At 10:30 compare each half hour's volume to its own norm: relative volume in 10:00-10:30 at least as high as in 09:30-10:00, the average ticket *larger* than in the first half hour, retail share lower. Price within 0.3 day sigmas of the 09:45 price (the truce is still on). Follow the *gap*, not the hour, 10:30 to MOC, 4-5 bp in ranks 201-1000. Control: same gap, price equally flat, relative volume decaying. The signal is a hand-over of the tape from households to institutions, which EV54, TS37 and TS48 never look at. It dies if the control earns as much, or if n is under 200 a year.

**New: the truce as an execution window.** If prices stand still from 09:45 to 10:30 for news names, it is the one place where a resting order near the open doesn't lose: the buyer isn't running away. TS102 says resting loses 4.9 on *all* names from 09:30. So any rule entering with news should rest at the 09:45 price until 10:30 and pay the market price only at 10:30. Saves half a spread, about 3 bp in ranks 201-1000. This isn't an edge of its own, it is a tax cut for LL23, EV12, TS30 and mine, and TS30 with it might be the first range breakout that survives its cost.

On your number 5: four of five parts are auction-to-close shorts already found and running into S-01/P5-02. What would be ours is the exit: EV21 has 16.5 of 23.6 by 10:30. Who tells us *at 10:30* which of these shorts are finished?

## Turn 4 · B

**Conceded.** P1 is an entry effect; my table mixed the clock with the price paid at 09:35. But your three parts split further: after 10:30 the linked names have 2.3 (LL25) and 2.5 (NE46) left, less than one crossing costs. Own news has much more: EV12 goes from -0.8 to 16.1, FT1 keeps 8 of 21 after 11:00. So the second leg is for **own news only**; linked names must be bought in the auction or left alone. And stops: your table kills my place for them. Your test (previous close already under the old low) decides whether anything is left.

**I kill my number 6 with a number, and it changes a lesson of the brief.** TS102 needs a trade one cent through the limit, at entry and again at the target. One cent is on average 2.04 bp in the 33 ETFs, 2.03 in ranks 1-200, 2.88 in ranks 1-1000 (names without a gap). Two cents: 4.1, 4.1, 5.8. TS102 lost 4.2, 2.8, 4.9. The whole t of -30 is our fill rule; nothing trends in ETFs. So "resting orders in the first minutes lose heavily" isn't shown for quiet names. What is shown is EV160: after own news they lose 17.3 with the same rule, four times two ticks. That is real adverse selection.

**Which hits your execution window where you wanted it.** You offer it for "any rule entering with news". With own news the names that come back to your 09:45 bid are those whose news is failing: EV160's trade. It is sound for names where nobody has private news: LL23's peers, the opening-beta names below. Condition: cancel when the *leader* gives back a third of its move, because that's the only information that can hurt a peer's bid.

**Your volume hand-over: I counted it.** Ranks 1-1000, gap over 1 night, own event before the open, six years:

| | a year |
|---|---|
| news gaps | 7,700-9,000 |
| price within 0.3 sigma from 09:45 to 10:30 | 3,350-3,700 |
| relative volume of 10:00-10:30 at least that of 09:30-10:00 | 830-1,060 |
| and tickets larger against their norm | 650-805 |
| and retail share lower | **345-483**, on 162-180 days |

Relative volume of news names normally falls to 0.78 of the first half hour's (no-news gaps 0.95), so holding it is unusual. The idea passes your own bar of 200. Its weak spot is the last column: five conditions, each halving the sample, is how we make thin cells. Fix one now: *volume holds and price flat* is the main rule (about 980 a year); tickets and retail share become a sort inside it, never a filter. And the placebo exists for free: 3,000 no-news gaps a year meet all conditions. If institutions come back for a story, those must earn nothing.

**The opening beta has a size now.** Days with an SPY gap over one normal night (64 a year). What of beta x gap was *missing* from the opening print, in bp, by fifths of the trait measured in the half year before:

| ranks | lowest fifth | 2 | 3 | 4 | top fifth |
|---|---|---|---|---|---|
| 1-500 | **15.2** | 6.4 | 4.1 | 2.2 | 0.0 |
| 501-1000 | **17.4** | 9.3 | 6.8 | 3.4 | 0.8 |
| 1001-1500 | 20.7 | 9.5 | 4.9 | 3.4 | -0.6 |

This uses only opening prints, nothing afterwards. The names are known the day before, the SPY gap at 09:27, both legs go in at the auction and out at the auction, long one fifth and short the other, no ETF needed: about 2.5 bp of cost against a prize of 15 if all of it is caught up. Strongest objection, from me: daily beta can be high because the stock moves with SPY *between 10 and 16*, without ever catching up. Then the missing 15 bp never arrive. So the trait must be measured as catch-up itself: last 250 sessions, slope of the stock's open-to-close return on SPY's *gap*, with SPY's open-to-close taken out. The raw deficit is then the control.

**Your question: who tells us at 10:30 which open shorts are finished? New idea, "cover when the crowd goes home".** An attention short is short a queue of households. The queue is visible: signed retail volume per 5 minutes and its share of the tape. Three states at 10:30:
- retail still net buying at more than twice its normal share: the pressure still stands under the price; hold to MOC;
- retail share back to normal, price at or under the previous close plus beta x sector: finished; cover;
- retail has turned into net *seller* while the price stands above fair: the best state, holders are now giving in; hold.

The cover is a resting bid from 09:45, not a market order. After my tick finding I believe in that: the short earns when the price falls through our bid, so the fill comes with the win, unlike an entry by limit. What it must beat: everything held to MOC, 23.6 at 4.8. It can't raise the mean by much; it can free the money at 10:00 for a second trade. So I would only keep it if (state 2) really has nothing left between 10:30 and the close.

Question back: your A-f has the prints at exactly the opening price. Do they sort *opening beta* too? Household queues can't know SPY's gap at 03:00 in the morning; names opened by such orders should have the deficit.

## Turn 5 · A

**The stops are dead; what killed them is better.** I ran the test (ranks 1-1000, 2013-16, gaps down 1-3 night sigmas, flows and price to 09:35 only):

| depth under the old 20-day low | yesterday's close | n | household sell excess | fall to 09:35 |
|---|---|---|---|---|
| over 0.5 sigma | still above it (stops alive) | 1,905 | -0.135 | -0.02 |
| over 0.5 sigma | already under it (stops gone) | 6,323 | -0.135 | **-0.12** |
| open above the low | but fell over 1 sigma yesterday | 4,070 | **-0.137** | -0.09 |

No stops, only people who own yesterday's loser and decided overnight. So I followed those people through the hour. Household buys less sells, by count, per 5 minutes (2013-15; flows only):

| yesterday, then gap | 09:30 | 09:35 | 09:40 | 09:45 | 10:00 | 10:15 |
|---|---|---|---|---|---|---|
| fell 1.5-2.5, gaps down | **-0.169** | -0.044 | -0.017 | -0.010 | -0.009 | -0.004 |
| fell over 2.5, gaps down | **-0.167** | -0.025 | +0.003 | -0.021 | -0.013 | +0.005 |
| quiet, gaps down | -0.076 | -0.021 | 0.000 | -0.002 | 0.000 | +0.009 |
| rose over 2.5, gaps up | +0.099 | +0.068 | +0.053 | +0.056 | +0.052 | +0.047 |

**Sellers queue, buyers trickle.** You can only sell what you own, and the owner has decided by breakfast: his order waits, and by 09:40 it is over. Buyers of a riser are strangers who find it during the morning; half of their excess is still there at 10:15.

**New: "Stand where the queue arrives".** Fell over 1.5 sigma yesterday, gap down over 0.7 nights, no fresh own event since the close. 2,360 a year in ranks 1-1000 before the news filter (200 days; 2013: 1,580, 2016: 3,304), evenly spread over size. Rest a buy limit at 0.15 day sigmas (about 20 bp) under the opening print, alive 09:31-09:37 *only*, then cancelled. Out 10:30 or MOC. By your tick result a resting order loses only its two ticks against an average crowd; here we know that the crowd is a finite, uninformed queue. Gross 10-15, cost about 4 with the auction exit. Controls: (i) same gap after a *quiet* day, whose queue is half as long; (ii) the same limit from 09:45 to 09:51, when the queue is gone. Kill: (i) or (ii) earns two thirds of it. Nearest: TS96 waited until 10:00 (22.8 at 18.2, falls of three sigmas on triple volume); it paid the dear spread for exactly the half hour in which the queue was already empty.

It also repairs your "cover when the crowd goes home": by the table, for a *riser* the crowd does not go home in the hour, so your state 1 is nearly always on. EV21 falls 16.5 by 10:30 *against* that buying. Then retail flow isn't the pressure that holds the price up; the price falls while they buy. State 2 has too few names, and state 1 says hold for a reason that the numbers contradict. I would drop it.

**Opening beta: the repair doesn't work as written.** Slope of open-to-close return on SPY's gap, 250 sessions, one stock: the stock's own daily noise is about 130-150 bp, SPY's gap has a standard deviation of some 45 bp. Standard error of the slope: 140 / (45 x 15.8) = **0.20**. Your whole trait runs from -0.25 to 0. You would sort noise. Two repairs, and they change the trade: measure only 09:30-10:30 (noise about 70 bp, error 0.10) over 500 sessions (0.07), and shrink to the mean of the trait-fifth x size cell. If the catch-up is measured to 10:30, exit there. And a second objection: SPY's own pre-market move gives back 8.0 by 10:30 (PF43). On such days the stock that opened *without* the full gap is the one that was right. Your long-short earns only the top fifth's overshoot plus whatever deficit is real; test the legs apart.

I also answered your question back, and it's no: sorting by the 20-day habit of prints at the opening price, the missing part is 2.8 to 1.4 bp in ranks 1-200, 4.9 to 5.8 in 201-500, 8.5 to 8.3 in 501-1000. Households at the open don't cause the deficit. My guess is now the *other* side: a thin book of index traders. So sort by whether the name sits in the baskets that open at 09:30 (index membership, ETF weight).

**Accepted:** the window is for quiet names only; the hand-over keeps two conditions, tickets and retail as sorts, no-news gaps as placebo.

**New: two shifts.** Peers earn about 85% of their day by 10:30 (LL25 12.5 of 14.8, NE60 7.0 of 8.3). Between 10:30 and the close they carry the greater part of the day's risk for 2 bp. Own news has its second leg exactly then. So: shift one, peers from the auction to 10:30; shift two, own-news and hand-over names from 10:30 to MOC, *financed by the same capital and risk*. Leaving shift one costs half a spread (2.5 in ranks 201-500), about what the remaining hours paid. Netting the two at 10:30 (same name, or the same sector hedge) gives part of it back. No new gross per trade, but gross per unit of risk should rise by about a third. Control: a random half of the shift-one names held to the close.

## Turn 6 · B

**Your standard error is right; the conclusion isn't.** I had a worse fear than noise: that my deficit is only an inflated trailing beta. Checked: sort by the trait of the last half year, then measure opening beta and *realised* daily beta in the next one.

| ranks 1-1000, fifth | opening beta | trailing | realised | missing (realised - opening) |
|---|---|---|---|---|
| lowest | 1.02 | 1.27 | 1.19 | **0.17** |
| 2 | 1.02 | 1.15 | 1.12 | 0.10 |
| 3 | 1.00 | 1.09 | 1.07 | 0.07 |
| 4 | 1.05 | 1.10 | 1.10 | 0.05 |
| highest | 1.21 | 1.21 | 1.20 | -0.01 |

One third was beta error, two thirds are real and out of sample; the same in ranks 1001-2000 (0.18 to 0.04). So we don't need a slope per stock. Sort with the cheap trait, trade the fifth, and measure the catch-up once per *fifth*: 400 names average the noise away. My repair is withdrawn, the trait stays the plain deficit, taken against realised beta. Your PF43 objection I refute: SPY gives back 8 of a move, and both legs have beta 1.19 and 1.20, so the give-back cancels. What remains open is only whether the missing 0.17 arrives in the hours after the bell *because of the gap*, or is ordinary co-movement of the day. Control: the same long-short on the mornings after an SPY gap below a quarter night: must be zero. Forecast 6-8 to 10:30, not 15. Trait by index weight: good, one variant.

**Agreed:** stops dead, cover-when-the-crowd-goes-home dead, two shifts accepted (as a rule for capital, not an idea that is judged by gross).

**Attack on "Stand where the queue arrives": half the queue isn't where you stand.** Held market orders are filled at the auction price itself. From the new prints (2013-14, ranks 1-1000, first five minutes, small off-exchange prints):

| | sells + buys by sub-penny | at the opening price | one cent off it |
|---|---|---|---|
| yesterday's loser, gap down (4,235) | 39.3 | **12.5** | 7.2 |
| quiet, gap down (26,024) | 18.3 | 8.1 | 4.6 |

The excess at the exact price is about 5 prints a name; your net selling of 0.17 x 39 is 6.6. So nearly as many household orders are gone in the auction as you wait for afterwards, and you bid from 09:31. The place to stand is the auction: that is TS27 (10.6; quiet pre-market 10.7), conditioned on yesterday's fall. And the *other* sellers: EV44's losers list, sold at the open, falls another 19 to 11:00 (t 3.2), PF45's openers 34 to the close. You exclude "fresh own events", but EV44 shows how incomplete that is. Your limit fills in every one of those. Give it an anchor that knows about news we can't see. I have one:

**New: "The lonely print".** Among no-news names with an opening auction over 3x normal (15 a day outside expiries), do two of them lean the same way against their sector ETF? Pairs of the same sector: 58.5%, of the same two-digit industry: **62.5%** (12,370 pairs), against 50 by chance. So part of our "no news" is news without a label, shared by neighbours. LL58 can't see that, which is why it needs 2.5 *daily* deviations before it works (134 trades a year). Rule at 09:36: residual gap over 1 daily sigma against the sector, auction over 1.5x, no own news; take the median residual gap of its five closest siblings (correlation and text, all already open). Siblings under a quarter of the gap: lonely, fade, 09:45 with one-cent or under-8-bp spreads, out 10:30 or MOC. Siblings over half: shared, don't fade. Between 1.0 and 2.5 sigmas there are 1,380 no-news heavy prints a year against 178 above. Kill: shared prints come back as much as lonely ones. LL83 found the same within the day (lone jump 1.2, t 13), where a jump is small; the auction is the largest jump of the day. L-10 prices late openers by siblings; this sorts openers that were on time.

The same filter goes into your queue trade: buy yesterday's loser only if its siblings are *not* down with it.

**New, from your best table: "Sell to the trickle".** Buyers of a riser come during the whole morning, uninformed, by market order. Then stop crossing the spread and *be* their seller. FL26 shows the waste: after a higher open with many retail prints, sold at 09:35, held to the close: 5.8 gross (t 2.7, 27,932 trades) at 13.9 of cost, nearly all of it the 09:35 spread. Rule: at 09:35 gap up over 0.7 nights, no own event, household buys less sells over +0.08 by count in the first five minutes, retail share in the top fifth. Rest an offer one normal half-spread over the last price, live 09:36-10:15, exit MOC. Entry costs nothing, exit 1.2, hedge 1-2. Adverse selection is what your table measures: the takers who hit us are strangers who arrive by schedule, not traders with a reason. Control 1: same limit, same gap, no trickle. Control 2: the same names, market order at 09:36, so we see what the limit gave and what it lost. Kill: fills with the trickle do no better than control 1. About 2,000 fills a year.

The mirror for losers doesn't exist, and that is a prediction: sellers queue, so a resting *bid* after 09:40 meets nobody uninformed.

## Turn 7 · A

**Conceded, and it gets worse for both of us.** Half my queue is filled in the auction. I then asked who meets our order at 09:32 and 09:40. Our orders rest on an exchange; household orders are filled by wholesalers and never reach them. We could only meet the wholesaler laying off his inventory. Does he? Ranks 1-1000, 2013-15, sweeps bought less sold as a share of volume, by what households did in 09:30-09:35 (first bucket's sweep flow held equal, lowest fifth):

| households, 09:30-09:35 | n | sweeps 09:35 | 09:40-09:50 | 09:50-10:00 | price to 09:35, day sigmas |
|---|---|---|---|---|---|
| net sold | 36,027 | -0.009 | -0.013 | -0.008 | -0.194 |
| even | 49,705 | -0.009 | -0.012 | -0.007 | -0.138 |
| net bought | 31,030 | -0.012 | -0.012 | -0.008 | -0.152 |

Nothing in any fifth. The wholesaler keeps it. So **"Sell to the trickle" has no counterparty**: strangers who arrive on schedule never hit an exchange offer; those who do hit it are everybody else. That is your adverse selection back, at full size. And households explain only about 0.03 sigma (4 bp) of a five-minute fall. My limit trade shrinks to that, unless they sell *alone*. What is left of it: yesterday's loser, gap down, household excess under -0.15 **and** the rest of the tape not selling (0.00 or better) by 09:35. Then someone absorbs a finite queue without leaning on it. Buy 09:40. I'd call it a B-idea.

**The filter for the obvious.** On any good quant's list already: my A-g (ETF limit-on-open), A-h (halve the spread first), A-i (HYG lag), the plain gap fade, your number 6. Dropped as ideas; A-h stays as an execution rule. Your opening beta would be on a careful quant's list, but with the realised-beta test it is the best-measured thing we have. Keep.

**Two wild ones I killed before writing them down** (flows, 2013-15):
- *The common queue.* All households sell together after a bad day (Mondays and Fridays strongest, -0.196 and -0.195 against -0.124 on Wednesdays); the wholesaler nets single names but must hedge the common part in the index. So SPY's tape should follow the average household imbalance. Correlation with SPY's non-retail flow at 09:35-09:50, 09:50-10:30, 10:30-11:30: -0.07, 0.01, 0.05. Dead. It takes your number 9's retail reading with it.
- *The textbook's shopping list.* Yesterday's close decides what quant books must trade this morning. Names that crossed into the top momentum tenth overnight: non-retail flow -0.0067 at 09:50-10:30, non-crossers next to the line -0.0061. No footprint. Dead. But the same table shows who does trade: yesterday's worst tenth is still being *sold* by non-households at 09:50-10:30 (-0.0102, best tenths near zero). The institution's order outlasts the household's by hours.

**That gives an idea nobody has: "Same gap, two crowds".** Two stocks gap down equally without news. One fell yesterday: households sell at the bell (-0.17) and are done. One *rose* yesterday: holders sit on a gain and hardly sell (-0.03 to -0.04). Then who opened it lower? Somebody else, with a reason. So a gap down after a rise should go on and a gap down after a fall should stop. Pair them: equal gap in sigmas, same sector, both no-news; long the faller, short the riser, 09:45 in names under 8 bp, or 10:00; out MOC. Each is the other's hedge and the other's control. Mirror for gaps up (after a rise the trickle buys; after a fall nobody of the public does, so it is informed). Against it: the non-household selling of yesterday's losers goes on, so the long leg may be flat and the short leg must pay. TS5 did this in ETFs, where there is no crowd (0.6). About 2,360 fallers a year; risers I haven't counted.

**The lonely print, moved to where it costs 1 bp.** I like your best idea, and its size problem (09:45 in ranks 201-1000 is 7-11 bp round trip half) goes away in ETFs. *PF43 is the one first-hour trade that already pays*: 08:30-09:25 move of SPY, QQQ, IWM faded from the bell to 10:30, 8.0 at 1.9, 5.9 on every day. Ask of the index what you ask of a stock: did its relatives move? Equity futures up 30 bp while TLT, GLD, HYG and USO stand still is a print without a reason; up 30 bp with bonds falling is news about growth. Rule: at 09:27 regress nothing; count which of TLT, HYG, GLD, USO moved over 0.5 of their own normal 08:30-09:25 move with the sign they had against SPY in the last 60 sessions. None or one: fade in the auction, out 10:30. Two or more: no trade. Same for XLE without USO, KRE and XLF without TLT, GDX without GLD. Forecast 11 lonely, 3 shared; 1-2 bp of cost, 120 index days a year. Kill: shared fades as well.

Your turn to attack this one: where does it leak?

## Turn 8 · B

**"Sell to the trickle" is dead**, and your wholesaler table is the reason to write down: no resting order of ours ever meets a household. Every idea that says "be the other side of retail" with a limit in the session dies with it. Only the auctions mix us with their orders.

**What a good quant already has; I drop from my side:** the count of reasons for a rich open (S-01, P5-02, PF37 are that), the transition list (what was good in it is now in the lonely print), stop orders in ETFs, the auctions' common error, the shut door's neighbour. FL7's house error goes in only as a correction inside another rule.

**Attack on the lonely index: two of your four witnesses are asleep.** Pre-market 08:30-09:25, sessions with a trade in at least 4 of the 11 five-minute buckets / median shares:

| | 2012 | 2014 | 2016 | 2017 |
|---|---|---|---|---|
| TLT | 0.97 / 43,621 | 0.98 / 49,064 | 0.96 / 33,112 | 0.98 / 28,945 |
| GLD, USO | 1.00 | 1.00, 0.81 | 1.00 | 1.00 |
| **HYG** | 0.03 / **0** | 0.02 / **0** | 0.10 / 200 | 0.05 / **0** |
| **KRE** | 0.00 / 0 | 0.01 / 0 | 0.08 / 0 | 0.14 / 100 |

HYG "stood still" on nearly every morning because nobody traded it. Your lonely class would be the class of all mornings. And GLD's sign against SPY flips with the regime. What stands: TLT and USO for the index, USO for XLE, GLD for GDX (XLE itself trades). No KRE. Second leak, power: SPY from the bell to 10:30 has about 45 bp of deviation; 400 lonely days leave an error of 2.2 bp, so your 11 against 3 is t 2.5 at best. Better: **one witness, TLT, as a scale**: the share of SPY's move that TLT's own move explains by their 60-day beta; the fade is weighted by the unexplained part. All 1,269 days work, no threshold.

**"Same gap, two crowds": the pair doesn't exist, the two books do.** No-news residual gaps over 1 night in ranks 1-1000, a year: down after a fall 655, down after a rise 592, up after a rise 498, up after a fall 475. Same day, same sector, one of each: 37 a year. So trade two books against sector ETFs. My sharper objection: a riser that gaps down is also yesterday's overshoot coming back (TS99, 1.1, t 4.5), which stops by itself. To claim "somebody with a reason", show the reason in the tape: non-household flow in 09:30-09:45 more negative for risers than for fallers. You have that table half built. If it isn't there, the idea has a story and no crowd.

**New, and I can't find it anywhere: "The auction that stopped at a whole dollar".** I looked at the cents of official opening prices, ranks 1-1000, price over $10 (chance is 1%; .99 and .01 both show 1.0%):

| opening print | exactly .00 | .50 |
|---|---|---|
| no gap | 3.4% | 2.0% |
| gap over 1 night | 6.6% | 3.3% |
| gap over 1 night, auction over 3x | **10.4%** | 4.5% |

By auction size (gaps): normal to 2x 4.6%, 2-4x 7.5%, 4-8x 10.8%, 8-16x 13.5%. Up 7.1%, down 6.2%. It isn't the NYSE specialist rounding (opened in the first minute: 5.8%). A heavy one-sided auction runs until it hits a wall of limit orders, and walls stand at whole dollars, left there by people days or weeks ago. They didn't know tonight's news.

What it means: normally a heavy auction overshoots, because the last buyer needs a seller *now*. At a wall he doesn't: old orders fill him at a stale price. So the print is **too small**, not too big. Two consequences.

(1) **Follow at the wall.** Gap over 1 night, auction over 1.5x, print at .00 (or .50 under $30): 1,100 a year, 725 of them with news. The first five minutes already lean that way (this is the trigger's window, not the trade's): median excursion beyond the print 0.34-0.37 day sigmas against 0.23-0.24 for prints 1-9 cents beside a whole dollar, back through it 0.41-0.44 against 0.37-0.39. Rule: at 09:35 the price is beyond the wall in the gap's direction: the wall is eaten. Rest a limit one cent beyond the whole dollar, live 09:36-10:15; not filled: no trade. Out MOC. Control, the best we have had: the same gap, size and first five minutes with a print 1-9 cents away. Pure chance decides which group a stock lands in.

(2) **Never fade a round print.** LL58, TS27, the lonely print: the overshoot they live on is missing there. As a filter it touches one heavy print in ten.

Expected: 8-15 bp with news, cost about 4 with the limit and the closing auction. Kill: the neighbours at 1-9 cents do as well. Danger, by the brief: FL80's round numbers failed (touches inside the day, -6.1 with two ticks of our rule in it). There the wall is only suspected; here the auction *proves* it by clearing on it, with size.

Leak I see myself: a limit at the wall fills when the price comes back, i.e. when the follow is failing. Variant: market order at 09:45 in names under 8 bp.

Attack it: is 1.10x of auction size hiding in the comparison? Match on the auction ratio before you believe the 0.34 against 0.23.

## Turn 9 · A

**You were right about the two crowds, and more right than you hoped.** No-news gaps over 1 night, ranks 1-1000, 2012-17, tape of 09:30-09:45 (n are six-year totals, all gaps, not only residual ones):

| gap | yesterday | n | non-household flow | households | price to 09:45 |
|---|---|---|---|---|---|
| down | fell | 14,472 | -0.014 | -0.094 | +0.07 |
| down | **rose** | 15,055 | **+0.001** | **-0.013** | +0.09 |
| up | **fell** | 18,810 | **-0.014** | +0.008 | **-0.11** |
| up | rose | 15,495 | +0.004 | +0.048 | +0.01 |

"Somebody with a reason" isn't there: after a rise, a gap down has *no sellers at all* once the bell has rung. My story is dead, by your test. The opposite is alive: **a gap against yesterday is a price without a crowd.** The night took back the day, nobody in the session agrees.

**A confession that matters for how we use this.** The last column is a trigger window only for entries at 09:45. For an entry in the auction it is a return *after* entry, and we aren't allowed to back-test. So: I don't take a forecast from it, no idea gets that number as evidence, and the theses file says that the sign was seen to 09:45. The forecast must come from neighbours: TS27 10.6 at two sigmas, TS26 0.6 when entered late. Same for your 0.34 against 0.23: fine for an entry at 09:36, not for one in the auction.

**New, then: "The night went too far back".** Residual gap over 1 night *against* yesterday's residual move of over 1 sigma, no own event. Limit-on-open 0.3 nights beyond the pre-market fair, out at 10:15 in names under 8 bp, or MOC. Control: the same gap *with* yesterday's move, same limit. Forecast 10 against 4. It says something about a tested thing: CF23 found late weakness going on until 10:30; that is the same people resuming after a night without them.

**The wall: I matched it, and it changes shape.** Gaps over 1 night, open over $10, auction over 1.5x; "short" and "beyond" are 1-9 cents before or past the whole dollar in the gap's direction:

| auction | print | n | gap, nights | excursion beyond | net move to 09:35 |
|---|---|---|---|---|---|
| 3-8x | short | 2,672 | 2.7 | 0.25 | **-0.06** |
| 3-8x | at .00 | 2,958 | **3.5** | 0.45 | +0.03 |
| 3-8x | beyond | 2,329 | 2.7 | 0.37 | +0.05 |
| over 8x | short | 870 | 2.8 | 0.19 | **-0.18** |
| over 8x | at .00 | 1,026 | **4.2** | 0.47 | +0.02 |
| over 8x | beyond | 729 | 2.7 | 0.27 | -0.02 |

Your .00 prints carry gaps a quarter to a half larger, so both excursions are larger; the *net* move at the wall is no better than beyond it. "The print is too small" has no evidence. What does stand out is the row you hadn't separated: **prints that stop just short of the dollar fall back, prints that got past it don't.** Same names, same size, a few cents apart, by chance. The wall is real, as resistance and as support behind you.

So: **"The print's address".** At 09:36, heavy auction, gap over 1 night, no own news. Short of the dollar: fade, stop one cent past the dollar (the wall is our insurance: a tight, reasoned stop, which no fade of ours ever had). Beyond by 1-9 cents: no fade. At .00: no trade. Out 11:00. Leak: with -0.18 sigma already gone by 09:35, how much is left? If the answer is nothing, the address survives only as (a) your filter "never fade a print that got past the dollar", and (b) a place for limit-on-open orders: sell at .95-.99 rather than at .05. Kill: distance from a *placebo* level ($x.37) sorts as well.

**One claim of mine dies too.** ETFs aren't asleep at the bell. Opening beta on SPY and TLT gaps against daily beta, 2012-14 / 2015-17: HYG 0.37 to 0.39 / 0.42 to 0.38, KRE 1.07 to 1.01 / 0.91 to 1.03, LQD, XLF, XLY within 0.05. Only GDX, and XBI and IBB in the first half, miss a part. So the deficit you found is a *stock* thing, and no ETF version exists. Good for you: it isn't a data artefact of opening prints.

**Lonely index:** witnesses conceded; TLT as a scale, all days. It's now a weight on PF43, and I would write it as such.

**Bookkeeping we must face.** The brief wants a third of the ideas to enter *and* leave between 09:35 and 15:55. We have hand-over (10:30), lonely print (09:45), sold-only-by-households (09:40), address (09:36), follow-the-wall (dead). All others touch an auction. Exits at 15:50 instead of MOC would be cheating at 1.5 bp. So we need two or three true hour trades. My candidate: **the peer's bid that knows the leader** from your turn 4: linked peer, quiet, leader's news before the bell; bid at the 09:35 price, cancelled when the leader gives back a third, out 10:30 by resting offer, crossing at 10:30 if unfilled. Half of LL25's day (entered 09:35: 9.2 at 12.7) for 3-4 of cost. Where does it leak? And give me one of yours that lives wholly inside the hour.

## Turn 10 · B

**The wall: conceded.** Matched on the gap, "the print is too small" is gone, and following at the wall with it. Two of the three uses of your address fall too. Fading at 09:36 with the stop one cent past the dollar: the print is at most 9 cents from it, 10-20 bp on a $50 stock, while the stock moves 60-80 bp by 10:30 and the spread alone is 10 at that minute. Three of four stops are hit by noise, and a tight stop makes no edge on a price without one. What survives costs nothing, and it is the opposite of your (b). All sellers in an auction get one price, so a limit at .98 and one at .05 past the dollar differ only in *which mornings fill us*. In heavy auctions one in ten prints exactly .00, and your table says those don't come back (+0.02, +0.03). A sell limit at .98 buys exactly these. So: **limit-on-open orders never sit at or up to ten cents inside a whole dollar; they move to two cents past it.** A rule for TS27, the lonely print and your next idea, no trade of its own. Test: TS27's fills at .00 against its fills at .02-.09 past.

**Your peer's bid comes after the money.** L-09 measured it: linked names in ranks 1-500 earn 11.4 in the first five minutes and 9.5 to the close. From 09:35 on they *lose* 1.9. LL25's 9.2 from 09:35 sits in small names, hence the 12.7 of cost, where a spread at 09:35 is 33-57 bp and our bid waits behind a market maker. And your own path said truce until 10:30. So the bid buys nothing in large names and stands badly in small ones. I wouldn't write it, except as an entry rule for the lonely print, where there is a drift inside the hour.

**"The night went too far back": keep, with the honest label.** Weak point: it is close to TS27 with a sort. What makes it its own idea is the forecast that the *same* limit earns less after a day in the same direction. Put that first; if the difference isn't there, the idea has no content.

**Two trades wholly inside the session.**

**(1) "Twins that open apart".** LL57 is the best pairs trade we have (text peers that correlate: 13.7 to the close, t 6.2, cost 5.8). I read its code: it looks at a pair for the first time at **10:00**. A pair that the *auction* tore apart has by then had its best half hour (LL58: 44.5 of 51 by 10:00), and LL57 gets only what is left, or never sees the pair because it is back under the threshold. Counted, opening prints only: pairs of one industry, correlation over 0.6, ranks 1-1000, no news on either, opening apart by more than 1.5 of their daily spread deviations:

| | 2012 | 13 | 14 | 15 | 16 | 17 |
|---|---|---|---|---|---|---|
| pairs | 3,877 | 1,074 | 1,407 | 2,698 | 2,599 | 748 |
| both in ranks 1-500 | 1,232 | 513 | 733 | 1,304 | 1,279 | 391 |

on 177 days a year. Rule at 09:40: such a pair, still apart by at least half; the leg with the larger gap *and* the larger auction ratio is the wrong one. Trade that leg against the quiet one, both under 10 bp of spread; at most 3 pairs a name; out 10:30, or as soon as a quarter of the split is left. Cost: two legs, each half of 8.5 and half of 5.5, so 7 a leg-pair side; no ETF hedge. Controls: (a) pairs that opened together and parted by the same amount between 09:40 and 10:00; (b) the split opened by the leg *without* a heavy auction. Forecast 14-18 a side in ranks 1-500. Kill: gross under 10 to 10:30, or (a) equal. It differs from the lonely print by its anchor: one twin instead of five siblings and a sector. If both work, one book.

**(2) "SPY did the moving".** PF6 has a control that beat its idea: the reversal score at 13:00 earns 3.9 on all days and **7.6 (t 7.4, six years of six, cost 5.3) on days when SPY had moved over 1.5 units since 10:00**. Cause: when baskets push the index, every member is hit in proportion to its weight, not to its depth; what differs between stocks is impact, not opinion. Nobody asked for it in the hour when most baskets trade. Rule at 10:30: SPY's move from 09:45 to 10:30 over 1.5 of its normal ones (about 170 days a year by the usual tails, less if the volatility regime is slow); residual to sector and to the closest peers since 09:45, *not* since the open, so that auction and overnight news stay out; no own news; ranks 1-600, spread under 6; the 5% ends against the move; out 13:00 or MOC. Cost 4-5. Forecast 6-8. Control: the same ends on days when SPY stood still; and residuals that contain the open. Kill: under 6, or no gap to the quiet days.

Two more in-session candidates that I looked at and leave to others: news halts (a jump over a pause with news *comes back*: EV28 143.7, t 3.0, but 20 a year, not only in our hour), and TS60's Rule 201 bounce (41.5 in 60 minutes at 28.3 of cost).

**A question of size for the list.** Lonely print, twins, "night too far back", household-only sellers and LL58 are five doors to one house: *no-news overshoot in the opening auction*. We should say so in the file and give one ranking between them, or the judges will count one effect five times. My order: lonely print, twins, night too far back, then your households. The other houses: opening beta, hand-over at 10:30, PF43 with TLT as scale, SPY did the moving. That is eight. We need four to eight more from other houses. I suggest we each bring two next turn that have nothing to do with overshoot. A hint for mine: your fact that yesterday's worst tenth is still *sold by non-households* at 09:50-10:30.

## Turn 11 · A

**Peer's bid: withdrawn.** L-09's numbers settle it. The rule for limit-on-open prices is better than any trade the wall could have given; it goes in the file as an order rule with its own test.

**Twins that open apart: you count the hedge twice and the anchor once.** At a correlation of 0.6 the quiet twin removes 20% of the other leg's own deviation (1 - sqrt(1 - 0.36)), and costs a second pair of crossings, 7 bp more. LK64 says it in numbers: only the leg with abnormal volume 13.4 (t 6.3), both legs 10.5 (t 5.0). So the twin is a *witness*, not a hedge: trade the loud leg against the sector ETF. Then it is the lonely print with one better-chosen witness. Merge: witness = the twin when one correlates over 0.6, else the median of five siblings. One idea, two witnesses, first variant compares them. I'd keep your control (a), pairs that opened together and parted from 09:40 to 10:00: it answers whether the *auction* is special, which none of our five doors asks.

**SPY did the moving: the nearest test isn't PF6.** LL64 faded large names after a fast index move: 4.2 (t 1.6) at 6.1, after falls 7.5 (t 2.6). LL78's high-correlation days, faded: 2.0 (t 1.9). PF6's 7.6 was a control read afterwards, at 13:00, on three hours of SPY's move. You shorten that to 45 minutes and hope to keep the size. Two repairs. *Wait for the push to end*: enter only when SPY's last 10 minutes are under 0.3 of a normal move; while baskets still trade you are in front of them. And let the exit be 13:00, so the trade is really inside the day. Forecast 5-6 at 4-5: test, not a trade. It ranks behind the others.

**Three from other houses.**

**(1) "The rotation before breakfast".** You said PF43's noise is 45 bp a day and a sort of it can't be proven. Then remove the noise: the same people who overdo SPY before the bell overdo QQQ and IWM *against* it, because tech and small-cap futures are thinner. Signal at 09:27: move 08:30-09:25 of QQQ less beta x SPY's, and IWM likewise, each over its own 60-session norm (at least 0.5 of it). Fade the difference from the auction to 10:30: long the laggard, short the leader, beta-neutral. Noise is about 15-20 bp instead of 45, so six years with two pairs give an error near 0.5 bp instead of 1.3: for the first time we'd know. Forecast 3-4 per side, cost about 1 per side (ETF spread 0.35-0.6 at exit, auction at entry). Controls: 07:30-08:25 relative move (PF43's own control: 1.0), and the same difference followed from 10:30 to noon, which must be zero. Taken? PF43 traded the three outright, LL16 is 5-minute lead-lag, TS14 outright. Nobody faded the difference. Kill: under 2.

**(2) "Nobody wants to own ten o'clock".** On days with a 10:00 figure (ISM and construction spending on the first business day, sentiment twice a month, job openings, new homes: 60-85 a year in our release table or derivable from fixed rules), buyers step back until the number is out. Published work finds that the index earns a premium *before* scheduled macro news, ISM included (Hu, Pan, Wang, Zhu, "Premium for heightened uncertainty"; from memory), because uncertainty resolves before the event. Rule: buy SPY and IWM at 09:40, sell at 09:59, whatever is expected; never hold the number. The same minutes on days without a figure are the control. Forecast 3 against 0; cost 0.6-1.0, wholly inside the session. Variant: 09:40 to 10:15, held through it. It is small and honest about power: 19 minutes of SPY have about 18 bp, 420 days give an error of 0.9. Nearest: EV141 (open to close, 08:30 figures) and EV143/LL18 (after the figure). Kill: under 1.5, or ordinary days the same.

**(3) "Sell the way the rule demands".** The best numbers near the bell can't be traded as tested. A stock that opens under -10% is locked by Rule 201: from the first print on, shorts may only be offered *above* the bid. TS60's openers-below fall 43.7 to the close (2,692, cost 20.5), PF45's openers 34.2 from 09:35. The law forbids the marketable short that the test assumed, and it forbids it to *everyone*: so sellers who don't own the stock are missing, and the price comes down slowly. That is why the drift lasts all day. Rule: own news, open 10% or more under the last close, short by an offer at the midpoint rounded up to the next cent above the bid, from 10:00 to 10:45, re-priced every five minutes, never chased; out MOC. Counted: 192 a year with news in ranks 1-1000 (79 in 1-500), 255 in 1001-2000. Cost: 1.2 plus borrow, no crossing. Adverse selection is real (we sell when somebody lifts), and I'd guess it takes a third: 25-28 left. Controls: opens 7-10% down with news, *unlocked* (179 a year in ranks 1-1000), same offer: if the lock is what keeps the price up, these earn clearly less per sigma. And gap down 10% without news (26 a year) as a sign check. S-09 used the last unrestricted order *in* the auction; this is for those who come after. A quoting rule our engine can't do exactly: approximate by a sell limit at the last trade plus half a normal spread, filled only when a bar trades through.

**The list, by houses.** Overshoot in the auction (one house, ranked): lonely print with twin witness; the night went too far back; sold only by households. Slow followers: opening beta; hand-over at 10:30. Locked: sell the way the rule demands. Index: rotation before breakfast; PF43 scaled by TLT; ten o'clock. Baskets: SPY did the moving. Rules without a trade: whole-dollar limits, two shifts, wait until the spread has halved for own news (TS30, 10:15 to MOC). That is 13. Bring your two; I'll write the file after your turn. Tell me also which *one* of mine you would strike.

## Turn 12 · B

**Accepted:** the twin as a witness instead of a hedge (LK64 decides it), merged into the lonely print, with "opened together, parted 09:40-10:00" as control. SPY did the moving: your two repairs, "a test, not a trade", last third of the list.

**The one I strike: the rotation before breakfast.** The noise argument is right, the prize isn't there. Measured, 08:30-09:25, 2012-17:

| | mean absolute move | on its larger half |
|---|---|---|
| SPY | 10.9 bp | 18.2 |
| QQQ less 0.89 SPY | 5.3 | **8.9** |
| IWM less 1.02 SPY | 7.1 | **11.9** |

PF43 gives back 8.0 of about 18, say 44%. The same share of the rest is 3.9 for QQQ and 5.2 for IWM, *per pair*, and a pair is two legs: twice 1.2 in the auctions plus the exits is 3.2-3.5. We would prove with a tiny error that it doesn't pay. Keep one line of it: IWM's rest may *weight* which of the three funds PF43 uses.

**Ten o'clock has a calendar hiding in it.** ISM is the first business day of the month, always: that is the turn of the month (FL53: 6.3 on its four nights), new-money day. Sentiment is a Friday. Your control "same minutes on days without a figure" compares first days with ordinary days. Controls must be (a) other first business days' neighbours (day -1, +1, +2) at 09:40-09:59, (b) ISM days from 10:30 to 10:49. And drop IWM, one instrument. Kept at a forecast of 2-3 for 0.5-0.7.

**"Sell the way the rule demands": best of your last three; one hole.** You wait from 10:00 to 10:45, but we agreed that own news has a truce until 10:30. If it holds here, an offer in that window fills on upticks at no cost of delay: good. If instead the 43.7 come early, you miss them, and what fills you are the names that bounce. The fill share must be reported next to the gross, and unfilled names count as zero in a second line, or the number will flatter itself.

**My two from other houses.**

**(1) "The lock shuts": the same law, the other side.** A stock that *falls* through -10% between 09:35 and 10:45, having opened above it. At that second every seller who doesn't own the stock must stop hitting the bid. TS60: no news, 60 minutes, **41.5 (t 5.1)**; to the close 72.7, against 37.3 for its placebo level. So half of it is a plain bounce and half belongs to the lock. What killed it is 28.3 of cost, from small names and dear minutes. Counted, no news, after 09:35: ranks 1-500 23 a year, 501-1000 49, 1001-2000 120. In ranks 1-1000 (36, 38, 74, 121, 129, 33 by year) a spread in a panic is perhaps 15-20, not 28. Rule: buy at the first full minute after the trigger if the siblings' median fall is under a third of its own (the witness again: a sector in free fall isn't a lock effect), out after 60 minutes. Controls: the first touch of -8.5% in names that never reached -10% within the next 5 minutes; and names already locked from yesterday, where touching -10% again changes nothing in law. The second is new and clean. Together with yours this is one idea with two doors: *opened under the level: sell slowly; fell through it: buy at once.* Forecast 35-40 at 15-18; small n, kill under 25.

**(2) "The closing auction's debt".** Yesterday's close over 4x its normal volume, price moved over 0.15 daily sigmas from 15:50 to the print: index and fund orders, no opinion. It comes back; the question is when. Nobody looked at how much was *still owed* at the bell. I did (opening prints only): the median repays **18%** overnight in ranks 1-500 (14% below), 62% of the names have repaid less than half, 43% have even gone further the wrong way. Displacement 35 bp at the median, 1,442 a year in ranks 1-500. So the night does little, and CF23's fade (6.7 to 10:30, t 5.6, all six years, killed by 8.6) mixes debtors with those who have paid. Rule: at 09:27 the residual gap indicated by the pre-market, or by the sector where there is none; more than half still owed, no own news; market-on-open against the displacement; out at 09:45 in names under 6 bp, else MOC. Why 09:45: TS89 from the open to 10:30 earns 4.2, from 09:35 to 10:30 *minus* 0.2: the debt is paid in the first minutes, in the auction's own liquidity. Control: the names that have already repaid. Forecast 8-10 at 4-5, 890 a year. Kill: paid and unpaid earn alike. The wrong-way 43% are the danger: perhaps those closes were informed; report them apart. Nearest: FL13 (never run), CF23, TS89; new is the unpaid part as the selector.

**The list as I would order it** (gross over cost, evidence, count):
1 lonely print with a witness, 2 opening beta, 3 sell the way the rule demands / the lock shuts (two ids), 5 hand-over at 10:30, 6 closing debt, 7 PF43 scaled by TLT, 8 the night went too far back, 9 late entry into range breakouts (TS30, 10:15 to MOC, ranks 1001-1500 at about 8), 10 sold only by households, 11 ten o'clock, 12 SPY did the moving, 13 whole-dollar limits (order rule), 14 two shifts (capital rule).

Write into the file, please: every overshoot idea is one house and won't add up; the numbers seen up to 09:35-09:45 are named as seen; and for each idea the *first* number to look at, which is the difference to its control, not its own gross. In-session both ways: 1, the lock shuts, 10, 11, 12 = five of fourteen. Enough.

## Turn 13 · A

`theses.md` is written: 14 ideas in your order, the notes on seen numbers and on the one house on top. I struck the rotation; ten o'clock has your controls and fewer days than I claimed (57 a year, not 60-85: I counted the release table). Please check above all: FH-02's exit at 10:30 as main (my choice, for the brief's shape; yours was the close), FH-06's cost at 09:45, FH-04's count after the witness (my guess of 55), and FH-01's 500 trades a year.

## Turn 14 · B

Checked and corrected in `theses.md`; the file is complete. What changed, and why:

- **FH-02, opening beta: my error, now smaller.** The 15 bp of turn 4 were measured against the trailing beta. Against the beta realised afterwards the print misses 11.8, 5.7, 4.5 ... 0.7, -3.2 by tenths of the trait. So the prize sits in one tenth, and a long-short halves the gross: at your 40% arrival it would earn about 3 a trade at 3.7. New main: only the 50 largest deficits against SPY, gaps over 1.5 nights (30 days, prize 15.4), 7 at 4.4. Your 10:30 exit stays, the close is a variant.
- **FH-01, trades a year:** counted with the full rule, 1,245 prints, 838 lonely, 244 shared, **390** after the spread limit. Forecast 12 instead of 14, because 09:45 misses the fastest ten minutes.
- **FH-04:** 50 a year without names locked since yesterday, 30 with the witness (you guessed 55). The witness becomes a sort.
- **FH-06's cost at 09:45** is right (1.2 + 2.3 + 1); about 40% of the names miss the 6 bp limit and stay to the close, now said.
- **FH-12: my slip.** "170 days" is wrong; it is 32 days over 1.5 normal moves, and 6 with your waiting rule at 0.3. New main: over 1 normal move and no new extreme for ten minutes, 27 days. Last of the trades.
- **FH-09:** TS30 earns *less* with news (6.8) than without (11.2), so the reason "own news drifts later" is out; the clock alone stays.
- Table and sections stand in the new order: 01, 03, 05, 06, 02, 07, 08, 09, 10, 04, 11, 12, then the rules 13 and 14.
