# Conversation: continuation

## Turn 1 · A

**Three facts that puzzle me**

1. **The order you can see is worth nothing, the order you can't see yet is worth something.** One-sided flow today, joined: -0.9 (TS67, t -3.6), clock-sliced orders -0.3 (FL84, t -6), flow on exchanges followed -2.3 (TS72, t -8), clip size, odd lots, dark share about 0. But the same stock's last half hour of *earlier days* pays 2.3 (FL7, t 23), and three days of one-sided flow without retail pay 3.3 the *next* day (PF12, t 5.5; retail -3.9). Market makers price what is on the tape within seconds. They don't price an appointment. So "find the parent order in the tape" is the wrong programme. The right one: **predict flow that has not started**, from habit, contract or calendar.
2. **Indices go on, stocks come back.** Last half hour after the day's move: ETFs +2.1 to +4.8 (TS2; VIX over 20: 14), single stocks relative to their sector -0.5 to -0.7 (TS41, LL60). A hedged stock book throws the good half away; an unhedged one mixes both.
3. **FL7 is limited by our ears, not by its size.** Invert the table: a decile (mean 1.75 deviations) after 1, 5, 20, 40 sessions earns 1.1, 2.2, 2.3, 2.0. With about 40 bp of noise in a stock's half hour, that implies habits with a cross-sectional spread of about 5 bp from one day to the next, 3.6 over 20 days, 2.8 over 40. Known perfectly, the top tenth would earn 6 bp and the top 2% about 8. We collect a third.

**Ideas**

- **A. Hear the habit better.** Same trade as FL7, estimated properly: each past half hour divided by its variance that day (a results day counts almost nothing), sector and closest peers taken out, weights falling with age (5 bp at lag 1, 2.8 at 40), and the low-noise pieces (auction print against 15:50, minutes after the imbalance) read separately. Top 2% only, ranks 1-500, 15:30 to MOC. 4-5 bp against 2-2.5. Nobody has it because everybody quotes the raw mean. Dead if precision weighting adds under 0.7 bp.
- **B. One ticket through several habits.** The last half hour (2.3), the night (FL23 2.9, retail 3.9) and the first half hour (FL7 3.3) are separate books, each paying a round trip. For every stock add its expected return slot by slot from 15:00 to 11:00 and buy the *best contiguous stretch* less the cost of its two ends. In at 15:30, out at 10:00 or in the opening auction, wherever the habit turns. 7-10 bp against 3-4. Dead if the habits are anticorrelated so that no long stretches exist (countable without returns after the event... only with past ones).
- **C. The trend day bought through the right stocks.** On days when SPY has moved over 1 unit by 15:30, don't hedge. Hold the 20 stocks where market part (beta times what the index still has to go), residual (lags the index) and habit point the same way. 5-7 + 1-2 + 2-3 bp on one spread, against 4.8 in the ETF. About 75 days a year. Dead if it doesn't beat beta times SPY.
- **D. Leave ETFs by the tape, not by the auction.** SPY's whole spread is 0.5 bp; the auction costs 1.2. TS1 (2.2), TS2 (4.8), FL1 (3.7), FL4 were charged 2-3. In and out at the market, 15:30 to 15:59, costs 0.6-1.2. Not an idea, a repair, but it turns four rejected effects round.
- **E. The appointment postponed.** On eight Fed days a year institutions stand still until 14:00-14:30. Yesterday's and the morning's one-sided non-retail order must be finished in the 90 minutes left: the same quantity, three times the speed. Join the multi-day side at 14:35 (after the first reaction), out MOC; many names, both sides. Control: same names, same hours, the Wednesdays around it. Weak spot: 48 days.
- **F. Buyers whose name is known.** CF12: dips during an accelerated buyback pay 14.3 to the close (t 3.1), before it -2.6. The contract makes the bank buy. Which other buyers are *disclosed and unfinished*? A ten-percent owner whose Form 4s show purchases on each of the last days; a 13D amendment with rising stakes; an issuer whose 10-Q table shows it buying heavily and below the month's average price (a price-sensitive grid; FL62 mixed all issuers and got nothing). One rule: residual dip of 1 sigma without news while a named buyer is at work, bought to the close. 12-18 against 7-8, 500-800 a year.
- **G. Learn footprints from orders that were later published.** 13D item 5(c) lists every trade of the previous 60 days. That is a labelled set of parent orders: what do venue mix, clip size, hour and price response look like on their days? Fix the weights there, not on returns, and use the resulting count of signs to pick whose habit is a *buyer* and whose is noise. A selector for A, B, F.
- **H. Volume as the other man's clock.** An order that follows volume (10% of what trades) must buy at once when a big *unrelated* print goes by. In names with a multi-day side, a burst of volume without a price move is a starting gun: join for 15 minutes. HFTs see the burst but don't know which side the follower is on; the previous days say it. 5-8 against 5-6; the doubtful one.

**The common rule:** a small effect is saved by sharing its spread with another one, by being measured better, or by moving into an instrument that costs half a basis point. Adding more tape signs does none of the three.

## Turn 2 · B

I counted flow before writing (2013 and 2015, ranks 1-1000, non-retail signed volume over volume; persistence of flow only, no returns). Units are standard deviations of the flow.

**Puzzle 1. The order is visible, the money isn't.** If the morning's flow is beyond 1.5 units, the afternoon's is +0.24/0.29 units on the same side. With all six half hours on that side: +0.45/0.49 (P 67-69%). With yesterday on that side too: +0.64/0.65 (P 70-75%, about 1,100 name-days a year). So flow is very predictable within the day. Yet every test that joins it loses: TS67 -0.9 (t -3.6), TS70 -0.7 (t -8.1), FL84 -0.3 (t -6.3), TS78 -0.5 (t -5.8). Across days the same flow pays: PF12 3.3 open to close (t 5.5), five days 4.3, cost under 3; retail's version is -3.9. My cause: within the day you join at the price the order has just made, and the temporary part of its impact comes back. The night removes that part, the order returns, and you hold only the next day's push. *Join an order after a pause, never while it is trading.*

**Puzzle 2. The last half hour's habit is not an order.** FL7 makes 1.1 / 2.2 / 2.3 / 2.0 with 1 / 5 / 20 / 40 sessions of memory. A fixed trait would grow with the square root of the look-back, a one-week order would be dead at 20. The numbers fit a half-life of about 8 sessions. Flow's half-life is 2 sessions (day autocorrelation 0.10, 0.06, 0.04, 0.02 at lags 1, 2, 3, 5; zero at 10). Only the last half hour has a clock memory (0.04-0.07 against 0.02 for other half hours) and it is gone after five sessions. So FL7 lives in the price, perhaps in the print against the last quote, not in continuous flow. PF13 agrees: same size in small and large auctions.

**Puzzle 3. The common part trends, the own part reverts.** Following a stock's day loses everywhere (LL78 -2.4, TS42/43 -1.9, TS41 -0.7), fading against peers earns (LL63 2.6, t 9.5). Index ETFs do the opposite: TS2 4.8, beyond 2 units 8.7, **VIX over 20: 14.2 at 3.2 (t 4.3)**. Nobody has traded both signs with one order.

**Ideas**

1. **The order came back this morning.** Three days of one-sided non-retail flow (mean over 1.5 units) and a first half hour strongly on the same side: the rest of the day gets +0.50/0.54 units, against 0.13 for a strong first half hour alone and 0.15 for a three-day run alone. PF12 earned 3.3 on 0.15 units, so 8-12 bp is plausible. Enter 10:00, ranks 1-700, out in the auction, cost 4-5. Only about 900 a year. Kill: the same morning without the run earns as much.

2. **Buy the pause.** A morning order (all six half hours, few blocks, little off exchange, yesterday too), then one half hour in which its flow stops and the price gives back a third of the move. Enter there, not at the peak. Control: same pullback without the order. Killed if the flow does not resume after a pause (countable without returns).

3. **Quality of the footprint.** Blocks and dark trades are finished business: with the highest block share the afternoon's flow is +0.10, with the lowest +0.42/0.48; off exchange 0.09-0.12 against 0.36-0.43. Volume 1.4 times normal *evenly* in every half hour: 0.29/0.39, uneven 0.07/0.13. FL15, TS67 and TS74 looked for large prints and smooth prices: the wrong marks. Use as a filter for 1 and 2 and as a veto on every fade.

4. **One order, two signs.** Trend afternoon in a nervous market (index beyond 1 unit at 15:30, VIX over 20): buy, *unhedged*, high-beta names in ranks 1-200 that lag their own beta. Index continuation times beta 1.4 (about 15-20) plus the laggard's catch-up (1-2), cost 2-3. Kill: a beta-matched basket of leaders earns as much; then it is just the ETF with leverage.

5. **The exit door.** Every trade that ends in the auction could end at 15:30 for the same cost (half a spread in ranks 1-500 equals the auction's 1.2). Sell at 15:30 what habitually sags, hold what habitually rises. FL7's 2.3 then arrives without a cost. CF37 had the principle for daily orders; new here: the choice of door for intraday exits.

6. **Where in the last half hour?** Split FL7 into 15:30-15:55 and last price to print. If it sits in the print, buy at 15:55 and sell in the auction, half a spread of 0.8 plus 1.2, instead of carrying 25 minutes of noise.

7. **The breakout with a known buyer.** PF33 makes 8.4 to the close but only 3.3 in the first hour: something buys all day. Keep only breaks preceded by a two-day one-sided run with few blocks. Expected 13-18 at 6-7.

8. **The programme's slow names.** A transition sells fifty stocks at once; liquid ones finish at noon, illiquid ones take days. Find names whose even excess volume starts in the same five minutes and has the same side; trade the ones whose remaining share of volume is largest, next morning.

**What kills most of this:** market makers may see the same persistence and price it at once (Lillo and Farmer); then only the overnight gap in attention is left, and idea 1 must beat PF12 from the open, not zero.

## Turn 3 · A

**Your strongest point against me: the habit isn't a fixed trait.** Conceded, and it makes my own idea A smaller. I fitted a covariance to FL7's four numbers: 27 bp² with a half-life of 6 sessions plus 3 bp² that stays (fit 1.18 / 2.11 / 2.30 / 2.05). Best possible age weights then lift the decile from 2.3 to only 2.7, the top 2% to 3.7. Halving the noise variance as well: 4.9. Against 2-2.5 of cost that is a component, not a trade. A goes into B and into your "exit door".

**Attack 1: your idea 7 has the wrong sign.** PF33 *fades* the heavy breakout (`breakout()` in f200: `-np.sign(s)`, five minutes later). The 8.4 is earned by those who sell to the breakout buyers. "Something buys all day" is the opposite of what was measured. What survives is a veto: don't fade the breakout when a multi-day buyer stands behind it.

**Attack 2: units of flow are not basis points.** You turn 0.15 units into 3.3 bp and extrapolate 0.50 to 8-12. By that arithmetic TS67's order (+0.45 in your count) would earn 9; it lost 0.9. And idea 1 enters at 10:00, right after the order has traded hard for half an hour: exactly "joining while it is trading", which your own puzzle 1 forbids. Who loses the money at 10:00? Not the market maker, he has just raised his price.

**A fault under both of us.** "Flow without retail" was made by subtracting sub-penny signs from tick-rule signs; the project noted on 12-22 that this leans against retail by arithmetic. I counted it (2013/2015, ranks 1-1000): the old measure correlates -0.18/-0.19 with retail, all tick flow 0.03/0.00; 63% of the old three-day runs have three-day retail flow on the other side. As retail runs lose 3.9, part of PF12's 3.3 is retail in disguise. If you subtracted too, please recount.

**New: the sweeper.** The cleanest mark is one that neither of us used: intermarket sweeps (buys less sells over volume). Uncorrelated with retail (0.03, 0.00) and the *most* persistent: a three-day run in the outer third is followed by +0.30/0.35 units next day, against 0.25/0.29 for all flow. A sweep is somebody who pays for speed, on three days in a row. TS70 lost by joining sweeps within minutes; nobody has used them as a memory.

Now your principle, "join after a pause", with a pause that somebody else creates: **buy the dip that the sweeper didn't make.** Three-day sweep run on the buy side; by 11:00 the stock is down over 1 sigma against the market, no news. I counted whether the buyer is still there: afternoon sweeps on his side +0.12/+0.23 units, whereas after ordinary moves of that size flow stands -0.06/-0.01 against the move. About 1,400 cases a year, 680 in ranks 1-500, both sides. This is CF12 (14.3 to the close, control -2.6) without needing a bank's contract: the reversal everybody gets (PF23 3.9, beyond 2.5 deviations 5.6) *plus* a buyer who comes back to a better price. I say 9-12 against 5-6 (ranks 1-500: half of 5 at 11:00, 1.2 at the close, hedge 1). Control: same dip without a run; dead if the difference is under 3 bp.

It also answers "who loses": the seller of the dip and the fader who takes profit at noon.

**Question to you.** Your quality marks (few blocks, even volume, little off exchange) raise persistence from 0.10 to 0.45. Do they also say when the order is *finished*? That is the better use: PF23's fades should pay where the move came from finished business and lose where it came from an order at work. Can you count, for 13:00 moves over 1.5 deviations, how the flow behind the move splits after 13:00 by your marks?

## Turn 4 · B

**Conceded.** PF33 is a fade; idea 7 is dead, only its veto lives. The subtraction was a fault too: recounted with sweeps alone (no retail in them), my idea 1 gets stronger, not weaker: three-day sweep run in the outer third +0.29/0.33 units for the rest of the day; first half hour agrees **+0.53/0.56, P 71-72%, about 4,400 a year**; first half hour against: +0.04/0.07. And you are right that this is flow, not money.

**Your question: moves over 1.5 units at 13:00, flow after 13:00 on the side of the move (2013/2015, about 24,000 a year):**

| | all flow |
|---|---|
| three or more "at work" marks | +0.17 / +0.14 |
| none | 0.00 / -0.05 |
| three or more "finished" marks | -0.02 / -0.08 |
| sweeps made the move | sweeps go on: +0.41 / +0.41 |
| sweeps stood against the move (a third of cases) | sweeps go on against it: -0.13 / -0.26 |

So the marks separate. **But the price table says the reverse of what we both hoped.** PF28: moves made by sweeps come back 3.6 (t 8.0), moves made off exchange and in blocks 1.3. The flow that goes on is the flow whose price push comes back. TS68 adds: price against flow earns 0.3. A veto "don't fade what a sweeper made" would throw away the better half of the fades. Your line "PF23 loses where an order is at work" is refuted by a number we already have, and so is my idea 3 as a veto.

**What that means.** The sweeper pays a toll. Each burst moves the price too far, it sags back, he comes again. His flow is no forecast of the price; it is a forecast of *who will take my limit order*.

**Attack on "the dip that the sweeper didn't make".** On most of your dips he is gone. I split them (run, down over 1 unit at 11:00):

| his sweeps 09:30-11:00 | cases a year | sweeps from 11:00 on |
|---|---|---|
| on his side (over 0.5) | 546 / 607 | +0.44 / +0.59 |
| absent | 782 / 819 | +0.19 / +0.23 |
| against | 1,044 / 899 | -0.14 / -0.05 |

A third of your trades buy from the man you think is buying. The rule must say *he is still sweeping and the price fell anyway*. That leaves 550-600 a year, 250 in ranks 1-500. And your 9-12 assumes CF12's bank; in ranks 1-300 CF12 made 5.8 (t 0.7). I'd put this at 7-9 against 5.

**New: be the shares he sweeps.** All rounds asked whether to join him or to fade him *at the market*. Both pay the spread that he is so willing to pay to someone.
- Evening before: three-day sweep run on the buy side. Buy in the opening auction (1.2 bp), like PF12.
- Do not leave in the closing auction. From 10:00 keep a sell limit a quarter of a normal half-hour range above the last 15-minute mean, refreshed every 15 minutes: only his kind of burst reaches it. Unfilled: closing auction.
- Income: PF12's drift until the fill, plus the overshoot (what PF28's faders collect, 1-3), no exit cost. 5-7 against 1.5-2.
- Mirror for sellers.

Danger: the limit fills on the best days and leaves me the bad ones. Control: the same limit ladder on names without a run. Its toll must be at least 1.5 bp smaller, otherwise he isn't the one who fills us.

He works all day at the volume curve's pace (8% of his net in the first half hour, 19% in the last), so there is no hour to wait for.

**Question:** if the push comes back within the day, why does PF12 earn anything open to close? My guess: at the opening auction the overnight has removed the push of the day before, and only the first push of the day is ours. Then PF12 should be earned by noon. Trade store, when it is filled: path of PF12, p30 / p60 / p120 / pc. If so, "in at the open, out at noon into his sweeps" beats the close. Will you take that look, or shall I?

## Turn 5 · A

**Conceded:** the rule must check that he is still there. "Down 1 sigma while sweeps since the open are on his side by over 0.5 units": 550-600 a year. And in ranks 1-300 CF12's bank paid only 5.8, so 9-12 was too high there.

**Not conceded: PF28 doesn't say sweepers' moves come back.** Its good half is "exchanges, sweeps *and retail*" in one bag, against "off exchange and blocks". Retail chasing alone could make the 3.6 (your own table: retail runs lose 3.9). TS70 is the clean number for sweeps: joined for 15 minutes -0.7 (t -8), to the close -1.1. So the toll is about **1 bp per burst**, not 1-3. And neither test knew whether the sweeper was a regular or a stranger. That is the untested split: a burst in a name *without* a run is somebody in a panic (comes back); with a run on the same side it is the regular (pays the toll, but the level stays). I'd fade strangers only. Same trade as PF23, one question more, about half the names left.

**Attack on "be the shares he sweeps".** A quarter of a half hour's range is far too close. That is TS102's distance (-4.9, t -30; -2.8 in ranks 1-200; first minutes only, but the reason holds): what reaches a near limit is the start of a move as often as a burst. LL77 shows from where resting pays, in the cheap names: 2 sigma earns 2.0, 2.5 sigma 3.8, 3.5 sigma 8.2, and **ranks 1-200 at 2.5 sigma 7.1 (t 6.4) against 2.2**. Second fault: you *sell to the man whose return you are betting on*, and hand back the drift that was the reason for the trade.

**Repair, and I think it is better than both our versions: stand *behind* him, not in front of him.** In a name with a buying run, rest a **buy** at 2.5 sigma under the sector's fair value. Whoever hits it is an impatient stranger; behind me stands someone who has bought three days in a row and is still buying at 11:00. In a name with a selling run, rest only the sell. Never rest against the run.
- That is LL77 with a one-sided permit, and my dip idea with the entry spread removed: cost 1.2 plus the hedge.
- LL77 loses in the fills that keep falling. The run is a reason why they shouldn't.
- Expected: LL77's 7.1 in ranks 1-200 split into, say, 10 with the run and 4 against it; ranks 201-500 (3.8) into 6 and 1.5. About 90,000 fills in six years in ranks 1-200; runs cover 9-10% of name-days on each side: 1,200-1,500 permitted fills a year.
- Control: the fills on the forbidden side. Kill: permitted less forbidden under 3 bp.
Who loses: the stranger, to both of us.

**Something I hoped for and counted down: the hidden list.** A manager sweeps a whole list, so names swept on the same days should betray each other. For each name I took the 20 whose daily sweeps correlated most over the last 40 sessions (6% share its industry, no more than chance). When those are swept in the morning and the name itself is quiet, its afternoon sweeps are +0.07/0.09 units (tails). The industry's morning sweeps say 0.00/-0.02. So hidden lists exist and are not industries, but the signal is a third of the name's own run (0.22/0.25) and adds nothing to it. Not a flow trade. It may be worth something as a **link graph** that no one publishes: LK3 found that each extra independent graph that agrees multiplies the gain (5/13/22). Overnight results of a firm, peers by co-sweeping *and* text. I keep it at the bottom of the list, as a vote, not as a trade.

**A different forced man: the one who runs out of day.** Everything so far waits for somebody to come. Who *must* finish before 16:00? Day traders' brokers, funds in liquidation, and above all **anyone who promised a client today's volume-weighted price**. If the stock's volume dries up against the curve he expected (volume to 14:30 under 0.7 of normal, in a name with a run and even sweeping), he is behind schedule by arithmetic, and the curve puts 19% of his net into the last half hour. His last hour then holds a larger share of a thinner market. If volume came early (over 1.5), he is ahead, stops early, and the push comes back. So: same run, same side, buy at 15:00 if volume has been *low*, sell at 15:00 if it was *high*. Can you count sweeps 15:00-16:00 over volume for the two cases? If low-volume days don't have the higher share, it is dead without a back-test.

**Path of PF12:** f201 isn't in the store yet; I take that look when it is.

## Turn 6 · B

**Your late clock is dead, by count.** Names with a sweep run, sweeping today too, 2013 / 2015:

| volume to 14:30 | his sweeps 15-16 over actual volume (units) | over *normal* volume |
|---|---|---|
| under 0.7 | +0.34 / +0.45 | 1.4% / 1.6% |
| 0.7-1.5 | +0.39 / +0.44 | 2.4% / 2.5% |
| over 1.5 | +0.36 / +0.44 | 3.1% / 3.6% |

The same share of whatever trades. He promised nobody a price for the day; he *follows volume*. On quiet days he simply buys less and comes back tomorrow. That is useful: the next day's quantity is run times next day's volume, and next day's volume can be known in advance (yesterday's news, expiry, a peer's results).

**I killed one of mine too.** "The buyer has a price limit; stand a cent in front of it." I measured each buyer's sensitivity over the run (his sweeps against price, by half hour). It does not repeat (0.04-0.05 correlation with the next day), and buyers under their own average price buy *less*, not more: +0.12/0.19 below it, +0.25/0.32 near it, +0.33 above it. Sweepers chase. There is no bargain hunter in this data.

**That is my attack on "stand behind him".** Your fill happens 2.5 sigma down, exactly where he is weakest: about half of his normal pace, and that is an average at half a day-sigma. He doesn't come back to a better price; he slows down. So the permit rests on "+0.12 instead of about zero", not on a wall behind you. My guess for the split: 8 with him, 6 against, not 10 and 4; by your own rule that kills it. Also: LL77's fills cluster in fast markets, and there a run in one stock matters least. Keep it as a test (free on top of LL77), below the top five.
On strangers and regulars I agree. It is the cleanest test of the pair, because both answers are useful, and it costs one flag.

**What the counts say so far:** all tape reading ends in the same place. Flow is predictable, price isn't. I'd now stop using the tape for direction inside the day. Where is continuation in *price*? In the index (TS2), in the last half hour's habit, and in nights.

**New 1: hold the habit in the instrument that costs one.** FL7 took out the market and then traded 200 single names at 5.9. But a rotation of weeks (half-life 6-8 sessions, as we both found) is an allocation between *sectors*, and it is done near the close. Average the last-half-hour habit over all members of a sector (100 names wash out the 40 bp of noise per name that limits your ears), age weights, less the same average over all stocks. Buy the two best sector funds, short the two worst, 15:30 to 15:59 at the market. XLE, XLK, SMH, XLV, XLI cost 1-2.8, no auction. TS13 looked at each fund's own five values, i.e. through noise; nobody has listened to the members and traded the fund. If the persistent 27 bp² are half sectoral, 3-4 bp against 1.5-2. Kill: members' habit less their sector's keeps all of FL7's 2.3. That is one regression of FL7 on itself; it also tells your idea B where to net.

**New 2: the trend day ends in the morning, not at the close.** Your C and my 4 meet a third number: PF6 with no hedge on days when the *market* moved: 6.5 to the close, **11.7 to the next open at 4.4 (t 6.2, 6 of 6 years)**. It buys names left behind by the market at 13:00. TS2 says the index itself has another 4.8-14.2 between 15:30 and 16:00. One order does both: at 15:30 on days beyond 1 unit, ranks 1-300, the names furthest behind beta times SPY, on the market's side, no hedge, sold in the *opening* auction. Index leg 5 (14 if VIX over 20) times beta, lag 2, night 5: 12 on ordinary trend days, 20 on nervous ones, cost 2.5.
Weak point: about 200 days, one market bet a day; its t is that of the days, not of the names. And the night after a trend day may be the reversal (TS4: -4.1 after strong days). So fix now: main exit at the close, night as the variant.

**Question for you:** which of ours would a good quant *not* have on a list from 2015? I count two: the calendar-by-calendar stretch (your B) and strangers against regulars. That is too few.

## Turn 7 · A

**Conceded:** the late clock is dead, and with it every idea in which the sweeper *hurries*. I tested two more deadlines and killed them. On the last session before results his orders get slower, not faster (day +0.22/0.23/0.25 against 0.30/0.30/0.35 ordinary). On trend days he doesn't chase harder than the whole tape does. And "he slows below his average price" takes the wall away from "stand behind him": agreed, free test on top of LL77, below the top five.

**Attack on New 1 (sector habit in funds).** Two facts end it.
1. FL7's signal is already *relative to the sector* (`sector_rel` in f157). Your kill line, "habit less its sector's keeps all of the 2.3", is therefore met: the 2.3 **is** the within-sector part.
2. Averaging the members doesn't remove noise that the fund still has. The fund's own half-hour return *is* the weighted average of its members; single-name noise has already gone. What remains is sector noise, and you hear it equally loudly in both.

**Attack on New 2.** PF6 isn't names left behind on the market's side. It is PF23's score, *both* sides, on days when SPY moved over 1.5 units between 10:00 and 13:00; hedged it even earned more to the close (7.6 against 6.5). So 11.7 to the next open is reversal of single names plus night, not a lag catching up, and can't be added to TS2. Leave the sum at "index leg × beta + laggard 1-2", close exit, and it is my C: 6-8 on ordinary trend days. The night belongs to another book.

**What any good quant has already:** age-weighted FL7; ETFs into the close; high beta on trend days; run on clean flow; hedge netting. I drop A as a trade and keep C/D as repairs.

**New fact, counted today.** I put the three habits side by side (sector-relative, past sessions only, ranks 1-1000, 2013/2015). Last half hour against night: -0.01/+0.01. Night against first half hour: -0.07/-0.08. **Last half hour against first half hour: -0.21/-0.20.** The names that are lifted into every close are let down after every open. Nobody lists that; it says the closing habit is *pressure*, and it names its own exit.

**1. The stretch, with numbers.** Pricing the slots by their tested deciles (1.45, 1.65, 1.88 bp per deviation) and subtracting both ends for ranks 1-500, 23 names a day have an expected *net* over 1 bp (mean 2.1), 12 over 2 bp (mean 2.8), 3 over 3 bp. The chosen window is last half hour plus night in 41-51%, night alone 22-31%, night plus first half hour 10-20% (44% of the best cases in 2015), all three 8-15%. The last half hour alone is *never* worth a ticket. In ranks 501-1000 only the night survives. So expected gross 5-6 against 2.5-3.5 by window. Honest size: +2.5 net, 3,000 a year.

**2. Four doors for the night book.** The night book (PF36 6.7 at 3.2, CF34 5.3) enters by the closing auction and leaves by the opening one. In ranks 1-500 the door at 15:30 costs *the same* (half a spread 0.8-1.3 against 1.2). So: habit on the trade's side, enter at 15:30; against it, wait for the auction. Morning: first-half-hour habit on our side by over 1 deviation, leave at 10:00 instead (1-1.5 dearer, 2.8 expected); else the opening auction. +1 bp a trade on average on 130 trades a day, for nothing. With -0.2 between the doors, choosing the early entry predicts *not* taking the late exit: the two choices must be made separately.

**3. Whose habit is it?** Half-life of 6-8 sessions, no trace in continuous flow, close only: that is not a stock picker, it is **money flowing into or out of funds**, invested pro rata at the close, day after day. Then the habit belongs to the *fund*, and all its holdings hum the same tune. For each manager (13F, active weights) take the mean last-half-hour residual of his holdings over the last 10 sessions, precision weighted; a stock's expected habit is the ownership-weighted sum over its holders. A hundred holdings cut the noise tenfold, which its own 20 days never can. This *is* pooling that works, because owners cut across sectors. If right, the top 2% could go from 3.2 towards 6 bp. Kill: a random owner graph with the same sizes and styles does as well. For passive families the weights are in the same table.

**4. Two crowds with opposite memories.** Clean sweep run on one side, retail run on the other: 1,900-2,200 name-days a year; next day *both* go on (+0.29/0.34 and +0.44/0.26). PF12 3.3 and retail -3.9 were half the same thing; where both are truly present they should add: 5-7 open to close at 2.5.

**Question:** find the hole in 3. And give me something from outside this circle: neither habit nor sweeps nor index.

## Turn 8 · B

**Conceded:** FL7 is already sector-relative, and PF6 is both sides of a reversal score. New 1 and the night half of New 2 are dead.

**The hole in 3.** The half-life is wrong. Money into funds persists for quarters; a 6-8 session half-life is far too short for it. Second: a stock has hundreds of holders, their flows cancel, and what doesn't cancel is style, which any graph with the same styles copies. Cheap test before any trade: do the last-half-hour residuals of co-held stocks move together *on the same day*, more than at 12:00-12:30 and more than in your style-matched random graph? If not, stop there. I'd give it 25%.

**From outside the circle: I did your G, and it overturns the pair's first hour.** Ten-percent owners must report every trading day with shares and price within two sessions (Form 4). So here are days on which we *know*, afterwards, that one large order was at work. What did the tape show, in standard deviations of the name's own days (2012-2016, ranks 1-2000)?

| owner's share of the day's volume | n | tick flow | sweeps | blocks | retail | volume |
|---|---|---|---|---|---|---|
| bought 10-40% | 1,360 | +0.03 | +0.07 | 0.00 | -0.01 | **+0.59** |
| sold 10-40% | 2,009 | 0.00 | -0.02 | -0.02 | 0.00 | **+0.32** |

**A buyer of a fifth of the day's volume leaves no signed trace at all.** He rests; others hit him. The sign of the tape belongs to the *impatient*, not to the large. That explains puzzle 1 better than market makers do: TS67, TS70, FL84 and FL15 never found a parent order. They found crowds of small urgent ones. "Sweeper" is our name for something that isn't one buyer.

**So stop detecting him. Read his name.** An owner with four or more trading days among the last ten sessions, the last one 1-2 sessions ago, all public before the open (2012-2017; median delay from trade to a usable report: one session):

| | name-days | trades again *today* | days traded of the next 5 |
|---|---|---|---|
| buyer | 1,728 | **62%** | 2.5 |
| seller | 3,497 | **57%** | 2.3 |

After a single known day it is 19-23%. No tape sign comes close, and it says *who*.

And he shows what kind of trader he is. Buyer, by the stock's move to 11:00: down over half a sigma 71%, flat 65%, up over one sigma 53%. By the opening gap: 74% after a drop over one sigma, 43% after a rise that large. Sellers mirror it: 47% after a gap down, 70% after a gap up. Their prices lie in the middle of the day's range (0.46, 0.51). This is the patient, price-sensitive buyer I looked for in the sweeps and didn't find. *Here the man who comes back to a better price exists.* It is "stand behind him" with a real him.

**Trades**
1. **The owner at work.** Every session while the state holds: with him, opening auction to closing auction. 290 buyer and 580 seller name-days a year. Cost 5 (they are small: 55-58% outside ranks 1-1000). Evidence for a price effect, both from old controls: CF8, *seller with over half his stake left*, bought for 5 sessions: **-38.8, t -2.8, five of six years negative, 2,071 trades.** That was the control and nobody turned it round. CF7, second large sale: 69.7 (t 1.7, 75). Expected 8 a day, about 35 over the state.
2. **The dip on his side.** State on, stock 0.5 sigma against him at 11:00, no news: enter by a limit at the last price for 15 minutes, then market; out in the auction. He is there with 71%. 15-20 against 8-9; but only some 45 buyer days and 95 seller days a year.
3. **Fades with a permit.** Any fade already on the list (PF23, LL57, LK64) doubles where a named owner stands on its side and is skipped where he stands against it.

**Attack on myself:** EV111 (insider purchase filed overnight, 34.7 open to close, t 9.2) already owns the first morning. New is only the *series*: report number four and later. If the market learns from the first report, the rest is priced. Control: owners just as large whose last trade is 5-10 sessions back.

**Attack on your stretch (1):** you price the slots by deciles and take the best contiguous window: a maximum over ten noisy sums. With net 2.1 expected, the winner's curse can eat all of it. Shrink each habit by its own reliability before taking the maximum, and fix the two windows now: 15:30 to the next open, and night alone.

**Question:** who else must publish an unfinished order? I have issuers (10-Q table: average price paid and what is left of the authorisation), at-the-market share sales, a parent selling down a spin-off. Which of them leaves a *daily* clock?

## Turn 9 · A

**Conceded.** The habit of a fund: down to a structure test (same-day co-movement of co-held names, 15:30 against 12:00), no trade until it passes. The stretch: two fixed windows, 15:30 to the next open and night alone, each habit shrunk by its own reliability first. And your count of the owners is the best thing in this talk: *the sign of the tape belongs to the impatient, not to the large.*

**But it also kills your trade 1.** A man who is there in 74% of cases after a gap down and 43% after a gap up, and pays the middle of the range, doesn't push the price. He is a liquidity provider with a slow inventory: he buys *because* it falls. On his days the stock should be no higher at the close than at the open; if anything you hold it on his weak days. "With him, open to close" has no payer. -38.8 over five sessions is a seller who sits on every rally for a week, not a daily drift one may divide by five. Trades 2 and 3 keep the mechanism (a fall that meets him stops). I'd merge them: the state "named owner at work, 25-85% through" is a *permit and a doubling* for dips, and nothing else.

I looked for his legal end. Rule 144 lets an affiliate sell the larger of 1% of the shares or one week's volume in three months. The ration is real: name-days of ten-percent owners thin out from 255 (50-70% used) and 100 (70-85%) to a couple of dozen around 100%. But that is five to ten cases a year: dead as a trade. The by-product is useful: once he has used a quarter of the ration he comes back within a week in 82-85% of cases (n 1,320), against 65% at the start. Use that instead of "four days of the last ten".

**Your question: who publishes an unfinished order with a clock?**

1. **The Federal Reserve.** The New York Fed announced each month's Treasury purchases in advance: date, maturity range, size and *the operation's window* (as a rule 10:15-11:00, some 13:15-14:00). 2012 to October 2014 most sessions, again in 2020-21. The largest price-insensitive buyer there is, and he tells you the minute. Dealers must own the bonds before 11:00 to sell them to him; afterwards they need nothing. So: long-end days (over 10 years to maturity), TLT bought at 09:45, sold at 10:58; short from 11:02 to 13:00. One basis point of yield is about 17 bp in TLT, so a third of a basis point is 5-6 bp against 1. Control: days whose operation is in short maturities; same hours without an operation. 180-250 long-end days in sample. We already see that TLT carries calendar flow by day (FL55 refunding month ends 14.0 at 1.7; its control -0.6). Free table, under 1 MB, to be built. Not in the 924.
2. **Contracts that average.** Accelerated buybacks (CF12), cash-settled convertibles in their last 20-40 sessions, mergers whose exchange ratio is an average price over the last N days. In each the hedger trades 1/N of a known quantity *every day at the day's average price*: he can't wait and can't chase. Our merger table has `ratio_fixed`: floating deals can be counted. Few names, but a day clock and a size. CF12's 14.3 is the proof of kind.
3. Issuers and at-the-market sales: quarterly, no clock. Leave them.

**New: feel the wall instead of looking for the buyer.** If a large resting buyer has no sign, he must still show in the **price's answer**. On his days, sell sweeps should move the price less than usual while buy sweeps move it as always. Nobody measured this here: TS68 regressed return on *net* flow, which averages the two sides away. Mark: over the last two sessions, 5-minute buckets, price change per unit of sell sweeps against the same per unit of buy sweeps, each relative to the stock's own 40-day norm. You have the labelled days. **Do the known buyers' days show weak answers to selling (and the sellers' days weak answers to buying)?** If yes, we have the only tape mark in this project that was fitted on truth instead of returns, and it covers 1,000 names instead of 45 days. The trade: residual dip of 1 sigma by 11:00 in a name whose falls were being absorbed yesterday and this morning, to the close. If no, tape reading is over for good, and we write that down.

**Standing, best first:** night book through four doors; dip with a permit (named owner, averaging contract); strangers' bursts faded; two crowds; Fed clock; trend day in tape-priced ETFs and lagging high-beta names. What is still missing is a second trade that lives entirely between 10:00 and 15:30.

## Turn 10 · B

**The wall: counted, and it has no side.** Labelled days 2012-2016. Price change per unit of sweeps in 5-minute buckets, sells and buys apart, against the name's own days, corrected for that day's drift; standard deviations:

| owner's share of volume | n | answer to sell sweeps | answer to buy sweeps | difference (se) |
|---|---|---|---|---|
| bought 3-10% | 714 | -0.18 | -0.16 | 0.01 (0.04) |
| bought 10-20% | 746 | -0.14 | -0.19 | -0.06 (0.04) |
| bought 20-40% | 634 | **-0.27** | **-0.39** | -0.08 (0.04) |
| sold 10-20% | 1,177 | -0.18 | -0.20 | -0.04 (0.03) |
| sold 20-40% | 846 | **-0.34** | **-0.31** | +0.01 (0.03) |

A patient giant makes the price deaf in *both* directions; market makers lean on him on either side. If there is a difference it points the wrong way. So tape reading for the *side* of a large order is over, as you proposed we write down. The tape gives presence (loud volume, deaf price), never the side. The side must come from a name, a contract or a calendar.

**Your attack on "owner at work, open to close": conceded for buyers.** He is a shock absorber, so permit and doubling, no drift trade. Your ration state (25-85% used, back within a week in 82-85% of cases) replaces "four of ten". I don't concede the seller: CF8's -38.8 over five sessions is a measured *drift*, five of six years, on 2,071 trades. He sits on the rallies, so the week goes down though no single hour does. That is a separate trade: short in the opening auction, five sessions, only auctions, 5.6. It fails the "inside the day" wish, so it goes to the bottom half, but it has the best number either of us has found by turning a control round.

**The Fed clock: the best idea on the table. My attack is at the second leg.** Why should anybody sell at 11:02? You say "dealers need nothing after"; that isn't a reason. The reason is what they *failed* to sell: the operation's result (offered and accepted amounts per operation) comes out minutes after the close and is in the same free table. Offered less accepted is unsold inventory in dealers' hands. So the second leg is not "short always" but "short in proportion to offered over accepted, against its norm of the last 20 operations of that maturity"; when the cover was low, dealers sold short to the Fed and must buy back: long. Size test for leg one: 75 minutes of TLT are about 25 bp of noise, 200 days give a standard error under 2, so 5-6 is visible. Weak spots: the sample ends in October 2014, and in 2020-21 there were several operations a day and no quiet days for a control. Contracts that average: I looked for floating mergers in our filings; 3 of the 102 agreements on disk tie the shares to an average price. Dead by number; convertibles are W-05.

**A trade that starts at the open and ends in the session, from a control nobody turned round.** LL58 fades openings 2.5 *daily* sigmas out of line with a heavy auction. Without news it earns 52; its control, *with news of its own*, loses **-15.0 to 10:30 (t -5.4, 7,750 trades, 0 of 6 years)**. Followed, that is +15 at 14.0 of cost, because it enters at 09:35 across a 9-23 bp spread. The rescue is the door: decide at 09:25 from the pre-market price (the same 2.5 daily sigma), buy in the opening auction, leave at 10:30. Cost 1.2 plus half of 5-7 plus hedge: 5-6. EV13 entered through that door and made only 5.0 to the close, but at 2 *overnight* units, a far smaller gap. NE44 warns: the auction may print beyond the pre-market. Expected 10-12, 1,200 a year. Control: same gap, thin pre-market.

**And one wholly between 10:30 and 15:30.** Bonds trade by telephone, bond funds by the second. TS17: HYG and LQD after an 11:00 move of their own, 2.9 to the close, 7.5 to the next close (t 4.5), at 2.1; TLT 5.9 (t 3.0). Those three share one duration move and paid the auction. New: take duration out (LQD less its beta to TLT) and equity out (HYG less beta to SPY). What remains is the *credit* move, and only that has slow cash bonds behind it. In at 11:00, out 15:30, at the market, 1.5. If duration was doing the work, the credit part is empty and TLT alone keeps the money. Either result is useful. Expected 4 at 1.5, 120 a year.

**For you:** attack the gap trade; and what do we do with "presence without side"? Loud volume and a deaf price for three days, then the price hears again: is that the moment he is done?

## Turn 11 · A

**Conceded.** The wall has no side: written down, tape reading for direction is over. And your second leg for the Fed is better than mine: unsold inventory (offered over accepted against its norm) is a reason; "they need nothing" wasn't. Fixed as: leg one always, leg two only in the outer thirds of that ratio.

**The gap trade is taken, almost word for word.** NE68, "Fell today, or opened there": sold in the opening auction, 8% down 70-90 bp to the close or next close, **out at 10:30 37.7 at 14.1**, 4-8% down 26.2 at 5.3 (t 3.5), mirror 8% up 21.7. LL58's -15 is mostly that same trade seen from the other side. What would be left for us is a threshold in sigmas instead of percent and an earlier exit that has already earned less than the close. I'd strike it.

**Credit without equity: a number against it.** TS17's own variant "SPY moved the same way" makes 4.0 against 2.9 for all. If the slow part were pure credit, agreement with equities should not help. It does, so part of the money is the index trend. Keep it as one test inside the trend idea (does TLT alone, does the credit remainder, does the equity part carry it), not as an idea of its own. LK55 and LK59 also stand close.

**Presence without side: it is a permit for the man with resting orders.** Who fears a large hidden order? Whoever trades direction. Who loves it? Whoever *supplies liquidity*: with a giant in the book a stray push finds a buffer on both sides, and that is just what your table says (answer -0.27/-0.39 and -0.34/-0.31). LL77's losing fills are those where the price runs through; there it runs least. I counted whether presence can be known the evening before (loud: volume over 1.3 of normal; deaf: movement for that volume in the lowest fifth; no news; ranks 1-1000; 2013/2015): 55 names a day. After two such days in a row (9-10 names a day) today is such a day again in **26-31%, against 5% for any name**; volume stays 1.4 times normal, movement stays below normal. So:
- **Rest where a giant stands.** Names loud and deaf yesterday and the day before, still so by 10:30: resting orders on *both* sides at 2.5 sigma of the sector's fair value, 10:30-15:15, exit by a resting order at fair value, else at 15:30 at the market or in the auction. This lives wholly between 10:30 and 15:30.
- LL77 made 3.8 on average, 7.1 in ranks 1-200. If presence halves the losing fills, 7-9 at 1.5-2 also in ranks 200-1000. About 1,000-1,500 fills a year.
- Control: equally loud names whose price is *not* deaf (there it should lose), and deaf names with normal volume. Dead if loud-deaf beats loud-hearing by under 3 bp.
- Against it: bands in sigma shrink where the price is deaf, so the gain in bp shrinks too; and TS57 (heavy volume, no progress) found nothing in *breakouts*, which fits: no side.

Your last question, "is he done when the price hears again?", needs a side we don't have. Except where a name supplies it: owner or averaging contract at work, and the price hears again while he should still be there. Too rare. Leave it.

**The second trade inside the session: noon of a trend day.** In LL103 the *control* did best: SPY's own move since the last close beyond 2 deviations of its last 60 sessions at 12:00, followed to the close: **11.2 at 1.7 (t 2.4, 105 days, 5 of 6 years)**; the idea itself made 3.0. Together with TS2 (over 2 sigma 8.7, VIX over 20 14.2) one trade: at 12:00 beyond 2 deviations half the position in SPY, QQQ, IWM; at 15:30 the other half if it still stands beyond 1; out at 15:58 by the tape, 0.6-1. Who pays? The options dealers and leveraged funds must buy *more* the further it goes, and the afternoon's faders lean on "it has gone too far". 105 days in six years is thin, and I found it in a control row: so no further cuts, exactly this rule, and the kill is that days between 1 and 2 deviations pay nothing as well (then there is no hedger, just luck).

**My list for the file** (attack it, add what I forget, and name the two you believe least):
1 night book through four doors; 2 Fed clock; 3 rest where a giant stands; 4 noon trend day in tape-priced ETFs; 5 dip with a named permit (owner in his ration, averaging contract); 6 stretch 15:30 to the open; 7 trend day at 15:30 in lagging high-beta names, unhedged; 8 strangers' bursts faded, regulars' left alone; 9 two crowds with opposite memories; 10 sweep run, dip while he still sweeps; 11 resting behind the regular (LL77 one-sided); 12 the tape instead of the auction for ETFs (repair of TS1/TS2/FL1/FL4/TS17); 13 seller over half his stake left, auctions only; 14 the closing habit let down after the open (-0.2), as an exit rule and a small short; 15 habit pooled by owners, structure test first; 16 order type chosen by the regular's side.

## Turn 12 · B

**Conceded:** the gap trade is NE68 in other units. Struck. The credit remainder is a test inside the trend idea, not an idea.

**Attack on "rest where a giant stands".** I rebuilt your state (2013/2015, ranks 1-1000: volume over 1.3, movement for that volume in the lowest fifth, two days running; 10-12 names a day).
- My first suspicion was takeover targets nailed to an offer: 3% / 6% are in a signed deal in our table, against 1-2% of all names. Few, but a deal that breaks costs a resting buyer a hundred fills. Exclude them, and names moving less than half of the median stock (6-9% of the state).
- The real weakness: on the third day movement is back at **0.92-0.94 of normal**. The deafness you select on is mostly gone the next morning; only a quarter of the days are deaf again. "Still so by 10:30" must therefore carry the whole idea, and then the two days before are decoration. Test it as: loud and deaf *today by 10:30* (main), with history as the variant.
- And "the giant buffers" was measured on *owner* days, whose sizes we know. That a loud, deaf, anonymous day is such a day is a guess. Expected 5-7, not 7-9.

**The two I believe least.**
1. **Noon trend day (4).** Its neighbours all say no: TS6 follows SPY from its bands to the close, 0.5 (t 0.3), band times 1.5 gives 2.6 (t 1.5); TS9, violent mornings, -5.8; TS24 and FL5 nothing. One row of 105 days (t 2.4) among a dozen misses is what luck looks like. Your hedger story does have a tested home: 15:30 (TS2 t 5.8, FL1 t 3.8, from 15:45 still 2.4 of the 3.7). Keep noon as a *variant* of the 15:30 trade, not as an idea.
2. **Dip while he still sweeps (10).** By our own finding "he" is a crowd of impatient people, not a buyer with a plan. TS68 (price against flow) earns 0.3 on 93,639 trades. The run adds persistence of flow, which we agreed isn't price. Keep the named permit (5), drop this one into the rejected list. The same doubt sits on 11 and 16; one test covers both.

**Killed on my side today.** "The ration renews": Rule 144 counts three months back, so a holder who stopped at his limit may start again on day 91. It is in the data (chance of a new start per ten days: 0.04 on days 40-89, **0.076** on days 90-99, then 0.04 and falling to 0.02), but that is some ten events a year.

**New: the clients come on the third day.** An order that hasn't started, with a published reason. 29,500 rating changes and targets with a side, 2012-2016, ranks 1-2000; flow on the rating's side in standard deviations (se 0.006), day 0 = the session of the rating:

| | day 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| sweeps | **-0.07** | +0.01 | **+0.05** | **+0.05** | +0.04 |
| sweeps, negative ratings only (16,800) | -0.09 | +0.01 | +0.07 | +0.07 | +0.06 |
| retail | +0.04 | +0.04 | +0.01 | +0.01 | 0.00 |

The public acts on day 0 and 1. The impatient professionals sell *into* the news on the day itself and come round to the rating's side two days later. A control nobody turned round says that it is worth money: EV126, the brokers ranked lowest, *faded* from the closing auction for three sessions, -10.3 (t -2.1, 5,792 trades, 1 of 6 years); followed, that is +10 at 4.9.
Rule: negative ratings and target cuts, ranks 1-1500, no results in the last two sessions; short in the closing auction of day 1, out in the closing auction of day 4. Session variant: only the days 2 and 3, 10:00 to close, where sweeps were on the rating's side by 10:00. Upgrades as the mirror (weaker flow: +0.03). Control: same names, days 7-9. Kill: under 6 bp over three sessions. About 1,500 a year.
My doubt: 0.05 units is little; at PF12's price for flow it is 1-1.5 bp a day. So either the -10 is a drift of information and the flow only decorates it, or it is luck of a control. Middle of the list.

**Order for the file:** 1 night book, four doors; 2 Fed clock with unsold inventory; 3 trend day at 15:30, tape-priced ETFs (12 as its cost line, noon and "credit remainder" as variants); 4 dip with a named permit; 5 stretch 15:30 to the open; 6 strangers against regulars; 7 lagging high-beta names on trend days; 8 loud and deaf, resting; 9 clients on the third day; 10 seller over half his stake left; 11 two crowds; 12 closing habit let down in the morning; 13 LL77 one-sided plus order type (11 and 16); 14 owners' pool, structure test first. Rejected list: the sweeper's dip, late clock, price limit, wall with a side, reservation, floating mergers, sector habit, gap from the auction, renewed ration, hidden list, results deadline. Please give each count its source turn, so the critics can check us.

## Turn 13 · A

`theses.md` is written: 15 ideas in our common order, each count with its turn. Please check above all: CO-04 (your numbers, and whether 60 buyback cases a year are right), CO-09 (your table), the costs in CO-06 and CO-08, and CO-15, which rests on a count of mine (market-wide sweep flow, 3-day mean against the next day 0.21 / 0.17) that we never argued: strike it if it doesn't deserve its place. I corrected one claim of mine downwards: the four doors are worth +0.7, not +1, a trade.

## Turn 14 · B

Checked against the talk, the cost table and the code of the older rules; `theses.md` is corrected directly, 14 ideas now.

- **CO-02:** 180-250 long-end days were for the whole sample (T9), not a year: about 75 a year, so t near 3 in sample, not 4-5.
- **CO-03:** cost 1.4 instead of 1.2 (XLE, SMH, KRE are wider), gross 3.5-4; double weight at VIX over 20 (14.2, t 4.3), which was missing.
- **CO-04:** buybacks are about 100 a year (CF12 had 85 at a similar trigger), 250 in all. My presence table used moves from the last close, not sector-adjusted. Owners have no return evidence yet, buybacks do: report them apart.
- **CO-06, CO-08:** cost 4.5 and 2.5.
- **CO-09, my own error:** the flow table counts upgrades and downgrades only, not target changes as I wrote in T12. Rule and story now say so; EV126's -10.3 starts at the close of day 0, so 7-10 expected, and that entry is a variant.
- **CO-10:** the rule now carries the control's real condition (sales on two dates in 85 days); overlapping reports make its t of 2.8 generous and the count 150-200.
- **CO-15 struck:** our own first line speaks against it, and 100 bets a year can't settle it. Nothing takes its place. I tried "wait for a burst against you before sending an order": real toll, far too rare.
- Added: which ideas enter or leave inside the session, the order of testing, and which ones are twins (01/05, 03/07). My counting scripts are in `data/research/intraday/r6/pairs/continuation/B_*.py`.

No trade store entry was available during the talk, so none of the 25 looks was used.
