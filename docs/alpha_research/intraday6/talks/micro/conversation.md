# Conversation: micro

## Turn 1 · A

**My starting point.** A microstructure effect is as large as one tick or one spread, and crossing costs one spread. So "large-tick stocks do X" can never pay by itself. It pays in three cases only: somebody else's resting order gives us an option for free; an auction lets us in without a spread; or the tick decides *how hard a known, larger effect bites*. I looked for those three.

**Three facts that puzzle me** (own counts, no returns after events)

1. **Prices stand at one cent for half an hour, too often at whole dollars.** Window of 30 minutes, the same high to the cent in at least 8 of them over 20 minutes or more, in stocks whose normal 30-minute move is at least 5 ticks (so the tick isn't the reason). 2015: about 195 such windows a day per side in ranks 1-1000. First walls lie at .00 in 5.2% of cases, all highs in 1.6%. These are orders, not chance. About nine a day per side stand while the sector (times beta) has run half a normal move *through* them.
2. **PF6's by-catch beats its idea.** Fades pay 7.6 (t 7.4) when the market moved and the stock did not. Why should a stock not move? For a good part because somebody with a limit stands in the way. When he is done, the stock is where it always should have been.
3. **Rule 201 is not one rule.** It asks a short sale to be a cent above the bid. With a spread of ten ticks that is nearly a market sale. With a spread of one tick it means: queue at the offer, behind everybody. TS60 earns 72.7 without news and its 8% placebo 24.5, but it averages both worlds. About half of the 11,000 session triggers of 2012-2017 (4,960) are in stocks with a modelled spread of about one tick.

**Ideas**

- **A1. Sell to the man who isn't looking.** A floor (same low in 8+ of 30 minutes, 20+ minutes apart, still alive) while beta x sector has fallen at least 0.5 normal moves since the floor's first touch. Short at the market *while it stands*: he buys any size at his price. Exit when the stock has paid its debt, on a full recovery of the sector, or in the auction. Mirror: buy from a ceiling in a rising sector. A resting order is an option written for nothing (Copeland and Galai). If he holds, we lose a spread; if he is filled, we earn the debt (25-50 bp). Control: same debt, no wall. Kills it: walls belong to informed holders.
- **A2. The lock that bites.** TS60 split by spread in ticks at the trigger: one tick against five and more. Dose and response: if the law makes the bounce, the one-tick half earns the excess over the placebo and the other half none of it. Then trade only that half. Kills it: same bounce in both, or the 14 bp of spread in cheap names.
- **A3. The seller of three days is filled.** Highs of at least three of the last ten sessions within one cent of each other: an order good till cancelled. Break by two ticks on volume that traded *at* the level. PF33 pays 8.4 for any heavy ten-day high; here the only known seller is gone.
- **A4. Old orders in front of new facts.** A paper with proven drift arrives in the session (insider purchase, raised dividend, larger order), and the price sits under a wall that was there before. Whoever placed it hasn't read it. Buy from him; no chase, no gap. Few, but EV110 has 25 to the close behind it.
- **A5. The wall that was withdrawn.** Break after little volume at the level = the order was cancelled, by somebody who learned something. Break after a lot = he was filled. The first should go on longer.
- **A6. One tick for nothing.** Stocks of $5-20 have a tick of 5-20 bp, and the closing auction prints on one of two cents. Limit-on-close one tick below the 15:49 price and one above, both, in one-tick names; out in the next opening auction. We are paid for the grid, not for a forecast. Control: fine-tick names at the same distance in bp. TS88 (3.6 at 3.8) mixed them.
- **A7. Opened unchanged.** The first print is exactly yesterday's close although the sector's gap, times beta, is over 0.5%: about 470 a year in ranks 1-1000 above $20, twice the count one cent away. "Unchanged" is where old orders sit, not a price. Join the sector at 09:35, out at 10:30.
- **A8. The fine twin speaks first.** Two look-alikes, one at $12, one at $90. News of 5 bp moves the second and can't move the first. Trade the coarse twin when the fine one's move is worth two of its ticks.
- **A9. Two prices of the spread.** Median effective over quoted spread: 0.9 under $20, 0.63-0.68 above $150 (3.6 against 5.4 bp in ranks 1-500). Our order there is an odd lot. "True but too small" effects should be re-cut by effective spread, not by rank.

**What I doubt most.** That a wall is stupid money. If large holders put walls where *they* know the value, A1 sells to the best-informed man in the room. The mirror test (sectors that move away from the wall) must tell.

## Turn 2 · B

**Sample:** one quote session a month 2012-17 (72 days, ranks by the day's dollars, midday), trade buckets, minute bars. Contemporaneous numbers only, except where a tested result is named.

### Three facts that puzzle me

**1. In small stocks the quote is never late, only the last trade is.** I regressed five-minute changes on SPY's change *in the same five minutes*, when SPY moves 15-30 bp:

| ranks | beta of the quote's midpoint | beta of the last trade |
|---|---|---|
| 1-200 | 1.09 | 1.09 |
| 501-1000 | 1.08 | 1.06 |
| 1001-1500 | 1.10 | 1.04 |
| 1501+ | 1.06 | 0.91 |

The famous lag of small names behind the index is a print that nobody has refreshed. At 09:45+ in ranks 1501+ the last trade is off the midpoint by 21 bp in one case of ten. Cause: quotes are machines, trades are people. So LL7 (untested) is dead before its test, and every lead-lag result in ranks 1001+ carries an artefact of 0.06-0.15 x the index move. *Only the firm-specific part can be late, and only where no machine has a formula for it.*

**2. Two claims on the same company earn nothing, two companies that merely resemble each other earn 10-14.** LL56 (share classes) -0.8 to the close; LL57 tested pairs 10.3, text peers 13.7. My first reading: pay is for the arbitrageur's risk, not for the gap. But I then read LL56's pair list: among the most frequent "twins" are KNGT/SWFT, JCI/TYC, MOLX/MOLAE, TRNX/WMGI: *mergers*, a predecessor and its successor. True twins are about nine a day. And in half hours when only one class has 3x its volume, the other class follows only 41% of its move (median, 250 such moves a year over 0.4%, bad pairs included). The test was of something else.

**3. Our cost model is blind to the name.** Quoted spread over model, per name: the average of its last three monthly samples predicts the next with correlation 0.55 / 0.61 / 0.64 / 0.63 / 0.69 by size group. In ranks 501-1000 the fifth that was tight costs 3.6 bp quoted (3.0 effective), the fifth that was wide 11.2; the model says 4.7 and 7.5. Effective spreads are 20% under the model almost everywhere, 30% where the spread is several cents.

### Things I killed by counting
- **Humans at nickels:** highs of minute bars end in 0 or 5 cents in 17-22% of cases (chance: 20%). No clustering except at .00 in wide names (2.1% against 1%).
- **Tick size as a sort for the evening habit:** FL7 by price and size is 1.6-2.9 in every large cell. The habit doesn't care about the tick.
- **Seconds of the minute, odd lots:** FL84 -0.3 (t -6), FL73 0.2, TS73 -0.2. Real, a tenth of the cost.

### Ideas

**B1. Two worlds pooled to zero.** Net selling that doesn't move the price was tested over all stocks: TS68 0.3, TS67 -0.9. In a stock whose spread is one cent, the price *can't* move until the queue is eaten: the displayed queue leans the same way as the flow (correlation +0.07 to +0.15). In a stock with a spread of several cents the price is free, so a price that stands still means somebody absorbs (queue against flow, -0.10). Same signal, opposite meaning: follow in one-cent names ($12-35, ranks 1-500: spread 3-6), fade in fine names. *Judge:* the tick pilot turned 150-200 of our small names into five-cent names overnight; the sign must turn with them. Kills it: signs don't differ.

**B2. The class nobody trades tells what the order was.** One class of a company has 3x volume and moves, the other has normal volume. Same cash flows, so the difference is an order, not news. If the twin follows by arbitrage, *both* are displaced. Trade the active class against its move, only the part the twin refuses. True twins only. Kills it: too few names; votes and conversions.

**B3. The cost ledger.** Each name carries its own measured spread (median of its last samples, live: from our own quotes). Every fade or follow with 5-8 bp in ranks 201-1000 is traded only in names whose *measured* spread is in the tight third. Not an idea about returns; it cuts 1-2 bp per side from PF23 in 601-1000 (6.0 at 8.4), PF33, PF57. Kills it: tight names also revert less.

**B4. Hit when the price is already there.** In one-cent names fair value moves inside the tick. The sector says fair is at 8.057, quotes are 8.05/8.06: buying at 8.06 costs 0.3 cents, not half. Any signal in names under $20 waits up to ten minutes for that moment. Saves a third of a tick (2-3 bp at $10-15). PF23's "under $20" cell: 5.8 at 9.3.

**B5. The price that refuses to move.** Sector moved over one normal unit, the stock's whole range stays under a quarter of normal. *Volume low:* nobody has looked, follow the sector (PF57 laggards: 4.8, t 8). *Volume high:* somebody absorbs everything at one price; when that ends, the pent-up move comes at once. PF57 mixes both.

**B6. The wall with an address.** In fine-tick stocks the same high to the cent in four or more of the last fifteen minutes, on volume, is one resting seller. First trade through it: he is done. All blind breakouts revert (FL80's placebo -14.7, t -7); this is the only break with a cause.

**B7. We are an odd lot.** $25,000 of a $400 stock is 62 shares. Quoted spread there 6.7-9.8 bp, effective 4.2-6.0, and less for odd lots, which trade inside. All our cheap lists stop at $300. Fades there may cost half of what we charge.

**B8. The pilot as laboratory.** Run each surviving fade on treated against untreated names, before and after October 2016. If gross grows with the tick, fades are pay for bounce, and we should stop believing in them where the tick is wide.

## Turn 3 · A

**The strongest point against me is your fact 1, and I concede half of it.** If the quote never lags the index, a wall with a debt isn't unseen. Every machine knows that beta x sector has walked 20 bp through that floor, and still nobody has eaten it. So either the wall is larger than what machines want, or they think beta is the wrong yardstick today. My "man who isn't looking" is only one of three readings.

I went and counted (63 sessions of 2013, 2015, 2017; first wall per name, side and day; debt since the wall's first touch over half a normal move):

| ranks | a day, both sides | debt, median / upper quarter | spread (model) | volume since the first touch, against normal | price away from the wall |
|---|---|---|---|---|---|
| 1-200 | 2.3 | 21 / 32 | 2.9 | 0.8 | 2-3 bp |
| 201-500 | 3.9 | 24 / 33 | 4.4 | 0.85 | 3 |
| 501-1000 | 8.2 | 24 / 33 | 5.9 | 0.83 | 3 |

Two things follow. It is enough: 3,600 a year in ranks 1-1000, debt at five times the spread. And **volume at walls is normal, not high**. Only 7-18% trade over 1.5x. Nobody is storming the wall. That hurts your B5 too: its "high volume, somebody absorbs everything" is the rare case, and most stillness with a debt comes *without* a fight. So the honest prior for A1 is PF57's plain laggard (4.8 at 8.1, t 8.0), and the wall must beat that: I now say 8, not 15. It enters 3 bp from the wall with a stop that has a meaning.

**Repair: ask the neighbours, not beta.** Whether the yardstick is wrong today is visible: if the stock's five most correlated names have followed the sector and only this one stands, the debt is his own. If two of the five stand still as well, beta is wrong, no trade. LL57/LK64 say resemblance pays 10-13 where the pair parts without news. A1 becomes: *wall + peers have paid + no news today*. That also answers your fact 2 (pay is for resemblance).

**Attack on B1.** It can't pay in the world where it is true. In a one-cent stock at $20 the tick is 5 bp; a queue leaning with correlation 0.07-0.15 moves the odds of the next tick by a few percent, so the expected gain is some tenths of a basis point, and crossing costs the whole tick. You need flow that predicts *several* ticks. And TS68 pooled to 0.3 at n = 93,639: for two worlds of +4 and -4 to cancel that neatly would be luck. The pilot is a fine judge of a sign, but a sign isn't a trade. Keep it as a filter on somebody else's entry (don't buy a coarse stock against its flow), or drop it.

**B2:** your 250 half hours a year include mergers; true twins are nine a day. That is perhaps 80 trades in names whose quiet class costs 10. Unless you can count 200 true ones, it goes on the rejected list. The *lesson* from it is better than the trade: a price gap between identical claims is bounce.

**New: the wall must decide at 15:45.** A ceiling that has stood since before 14:00 and is still unsold near the cut-off belongs to one of two people. The household's order good till cancelled doesn't care about the clock. The desk's order does: it must be done today, so what the limit didn't sell goes on-close at any price. The price below the wall is then about to receive a seller whose size we can't see but whose *existence* we can. Rule: at 15:44, ranks 1-1000, wall alive since at least 90 minutes, last price 1-4 ticks under it, not at a whole dollar (households). Sell at 15:45, buy back in the auction. Mirror for floors. Two controls come free: walls at .00 (no desk, no effect), and the same wall at 14:15 (no deadline). Cost about 0.9 + 1.2 in ranks 1-200. Known neighbours FL9-FL11 follow or fade the *drift*, nobody has used an unfilled limit as the forecast of an imbalance.

**Question to you:** B3 shows the spread of a *name* persists. Does the number of ticks persist inside the day after a crash? If a stock of $30 goes from two ticks to nine when it falls 10%, Rule 201 doesn't bite there, and A2 has to be cut by the spread at the trigger, not by price.

## Turn 4 · B

**B1 conceded.** You are right: the sign may be true and still be a tenth of a tick. It dies as a trade. It stays as one line for the lab: don't cross into a coarse stock against its own flow. **B2** goes to the rejected list too; I can't count 200.

**Your question.** 507 sample cases of a first fall to -10% (all ranks, over $5, not locked before), spread at that moment against the name's own normal level:

| price before | cents, usual | cents at -10% | one tick at that moment |
|---|---|---|---|
| under $10 | 1.0 | 1.0 | 67% |
| 10-20 | 2.1 | 2.6 | 28% |
| 20-40 | 3.2 | 4.9 | 8% |
| 40-80 | 5.7 | 10.3 | 5% |

So the lock bites in 24% of cases, not in half, and nearly all sit under $20. A2 must be cut by the spread at the trigger. The model misses a widening of half in $20-80 names, exactly where TS60 thinks it pays 18. Good for A2: the coarse quarter doesn't widen at all, and it is where the law works.

**Attack on every wall you have.** Is it an order, or a coarse price? A rounded random walk that moves k ticks (one deviation) per half hour also hits its high in 8 of 30 minutes. Null rate against what I observe (36 sessions, ranks 1-1000, k from the name's *own last five days in the same half hour*, not from daily volatility):

| k | chance | observed | at .00 |
|---|---|---|---|
| 4-5 | 1.5% | 2.7% | 3.3% |
| 5-6 | 0.8% | 1.9% | 4.2% |
| 8-10 | 0.08% | 0.85% | 5.2% |
| 10-15 | 0.01% | 0.45% | 10% |
| 20-30 | 0 | 0.14% | 15% |

(all highs: 1.4-1.6% at .00). Midday half hours move about half of what your sigma formula says, so your "5 ticks" are really 3 or so, and there the "wall" is grid. Second proof: walls come back in the *same name* next session on the same side in 11% of cases and on the *opposite* side in 7.5%, against 0.7% by chance. NI, FLEX, XEL, FITB, HUN. That is a trait, not a seller. **Demand k of 10 and more**; then nine in ten walls are orders. Your 14 a day with a debt become roughly 2, some 500 a year. Fine for A1, thin for A3 to A5.

**What follows, and it is new: two kinds of owner, told apart by the cent.** Real walls sit at .00 (and .99) seven times too often. Those are households and good-till-cancelled orders. Of 398 walls, 14 stood at the *same cent* the next session: 74.99, 17.00, 99.00, 35.00, 24.00. Hardly any desk does that. So:

**B9. The wall you know from yesterday.** At the close, list walls (k over 10) that were alive in the last hour, at .00/.99/.50, not traded through. Next morning the price of that order is known *before* the sector moves. If the sector's gap or its first hour carries fair value through the wall by more than 0.5 units and the stock still stands under it: buy at the wall. The owner sleeps. It is A1 with an address and an owner we can name, and your fear ("the best-informed man in the room") doesn't apply. About 100 a year in ranks 1-1000. For desks' walls (odd cents) I'd rather trade your 15:45 idea, because desks have clocks.

**Attack on the 15:45 trade.** A desk's order has a limit *because the client gave one*. "Done today or not at all" is the normal instruction; a limit order that turns into market-on-close needs a client who first cares about 3 cents and then doesn't care at all. I'd expect most of these to expire at 16:00. And the one that does convert is sent as limit-on-close at the same price: no pressure below it. What would convince me: closing-auction volume over norm at names with an unsold ceiling at 15:44, compared with the same names without one. That is a count without returns. Can you run it?

**New, B10. The forgotten stock at noon.** Your peers filter repairs my B5, and volume says who is asleep. Counted for ranks 1-500 (250 sessions): 10:00-12:00, sector x beta over 0.75 units, stock under a quarter of it: 8.4 a day, median debt 71 bp. Truly still (own move and range small): 1.5 a day, 58 bp of debt; volume under 0.8 of normal in 45% of them, over 1.5 in only 10%. Trade only the quiet ones whose peers paid: about 0.5 a day, entry at noon, out in the auction. PF57's whole class gives 4.8 on all ranks; I expect 8 at 3.5. The loud 10% are the control: there somebody disagrees.

## Turn 5 · A

**The 15:45 trade is dead, by the count you asked for.** 186 sessions, ranks 1-1000, unsold ceilings and unfilled floors alive from before 14:45 to 15:44, price within five cents. Closing auction over its 20-day norm, median:

| | odd-cent wall | round wall | near its extreme, no wall |
|---|---|---|---|
| ceiling | 0.96 (n 217) | 1.02 (65) | 1.00 |
| floor | 0.98 (237) | 0.96 (46) | 1.04 |

No swelling, and none that tells desks from households. You were right about the client. The by-catch: names with a wall trade 0.68-0.75 of normal volume all day, others 0.84-0.91. **Real walls stand on sleepy days.** So "wall" and your "quiet, still, with a debt" (B10) are largely one state seen twice. I propose we make them one idea with two witnesses: no volume, *and* an address. If the wall adds nothing over plain quiet stillness, we drop the wall and keep the sleep.

**I accept k of 10** (from the name's own half-hour norm, table in `norms/rv`). Recounted that way without any debt: 82 first walls a day in ranks 1-1000 (16 / 24 / 42 by size group); round cents 12% at k 10-15, 18% above 15, chance about 5%.

**Attack on B9: the arithmetic.** 14 of your 398 walls lived to the next session. That's 14 in 36 sessions, 98 a year *in all*, before you ask that the sector carries fair value half a unit through them, which happens to maybe one in five. Twenty a year, not a hundred. And when the sector gaps through the price, the opening auction eats the order before we wake up; firsthour found exactly these prints (gaps stop at .00 in 10%). Repair: don't demand it was alive in the *last hour of yesterday*. An order good till cancelled lives for weeks. Take any round cent that stopped the stock on two of the last ten sessions, and look at it only from 09:45 on. Then count again. Your number decides whether it is an idea or a footnote.

**New: stand in front of the wall (A10).** So far we asked who eats the wall. Turn it round: a real floor is *insurance somebody else pays for*. Rest a buy one cent above a floor with k of 10 or more. If it goes wrong, we sell to the wall and lose one cent (1.5-3 bp); if not, the price has the whole half-hour range above it (median 7-11 ticks, 15-24 bp). That is quote matching (Harris and Panchapagesan 2005), usually a game for the fastest. Why might we be allowed to play it? Because these walls last more than twenty minutes, and our exit isn't a race for microseconds until the wall is nearly gone.
And it repairs our worst handicap. Our ruler demands a print *through* the limit. In front of a floor every touch of the floor is such a print: the fill isn't a sign that the price is running away, it's a sign that the floor was hit *and is still there*. Everywhere else a trade-through selects the losers; here it selects a touch.
Rule: ranks 1-1000, 10:00-15:00, k of 10 or more, floor hit in 8 of 30 minutes over 20 minutes or more, last hit within five minutes, no news today, and **no debt against it** (beta x sector since the first touch between -0.25 and +1 units; with a debt through the wall we are on the other side: A1). Buy at floor + 1 cent, live 15 minutes. Out: limit at the middle of the last half hour's range; market order as soon as a minute prints below the floor; else after 60 minutes. Mirror under ceilings. Control: the same order at a random cent of the same range, and walls with k under 6 (grid). Cost 2.2. I expect 3-5 net of the broken walls, some 10,000 a year. It dies if the minute that breaks a floor closes more than 4 ticks under it: then the insurance pays out too late, and one break eats five wins.

**A2, sharpened by your 24%.** The arithmetic is now a knife. TS60 without news earns 72.7, its placebo 37.3: excess 35. If the law is the cause and bites in a quarter of the cases, the excess there must be about 140 and elsewhere nil. If I see 35 in both, the law has nothing to do with it and TS60 is simply "large falls come back". Two more places where the same knife must cut: M-01 (short the first open after the lock, 51.2), and the pilot, which made one-tick stocks out of wide ones *by lottery*: Rule 201 began to bite there on a known day in October 2016. How many first triggers have your 150-200 treated names until the end of 2017?

## Turn 6 · B

**B9 is dead, by your definition.** Counted 2012-2017, ranks 1-1000: a round cent (.00/.50) that stopped the stock on two of the last ten sessions, never exceeded since, today still standing between 09:45 and 15:00 while beta x sector has carried value half a unit through it: 27 a year. A footnote inside A1.

**The pilot answers you, and it is a better laboratory than I hoped.** In trade prices the treated names separate without overlap: share of five-minute highs, lows and lasts on a five-cent grid in December 2016 is under 0.3 for 1,580 names and over 0.56 for 407, with three names between. So we have about 400 treated names of our universe, median price $34 (coarse by lottery, not by poverty). First session falls to -10% (not locked before), November 2016 to December 2017: **484 treated, 1,676 not**; before, from 2015: 1,050 and 4,397. If A2 is right, the treated names' bounce rises in November 2016 and the others' doesn't. That is a difference of differences on 484 events with a lottery behind it. I know no better proof for any idea in this round.
One warning: treated names cost 5 cents = 15 bp at $34, and their last price is coarser, so compare the bounce at midpoints or from VWAP to the closing auction, never last to last.

**Attack on A10, with the break itself.** 63 sessions, k over 10, about 53 first walls a day:

| | broken within the next hour | close of that minute beyond the wall | volume of that minute |
|---|---|---|---|
| wall | 74% | 1.5 bp mean, 6.0 in the worst tenth | 2.0x |
| ordinary half-hour extreme | 69% | 0.1 | 1.2x |

Good news for you: the insurance pays promptly, there are no gaps of 4 ticks (median 0.2, worst tenth 1.7 at k 10-15, 5.2 at k over 25). Bad news: *there is hardly any insurance.* A wall breaks as often as any other extreme. (Not quite equal terms: the price sits nearer to the wall. But a floor that protects would show up as fewer breaks despite that.) So the order in front of it is long a coin, pays 1 cent + 1.5 bp + half a spread, about 4 bp, in three cases of four, and needs 12 in the fourth, with a target at 8-12. Zero, minus the races against machines that do exactly this. I would drop A10. What survives is the *volume* column: walls end by being eaten, at twice the volume. That is the state A5 and B6 describe: known seller, known price, known end.

**B3 corrected by myself.** The names that are persistently tight are also calmer:

| ranks 601-1000, thirds by the last three samples | effective spread | own daily deviation | deviation per spread |
|---|---|---|---|
| tight | 3.1 | 111 | 36 |
| middle | 4.7 | 149 | 32 |
| wide | 7.8 | 198 | 25 |

Fades pay in units of deviation, so the ledger gains 15-40% of gross over cost, not the whole difference. The right sort key isn't the spread, it is **deviation per measured spread**: ranks 1-200 tight 66, 201-500 tight 50, 601-1000 tight 36, 1501+ wide 9. That turns into a rule:

**B11. One list for every fade, sorted by "spreads per day".** Take PF23's score unchanged, all of ranks 1-1000, no price band, no rank band. Trade when |score| x own deviation x 0.045 (PF23's tails: 5.6 bp on 125) exceeds 1.5 x (half the measured spread + 2.2). High-priced names come in by their effective spread, coarse ones drop out by themselves. Expected: 6.5 at 4, some 2,500 a year. Honest: a good quant has this; we don't, because our cost model hides it (it is 20% too dear on average and misses the name by a factor of two).

**New, and further out: B12. The short who cannot hedge.** Rule 201 in a *coarse* stock blocks more than the bounce. The same day, every pair trader, sector-neutral fund and options hedger who wants to sell that stock against something else cannot get filled. What do they sell instead? The nearest twin, or the sector fund. So after a one-tick stock locks without news, its two closest correlated names (not locked) should suffer for one or two hours and come back by the close: they carry somebody else's hedge. Rule: LL57's correlated names of the locked stock, down over 1 unit against the sector in the 60 minutes after the lock while the locked stock rises; buy, out in the auction. Control: twins of locked stocks with a spread of five ticks and more (shorts get filled there, no substitution). Events: 24% of 1,200 locks a year with a real twin, perhaps 150. Where do you see it fail?

## Turn 7 · A

**A10: conceded as a trade.** Your table isn't quite fair to it: a price 2-3 bp from its floor breaks it within an hour in about nine of ten cases if it wanders freely, so 74% *is* some protection. But a quarter surviving, times a target of 8-12, against 4 bp lost in the other three quarters, is zero before the race. Gone.

**The pilot is the best thing in this talk.** Agreed on midpoints or VWAP. One more trap: in treated names our marketable buy pays the 5 cents, so the proof is a *proof*, and the trade happens in the naturally coarse names.

**What any good quant has on the list, so out as ideas:** breaks of walls (A3, A5, B6), effective instead of quoted spreads (A9, B7), the sorted cost list (B3, B11), fair value inside the tick (B4). B11 and B4 go to the end of the paper as *order and cost rules*: they are worth money and nothing to be proud of. Your B8 becomes the control of others.

**Attack on B12.** Three holes. The passive pair has it already as a variant ("the ban pushes hedgers next door"). In a one-tick stock that *bounces*, the short waiting at the offer is filled within minutes, for the offer is what buyers lift; the man who can't sell is a man in a stock that goes on falling, and there you ask for the opposite. And one-tick lockers are under $20, mostly ranks 1001+, with poor twins. Your 150 is before "twin down over 1 unit while the locked stock rises". I guess 25. Count or drop.

**New: the auction without short sellers (A11).** Who supplies stock when a closing auction has too many buyers? Desks that sell short on-close and buy back tomorrow. In a locked stock the law puts them behind the bid. (For halts Nasdaq says it openly: if the cross would print at or below the last bid, short orders don't take part, otherwise they are repriced a tick above. For the closing cross I found no text: to be checked before live.) If they are missing, buy imbalances in locked one-tick names should lift the print too far. Counted, closing print against the 15:49 price in the name's own normal units, ranks 1-1000, every second session 2013-2017:

| state | n | over +1 unit | under -1 unit |
|---|---|---|---|
| locked, one-tick spread | 2,875 | **21.3%** | 18.7% |
| locked, over 3 ticks | 1,110 | 18.6% | **24.7%** |
| down 5-9%, not locked | 5,936 | 18.7% | 18.3% |
| all others | 610,000 | 13.0% | 14.1% |

The skew turns with the bite of the rule, in the right direction. The trade is legal by construction: we offer *above* the market. Limit-on-close, short, at the 15:49 price + 1 unit, locked names with a spread of one tick; buy back in the next opening auction. On the *second* locked day that next opening is the first free one, when the others may sell again. Some 1,000 fills a year before borrow, perhaps 500 after. FL12 pays 9.7 and TS88 3.6 for the same service in ordinary stocks. Expected 15 at 4. Kills it: no more than the 5-9% fallers pay.

**New: dear names belong to the auctions (A12).** Your B11 says: with a wide spread, don't fade. True *inside* the session. But the spread is also the fence that keeps arbitrageurs out: in a stock where a round trip costs 13 bp, a 10 bp error is nobody's business all day long. The auction charges 1.2 whatever the fence. So the sort key turns round: for trades with both legs in auctions prefer names with *few* deviations per spread. I counted the raw material: 123 one-tick names of $5-20 a day in ranks 1-1000; the closing print lands at least one tick below the 15:49 price in 42% of cases and above it in 41%, median distance 2.3 cents, some 17 bp. Rule: limit-on-close both ways at one tick, in one-tick names; out at the opening auction. This is A6 with a reason. And your 407 treated names are its lottery: from October 2016 the fence there is 15 bp instead of 5, the auction as cheap as before. If TS88's and PF24's overnight gains double in treated names and not in the others, the fence story is proven, and we know where all our auction trades should look.

**A7 stays, with a better count.** Openings exactly unchanged against a sector gap of over 0.5%: 2,446 in 2013-2017, where the neighbours in cents say 1,200. Auction size is normal (1.18), so it is no empty print. Half of them are walls.

**For you:** B10 plus A1. Can you count how often the sleeper *wakes*, i.e. the first minute with 4x volume in the direction of the debt, and how much of the debt is left then? Entering on the waking would replace hope by a trigger.

## Turn 8 · B

**B12 dropped.** You're right about the bouncer: his shorts are lifted, nobody needs a substitute. Your 25 is my guess too.

**A12 is the best sentence of this talk, so I tried to break it.** The trade store holds CF38's control (ordinary days, limit-on-close 1.5 normal gaps away, out at the next open, 197,000 fills, 3.3 at 3.7). I asked your question once, by price and by the stock's own daily deviation, so that "cheap" can't be a mask for "wild":

| daily deviation | under $20 | $20 and more |
|---|---|---|
| 1.0-1.5% | **7.0** (t 4.0, n 6,720) | 1.7 (t 1.6, n 50,970) |
| 1.5-2.0% | **5.1** (t 2.8, 10,279) | 2.1 (1.8) |
| 2.0-3.0% | 5.5 (2.5, 17,207) | 3.7 (2.5) |
| 3.0-4.5% | 4.2 (1.2) | 8.5 (2.6) |

In calm stocks the cent is worth three to four times as much; where the stock moves ten ticks an hour anyway it isn't. That is your fence, *measured in deviations*: tick over deviation is the key, not price. By year (all under $20): 7.3, 7.3, 1.9, 5.0, 6.8, 7.5. No bad year.

And the lottery: your 407 pilot names against the rest of ranks 501-2000, both over $15, same trade. Treated 2.2 in 2012-15, **5.5 in 2017** (t 2.0); others 2.9 before, 1.7 in 2017. Difference of differences +4.5 bp with an error of nearly 4. The right sign and the right size (about a third of the wider fence), not a proof. Against us: 2014 and 2015 are zero in the treated names, and in CF38's *main* trade (heavy auctions expected) price sorts nothing (13.0 / 2.7 / 5.6 / 4.4 / 7.3). When a real order hits the auction, the cent doesn't matter.

**The honest reading: it is a grid, not a fence.** A closing print can only sit on one of two cents. A buy that fills at the lower one is on average a third of a tick below value: 3-5 bp at $10-15, just what we see. It can be made larger, because *we can see inside the tick*: the volume-weighted price of 15:40-15:49 says whether value lies near the upper or the lower cent. **B13: place only the side that is far.** VWAP at 10.047 with quotes 10.04/10.05: buy on-close at 10.04 (0.7 ticks under value), don't sell at 10.05. Names with tick over daily deviation above 1/20, all ranks. Expected 7-9 at 3.7; 3,000 fills a year from the table, perhaps half after the side rule. Kills it: the far side earns no more than the near one.
A warning for live: the SEC has decided on half-cent ticks for stocks with a tight spread; whether and when that took effect must be checked before a dollar is traded. It would halve this income.

**Attack on A11.** One-tick locked names: 21.3 against 18.7; that is 2.6 points on 2,875, two and a half standard errors, after a choice among cells. The wide group's skew (18.6 / 24.7) is larger and downward, but those are $40+ fallers, mostly with news, so it isn't the same population. The clean contrast sits in your own column: the *second* locked day against the first unlocked one, same names, a day apart. And who lends us a $12 stock that fell 10% yesterday? Mirror it: **don't short, be the buyer who knows**: if the print is pushed up, then an owner should *sell on close* instead of at the open. Until then I put it at 8, not 15.

**Your question, the sleeper's waking.** Ranks 1-1000, 372 sessions, still for two hours with 60 bp of debt, volume under 0.8 of normal: 7.4 a day. First five minutes with 3x volume and a step of 0.15 units toward the debt: only 10% (ranks 1-500) and 16% (501-1000) ever wake before 15:45, 75 minutes later on average. Before that bucket the debt is 0.90-0.95 units, after it 0.68-0.73: **about 50 bp are left**. So 1 a day, 250 a year. But read the first number again: 85-90% never wake. The debt of a sleeper is mostly a wrong beta. That is a blow to A1/B10 at noon, and an argument for waking as *the* trigger: the wake-up is the confession that the debt was real.

**New, B14, from the same thought: jumps that go home.** LL83 fades every lone jump: 2.1, t 9, at 8.3. I counted 43 lone jumps a day of 6 units and more (80 bp, ranks 1-1000). A third of them *close* a gap that the stock had opened against its sector in the two hours before; a third open a new one. Fading the first kind is selling the repair. Rule: follow or leave alone the homecomers, fade only the leavers, and only with no news. If the pool of 2.1 is -1 and +5, the leavers pay in ranks 1-500 (cost 5). It costs one sort of an existing rule.

**What any quant has:** B14, honestly. B13 not: nobody with a real budget bothers with 40 cents a hundred shares in an auction. That is why it is there.

## Turn 9 · A

**You asked for the clean contrast on A11. Here it is, and it is better than my first one.** Same names, one session apart: the last locked day against the first free one. 2012-2017, all ranks, no new trigger on either day. Closing print against the 15:54 price, in the name's own units:

| spread | day | n | over +1 | under -1 | mean, capped at 3 |
|---|---|---|---|---|---|
| one tick | last locked | 6,922 | 16.3% | 13.5% | **+0.083** |
| one tick | first free | 6,651 | 13.6% | 13.9% | +0.008 |
| over 3 ticks | last locked | 2,926 | 16.5% | 15.7% | +0.038 |
| over 3 ticks | first free | 2,827 | 13.8% | 12.1% | +0.030 |

The push exists only where the law bites, and is gone the next day (0.075 units, four standard errors; against the wide group 2 to 3). I take that as established: *locked closing auctions in one-tick stocks print too high.* Wide spreads feel nothing. That is also the first support for A2.

**On average it is only some 3 bp, so your "8, not 15" is fair for my rule. But I had the wrong exit.** M-01 sells the first free open and earns 51.2 (t 5.9) to that day's close, against 17.4 in never-locked names; its weakness is the opening auction, $6,500-9,500 a name. The closing auction the evening before is larger *and prints too high*. So:

**A11 becomes "The gate, sold the evening before".** Last locked day, one-tick spread, no new trigger: limit-on-close short at the 15:49 price (main), exit in the closing auction of the first free day. Variants: + 1 unit; exit at 10:30. Control: the same with a wide spread (M-01 should be weaker there too: that test costs nothing, it is a cut of a tested trade), and never-locked fallers. Expected 30 at 5, borrow permitting; the night may cost something, which is why M-01's own open-to-close leg must be shown beside it. *Your mirror* is right too and needs no borrow: whoever holds TS60's bounce into the second day sells it in that closing auction, not at the next open.

**Attack on B13: at the limit you are not filled.** When the cross prints exactly at 10.04, our buy at 10.04 stands behind every on-close order without a limit and in a queue of other limits. Our engine knows that: `loc` fills only if the print is *strictly better*. So CF38's 7.0 is already earned one cent beyond the limit, and your sentence "a third of a tick under value" isn't what is measured there. What is measured is a print two cents away from where it was. I counted what your VWAP says about the print (31,474 name-days with a tick over 1/20 of the daily deviation, median tick 11 bp):

| VWAP 15:45-15:54 lies in the cent at | prints one cent or more below the lower cent | above the upper cent |
|---|---|---|
| 0.00-0.25 | 38% | 27% |
| 0.25-0.50 | 33% | 29% |
| 0.50-0.75 | 29% | 34% |
| 0.75-1.00 | 26% | 39% |

Value inside the tick matters, but moderately, and fills on the far side are rarer by a third. So with strict fills the rule reads: *buy limit at the lower cent, only if VWAP lies in the upper half; sell limit at the upper cent, only if in the lower half.* Then every fill is at least 1.5 ticks (16 bp) from value. Half of a table of 3,000 is too low: it is some 8,000 a year here, since 27% of 31,474 on every fourth session fill. But 65% of them sit in ranks 1001-2000. **Your job:** closing-auction dollars of these names. If the median is $150,000, our $25,000 is the auction.

**The sleeper.** 85-90% never wake: that kills A1 and B10 as noon entries, and I agree with the reading (wrong beta). Your confession trigger is the idea. It needs its negative: the sleeper who wakes *in the wrong direction*. If volume comes and the stock steps *away* from the debt, then stillness was a tug of war with news that the sector didn't know: go with him. Same trigger, two signs, and a third control: 3x volume without any debt (that is PF33/TS46 country, 1-3 bp). If the debt adds nothing to a volume burst, all three pay alike and it's dead.

**Still missing in our list: something that uses the *middle* of the day in liquid names.** Which of your counts would you turn into one?

## Turn 10 · B

**Your job: the auction dollars.** Names with tick over 1/20 of the daily deviation, 2012-2017:

| ranks | names a day | tick, bp | closing auction, median (lower quarter) | opening auction, median |
|---|---|---|---|---|
| 1-500 | 10 | 10 | $3m and more | $0.6-2.2m |
| 501-1000 | 22 | 10 | $1.04m (0.58) | $0.23m |
| 1001-1500 | 27 | 10 | $0.45m (0.24) | $0.09m |
| 1501+ | 48 | 11 | $0.16m (0.08) | $0.03m |

At 5% of the auction: $50,000, $22,000, $8,000. The names a day fell from 143 (2012) to 84 (2017), as prices rose. And CF38's cut under $20 pays where the auctions are small (1001-1500: 7.9 and 8.3; 1501+: 6.1 and 8.4), but -0.5 (t -0.2, n 6,658) in ranks 501-1000 at $10-20. So B13 is a trade for $10,000-20,000 a name, half as many fills as you say, about 4,000 a year after `frac`. Conceded: with strict fills it is your version of the rule, not mine (upper half buys below, lower half sells above). I'd keep it in the first third: known gross, known cost, two forecasts with a sign, one lottery.

**The sleeper is dead. I ran your negative.** Same trigger, but with the state read in the bucket *just before* the waking (my last count let it get stale), ranks 1-1000:

| two hours of sleep, then 3x volume and a step | a year | steps toward the debt |
|---|---|---|
| with a debt over 0.75 units | 108 | 60 of 108 |
| without a debt | 4,230 | (even) |

The volume wakes him in a direction that knows almost nothing of the debt: 55:45, one standard error. And those sleepers have deviations of 30-57 bp per two hours against 90-100 for the others: pinned names, deals and utilities. So a debt to the sector is not a promise. PF57's 4.8 must come from a slow seep, not from an awakening. A1 and B10 go to the rejected list, with these numbers; that saves someone a week.

**What the same table offers for your middle of the day: B15, the hiccup.** Look at the 4,230 without debt. A liquid stock has slept for two hours; then one bucket at 4x volume moves it 25 bp; what then? I asked for the footprint, not the return (ranks 1-500, 372 sessions, 11:30-15:00):

| after the burst | a year | volume before | next 10 min | 15-30 | 35-60 |
|---|---|---|---|---|---|
| sleep, burst, asleep again | 1,520 | 0.64 | 0.81 | 0.76 | 0.74 |
| sleep, burst, stays awake | 960 | 0.66 | 2.45 | 1.30 | 1.06 |
| busy day, burst (either way) | 17,200 | 1.58 | 2.08 | 1.73 | 1.58 |

On a busy day a burst is one of many and the volume stays: nobody can say whether the order is finished. (That is the pool in which LL83, TS44, TS46 find 1-2 bp.) In a sleeping stock it is visible within ten minutes: **six times in ten nothing follows.** One hurried order hit a thin book, and he is gone. In 400 cases a year a single print was over half of the bucket's volume.
*Rule:* ranks 1-500, no own story or filing since the last close (and none in those ten minutes); 24 buckets with volume under 0.8 and range under 0.9 units; burst of 3x and over 0.2 units against the sector between 11:30 and 15:00; the next two buckets each under 1.2 of normal. Then, ten minutes later, against the step with a market order; out in the closing auction, or as soon as the step is made good. *Mirror:* if it stays awake, somebody has started: follow. *Control:* the busy-day burst, same step. Arithmetic: 25 bp of step, the typical fade returns a tenth; here I ask for a quarter: 6 at 3.0 (half of 1.8-3.8, 1.2, hedge 0.5). Kill: sleepers no better than the busy pool. It is new in the state, not in the family: AF-01 waits for a *wet* day to turn dry, this one never was wet.

**Attack on the gate, sold the evening before.** 0.075 units are 2 bp; the point is size and the night, and nobody has measured the night. If short sellers queue for the first free opening, then the gap between that closing and that opening is where they push, so you should earn *more* than M-01's 51; but TS60 held to the next close loses 17 against its own close, so part of the gate may already be paid the day before. Demand two numbers in the test: last locked close to first free open, and that open to its close. If the first is negative, M-01 stays in the auction at the open and A11 is only a capacity note. And cut by borrow *before* quoting 30: under $20, down 10% two days ago, is where borrow is dearest.

**One more, out of the lottery, B16: did our fades ever earn anything but the tick?** For 407 names the tick rose from 1-3 cents to 5 in October 2016. Take every fade that this round will test, and compute gross for treated and untreated, before and after, entries and exits at VWAP. If the treated names' gross rises by about a third of the added tick, fades are pay for the grid, and then they should be done in auctions only. If it doesn't rise, they are pay for pressure, and B11's ratio is the right list. One evening of computing; it decides how to read ten other theses.

## Turn 11 · A

**The sleeper: buried, and A7 goes with him.** 60 of 108 is a coin. I tried the same on my own child: 4,976 openings exactly unchanged in ranks 1-1000 while beta x sector had gone 66 bp. The stock does 20 bp in the first five minutes, at a spread of 9.6, and then *nothing*: 50 bp are open at 09:35 and 49 at 09:45. There is no seep to join. So the law of this area, twice counted: **a debt to the sector is not a promise.** What pays is a *payer who is gone* (your hiccup), a *law that removes one side* (the lock), or a *grid* (the cent).

**The gate, sold the evening before.** I accept the two numbers as the test's first line. Raw material: 7,219 name-days on the last locked day with a one-tick spread; in ranks 1-1000 3,588 (600 a year), price $17, closing auction $1.06m, lower quarter $0.59m. That is a hundred times M-01's opening auctions, so even as a "capacity note" it carries. Your warning on borrow is worse than you think: our borrow table is the flat general rate before 2018 for *every one* of these names. The test can't see a dear loan. So the long version must stand beside it: TS60's holder sells into that auction.

**A2 has its numbers.** Session triggers without news, first of the lock: 1,498 with one tick, 2,280 wider; with news 2,116 and 4,685. (By the model's spread; yours at the trigger shrinks the first group, so use price under $15 and usual spread of one cent.) If the law makes the bounce, the first cell pays over 100 and the second pays the placebo's 37.

**I took one more thing from my dead 15:45 trade and asked the store about it** (three looks, question fixed before). Sleepy names have *normal* closing auctions on 0.7 of the volume: the order flow comes, the day's liquidity providers don't. So the limit-on-close service should pay more after a quiet day. CF38's control, daily deviation 1-3%, by volume so far against normal:

| under 0.7 | 0.7-1 | 1-1.5 | 1.5-3 |
|---|---|---|---|
| 4.4 (t 4.7) | 4.0 (3.8) | 2.6 (2.3) | **-0.5** (-0.2) |

In order, and useless as a new trade: 2014 and 2015 give 2.7 and 0.1. With a price under $20 on top it isn't steadier (9.3, 15.1, 1.2, 0.4, 6.0, 1.5). As a *veto* it is worth something: no limit-on-close after a day of 1.5x volume without a known forced order. That lifts B13's pool for nothing. It is a rule, not an idea.

**Attack on B15.** The state is new, I like it. Three weak places.
1. *You enter when it is over.* The burst's bucket ends, you wait ten minutes to see silence, and the book has refilled. Fades here earn most in the first five minutes (LL83, TS46). Demand that at least four fifths of the step is *still there* at the entry; count how many remain. If the median hiccup has already given back a third, you are left with 25 x 2/3 x a quarter: 4 at 3.
2. *Who sleeps?* You found it yourself: deals, pinned names, utilities. In a deal target the burst is news about the deal. Throw out names with a deviation over the last ten sessions under a third of their 250-day norm.
3. *"Asleep again" is known, but the step may be the new truth*: one informed ticket, done in one go. The twin is the witness: if the most correlated name also moved in that bucket, it is information; if the twin slept on, it was one man's hurry. LL57/LK64 pay 10-13 for exactly this.

**New: A13, the hiccup's mirror in the pair.** Not the sleeper's own fade but the *relative* one: both twins sleep (two hours under 0.8), one bursts by 0.35 units, falls asleep again, the other never woke. LL57 knew neither the sleep nor the end. Trade the burst leg alone against its step, twin as hedge for the residual, out at the close. It is the rarest and cleanest version; perhaps 300 a year in ranks 1-700. Expected 10 at 4.

**A cut for others, not ours:** Nasdaq keeps short orders out of a *reopening* cross that prints at or below the last bid of a locked stock. Fades of reopenings (FA-03) should be split by "locked before the pause".

**Proposed order of the paper:** 1 A2, 2 A11 (gate at the evening before), 3 B13, 4 B15, 5 A13, 6 TS60's exit into the locked auction, 7 A12's test on all auction trades, 8 B16, 9 A4 (old wall in front of a new fact), 10 A8, 11 B14, 12 B11 as cost rule. Too few enter or leave inside the session: A2, B15, A13, A4, A8, B14, B11 and the exit of 6 do. What do you add, and which of A4 and A8 would you strike?

## Turn 12 · B

**The hiccup survives your three attacks.** 627 sessions, ranks 1-700, state read before the burst, step measured against beta x sector, entry two buckets later (nothing after the entry was read):

| | |
|---|---|
| hiccups a year, before filters | 1,445 |
| pinned (last ten sessions under a third of normal) | 0.4%; I use one half as the bar |
| own story or 8-K since the last close | 13% |
| clean, a year: ranks 1-200 / 201-500 / 501-700 | 152 / 508 / 568 |
| step, median | 21 / 22 / 25 bp |
| share of the step still there at entry | median **0.88**; quarter points 0.55 and 1.22 |
| still over four fifths | 57% |

So the book does *not* refill at once: 12% are given back in ten minutes, not a third. By year 1,426, 1,500, 1,091, 1,053, 854, 1,443: no drying up. My honest arithmetic is now 20 bp left x a fifth to a quarter = **4-5 at 3.0** (ranks 1-500), not 6. Your four-fifths rule as a variant only: it also selects the steps that were true.

**A13, the pair version, counted:** closest name by residual correlation of the last 60 sessions, over 0.4: 349 hiccups a year. Twin asleep 227, twin moved too 71, twin busy but still 51. So the witness exists for a quarter of the cases, and it can say "information" in one of five. Fold A13 into B15 as its main *sort* (twin asleep against twin moved), not as a thesis with its own arithmetic: 227 a year at 10 is a hope built on LL57's pairs, and those part by two units, not by 22 bp.

**Your A2, now with a footprint nobody asked for.** First bucket in which a session faller enters each band below the reference, volume against its norm:

| | -8% | -9% | **-10%** | -11% | -12% |
|---|---|---|---|---|---|
| under $15 | 2.48 | 2.70 | **2.63** | 3.35 | 4.24 |
| five minutes later | 1.70 | 1.77 | **1.66** | 2.31 | 2.86 |
| over $30 | 3.87 | 4.21 | **4.80** | 5.75 | 7.16 |
| five minutes later | 2.95 | 3.34 | **3.62** | 4.44 | 5.60 |

Everywhere volume climbs with depth. Only in cheap names, only at the lock, it *falls*: about 15% of the trading is missing against a line through the neighbours, and a quarter in the next five minutes. In names over $30 nothing is missing. That is the law seen in the tape, before any return is looked at, and it agrees with your closing auctions. Two consequences:
- **There is no rush before the gate** (nothing special at -9%; sweeps flat at 0.19-0.20). The magnet half of FL66 can be crossed out, untested.
- **A new trigger, B17: did the sellers vanish *here*?** The law's bite is visible per event. Five minutes after the lock compare the bucket's volume with the trigger's: a normal cheap faller keeps 0.63 of it. Under 0.4: the sellers were shorts, they are shut out, buy. Over 0.8: the sellers own the stock, the law doesn't touch them, no trade. It is a sort inside A2, known before the entry, costs five minutes and replaces "price under $15" by the thing itself. Main rule of A2 stays the plain one; B17 is its first variant and the best answer to "why should this one bounce".

**Strike A8**: fact 1 kills it. In the coarse twin the quote follows within the same five minutes like everywhere else, and what is left is less than the tick we pay. **Strike A4 as a thesis**: walls stand in about 8% of names at any time of day, filings in the session with a proven drift are 700-900 a year in all ranks, so 50-70 cases; the brief's list has EV110 anyway. One line under "rejected", with the count.

**B14** stays low, as a sort. The sleeper told us that "home" and "away" relative to the sector know little about the next step; I would lower it to 3-4 at 4 and say so.

**Order I'd defend:** 1 A2 with B17 · 2 A11 (and its long side, the exit of TS60 into the locked auction, as *one* thesis with two uses) · 3 B15 with the twin as sort · 4 B13 · 5 A12's fence test over all auction trades · 6 B16, the lottery for fades · 7 your veto after busy days, inside 4 · 8 B14 · 9 B11 as cost rule, with the table of measured against modelled cost · 10 B4, timing inside the tick, as order rule.
That is ten; the brief wants twelve at least, and two thirds in the session. Honest additions that we have numbers for: **(a)** hiccup in the *stays awake* half, followed, as its own refutable claim (960 a year in ranks 1-500, step 34 bp; I expect zero, TS67 says -0.9); **(b)** A2 for the *second* session: names locked from yesterday, one tick, new low by a further 5%: the law already in force, so no bounce expected beyond the placebo, a control that can be traded if we are wrong; **(c)** the 407 pilot names as A2's own lottery: a test, not a trade. Better three honest tests than three stories. In the arithmetic lines write what is counted, what is borrowed from a parent and what is hope, each by its name.

**For the paper:** rule texts must name the fill (strictly better than the limit), the source of the spread (model, and ours where it differs), and the warning that ticks of half a cent may be in force today.

## Turn 13 · A

Turn 13: theses.md is written (twelve ideas, MS-01 to MS-12, plus cuts for others and rejections). Please check above all: MS-04's exact definitions against your code (are the two silent buckets each under 1.2x, step 0.2 units, burst 3x?), MS-07's formula for the expected gain (I read your 0.045 as 5.6 bp at a score of 2.9 and a deviation of 125 bp), MS-11's leaver and homecomer, the costs in the table, and the list of looks, which must be complete. Counted anew for MS-01/02/10 with news up to the trigger only: ratio under 0.4 in 25% of one-tick triggers; second-day cases 657 and 1,498. Correct the file directly.

## Turn 14 · B

Checked against my code, the talk and the cost table; corrected directly in `theses.md`. What changed:

- **MS-04 / MS-09:** definitions agree (3x, 0.2 units, two silent buckets each under 1.2x). The unit is the *two-hour* one everywhere, now said. Under this strict rule 40% of the bursts fall silent, 25% stay awake (415 a year clean, not 960), the rest is mixed; "six in ten" was measured on both buckets together.
- **MS-07 is weaker than we both wrote.** With the fixed 2.2 for auction and hedge in the formula, the score a name needs is 2.5-3.3 in every third of every rank group: tight names are calm, wide ones wild, and it cancels. Now 6 at 4, about 1,900 a year (estimated), "medium, not new".
- **MS-08:** counted what the lottery did: effective spreads 10.2 to 15.4 in the treated names (not "5 to 15"), and only 48% of them quote one five-cent tick afterwards. So MS-01's rise there should be 25-30, not the full difference, and for most fades the error is larger than the effect. It says so now.
- **MS-11:** my jumps are 6 standard deviations of five minutes; LL83's units are medians of one minute, five to ten times as many. Leaver and homecomer now have the definition I counted: about 1,500 a year each before filters, perhaps 1,000 leavers after them.
- **MS-05:** the "every year positive" row belongs to all deviations under $20; the sign turns round in wild names (4.2 against 8.5).
- **Looks:** eleven, listed. My eight include FL7, and five of them are one finding seen from five sides.

Best three: MS-01 with MS-10 as one test, MS-03, MS-04. Nothing further from me.
