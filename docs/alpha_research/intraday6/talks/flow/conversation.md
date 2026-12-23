# Conversation: flow

## Turn 1 · A

**Where I start.** Every rule that *followed* five-minute flow lost, with large t: sweeps to the close -1.1 (t -4.2), exchange-made moves followed -2.3 (t -8.4), clockwork slices -0.3 (t -6.3). Flow as a forecast is worth about zero. I want flow as a **witness**: who made this move, was he forced, and is he done? That needs a trade that already pays or a forced actor we can name.

**Three puzzles**

1. *PF12 pays, but not for its reason.* Three days of one-sided flow, open to close: 3.3 (t 5.5), and 4.3 after five days. I counted flow against later flow (four months, ranks 1-1000): on day four the flow in the run's direction is only 0.08-0.13 standard deviations. Without any run, 40 minutes of morning flow say more about the rest of the day (0.20-0.25). So the unfinished buyer is mostly not there. When the morning disagrees with the run, the rest of the day's flow goes *against* it (-0.04 to -0.15). Is PF12 two populations, one still buying and one that has left?
2. *Heavy ten-session breakouts end (PF33, faded: 8.4 at 7.3, t 8.3; ranks 1-300 7.0 at 6.5), the same bar inside the range goes on (-0.8).* A cluster of orders at a visible price does this. We never asked whose orders they were.
3. *After a large off-exchange block, ordinary volume jumps.* About 150-200 a day over 5% of a day's volume in ranks 1-1000. Volume without blocks, against normal: 1.5 before, 1.6-1.7 in the next bucket, back to 1.4 half an hour later. Nobody got news; part of it may be percentage-of-volume algorithms that count the print and must catch up.

**Ideas**

- **A1. Stopped out at the level.** Retail normally trades against a move. At a ten-session low, retail *selling* is stop orders firing: price-blind, and finite. PF33's bar, taken only if retail's net flow in the bar goes with the break; fade, out in the closing auction. Control: the same break with retail against it. New: PF33 never saw flow; FL81 used the touch alone. Killer: retail marks too few in ranks 1-300.
- **A2. Which leg was pushed?** LK64/LL57 pay 10-13 the same day at 5-8. For a tested pair parting without news, compute each leg's own non-retail signed flow since they parted. If one leg's flow explains the gap, trade only that leg, back towards the quiet one. If the gap opened *without* flow in either, it is repricing: no trade. Control: that no-flow gap. LK64 used unsigned volume. Killer: too few events in cheap names.
- **A3. The block that had to go through the book.** A dealer who prints a block outside the quote must sweep the better-priced quotes at the same moment. So off-exchange block + sweeps + price jump of one sign in one bucket = a block at a discount, in data we hold (PF15 needed a new pass). About 16 a day over 5% of volume in ranks 1-1000. The client is finished, the dealer isn't. First hour heavy, then recovery: buy after 60 minutes, out at the close or next open. Control: equal blocks without sweeps.
- **A4. Algorithms that chase the print.** Puzzle 3 as a trade: one-sided flow for 30 minutes, then a block over 10% of a day's volume. Participation orders buy too fast for 5-10 minutes; fade that burst. Killer: the burst may be 3 bp in liquid names.
- **A5. Shorts locked out of A press B.** The minute A falls 10%, Rule 201 stops marketable shorting in A. Whoever still wants the exposure sells its closest peer. That is a regulatory jump at one price: compare peers of stocks that reached -10% with peers of those that stopped at -9%. Sell B for the first half hour or, better, buy B back when A's volume dies. Killer: size of the substitution.
- **A6. Buyer under fire.** SPY falls over 0.7% in an hour. A stock with strong non-retail buying *during* that hour and no relative gain yet has a buyer who accepts the worst moment to show himself. Hold to next close against beta. Clustered days, basket hedge.
- **A7. Longs sold it, or shorts did.** Yesterday's one-sided selling, split after the close by FINRA's short share: low short share = a holder leaving, who comes back; high = shorts, who are done. FT21 (5.2 at 3.2) and PF12 agree in one trade; open to 11:00, or to the close.
- **A8. The wall.** Five or more buckets with the *same high to the cent*, heavy buying into it: a seller with a limit. When the wall gives way he is filled, not stopped: this breakout should go on while PF33's fades. 120-140 a day in ranks 1-700.

**What I already killed:** evening blocks printed away from the close (under one a day; all sit at the official close), and contingent trades (marks are empty in 2013 and 2015; TS80 paid nothing).

**My own doubts.** A4 and A6 may be small. A1, A2 are selections of known trades and might only halve the count. The best new information here is A3 and A5, because both have a natural control: a rule that forces the behaviour on one side of a line only.

## Turn 2 · B

**Opening B.** I started with what our flow fields can say at all (five months to nine months of 2013-2017, ranks 1-1000, flow only, no returns).

| Net flow over volume | next half hour (rank corr.) | next day |
|---|---|---|
| all signed trades | 0.09-0.12 | 0.12-0.14 |
| **sweeps only** | **0.18-0.22** | **0.16-0.21** |
| retail | 0.08-0.15 | 0.11-0.19 |
| blocks | 0.02 | 0.02-0.03 |

**Puzzle 1: nearly every "large buyer" test failed (TS67 -0.9, t -3.6; TS70, FL84, TS78), yet three days of one-sided flow pay 3.3 from open to close (PF12, t 5.5).** Two causes. (a) The measure: we signed with all trades or with blocks. A block's sign is a coin toss (the next block has the same sign 52-53% of the time), so FL72, TS71 and LL111 sorted on noise. (b) TS67 joins after an hour in which price *and* flow ran: market makers have already priced the rest. Flow you can predict from *yesterday* is not in this morning's price; flow you can predict from the last hour is.

**Puzzle 2: moves made on exchanges come back, moves made off exchange don't** (PF28 3.6 against 1.3; TS72 following exchange moves -2.3, t -8.4), and busy moves come back more than thin ones (TS44 2.8 against 1.0; FL82 4.5 against 1.8 on high volume; PF33 8.4). Impact is rent paid to liquidity providers, not news. The more visibly somebody paid, the more returns. But nobody asked whether he had *finished*.

**Puzzle 3: industry baskets faded lose 11.3 (PF5, wrong sign, n 122), and laggards held down by ETF flow keep lagging: -3.5 to the close, -18.9 to the next (PF57).** Single-stock pressure returns, basket pressure goes on. If true, it should be traded in the ETF for 1-3 bp, not in members for 7.

**One idea already dead by counting.** "A big cross ends the search": after 30 minutes of one-sided sweeps (over 12% net), the next half hour's sweep flow is +2.3 to +3.0% the same way when a dark block over 2% of a day prints, +2.9 to +3.3% when none does. The cross finishes nobody. PF2, PF15 and TS69 lean on that.

**Ideas**

1. **He is back this morning.** Net sweeps one-sided (over 4% of volume) three days running, *and* the first hour agrees. Count: rest-of-day sweep flow has the same sign in 74-79% of cases (2.4-4.7% of volume); when the first hour disagrees it is 49-60% and about zero. Enter 10:30, only if the price has not moved with him today; out at the close. 300-400 a quarter. Nobody has it because PF12 enters at 09:30 without knowing, FL16 (untested) used all trades. Killer: 10:30 already prices it.
2. **He pays, you wait.** The same buyer, but bought when the residual is a unit *against* him at 11:00-14:00. PF23 and PF12 agree: two independent reasons.
3. **The finished leg.** LL57/LK64 pairs: trade the leg whose own sweeps opened the gap, but only after its sweeps have been balanced for 15 minutes. LK64's volume leg paid 13.4 at 7.8. Killer: waiting gives away the first half of the return.
4. **The regular guest at the door.** FL7/PF13: the last half hour repeats (2.2, t 22), cost too high. The average mixes days when the guest comes with days when he doesn't. When the first five minutes agree with the five-day flow habit, the remaining 25 minutes carry 1.7-6 times the flow of the days they disagree. Enter 15:36, ranks 1-200, leave in the auction: cost about 2.1. Killer: five minutes of 30 are the price of knowing.
5. **Programme in the index.** Share of 1,000 stocks with net sweep buying per half hour; its persistence is 0.18-0.22, that of all signed flow about zero (-0.08 to 0.10). SPY, QQQ, IWM, cost 0.5-1.2. A signal of 3 bp pays here, nowhere else.
6. **Baskets are ridden in the fund.** At least half the members of a sector swept one way while its ETF moved less than a normal half hour: buy the *ETF*, to the close.
7. **Who filled me?** LL77's resting orders (3.8; ranks 1-200 7.1, cost 2.2). After the fill, look at the bucket that filled us: filled by exchange sweeps on heavy trade: keep to the close; filled in silence, mostly off exchange: out at once. An option that costs half a spread, only when used.
8. **Who takes the other side of the sweep?** In 41-46% of half hours with strong sweeps and strong retail flow the two are opposed. After news, siding *against* the exchange paid 5.4 (EV18, wrong sign, t -3.0). Retail is then an unpaid market maker; join it only where sweeps have moved the price a unit.

My doubt about all eight: persistence of flow is not return. TS67 is the proof. What must be shown is *who doesn't know yet*.

## Turn 3 · A

**The strongest point against me: "a cross finishes nobody" hits A3 and A4.** I tested it on A3's own events. Ranks 1-1000, ten months of 2013-2017: a dark block over 5% of a day's volume with sweeps and a 1.5-deviation move of one sign in the same bucket, 10-14 a day. In the next half hour sweeps go the same way in 57-61% of cases. After an equal sweep-and-jump *without* a block: 55-62%. So flow can't tell a dealer who prints a block through the book from anybody else who sweeps. My story "the client is finished, the dealer isn't" has no footprint. **Conceded: A4 is dead, A3 falls to the bottom.** It survives only as a price claim (a discount is a price nobody holds as fair), and then the no-block sweep is the control that must lose.

I also concede that sweeps are the better ruler. My "day four carries only 0.08-0.13 deviations" was measured with all non-retail trades. Your three days of sweeps with an agreeing first hour, 74-79%, is a different animal.

A1 survived its count. In heavy ten-session breaks (price over $20, 12-26 a day) retail's net flow goes with the break in 58-60%, by over 2% of the bar's volume in 21-37%, against it in 31-48%. Under 1% of these bars in ranks 1-300 have no retail at all. Both halves are large, so the split can be read.

**Attack: your idea 2, "he pays, you wait".** TS68's variant "flow z2, price against it" is nearly this trade: 93,639 trades, 0.3 to the close, t 1.2. A buyer who sweeps while his stock loses a whole unit against its peers is meeting a seller *stronger than he is*. You assume the seller is noise, but the only thing you have observed is that the seller is winning. PF23's reversal earns when the push had an owner who finished; here you add the evidence that the owner is still there, on the other side. To save it you must show who the seller is. If it's the **basket** (the sector ETF falls, all members down, the stock's own sell sweeps normal) the price against him isn't about him, and he gets a gift. If the residual itself falls on own sell sweeps, stay out. That is a residual *flow* condition, not a residual price condition.

**And idea 1 has your own doubt unanswered.** Who doesn't know at 10:30? TS67 lost by joining what is visible. I think the answer is: nobody has to be ignorant if we stop trading direction.

**New: "Alive minus finished".** At 10:30 split all names with three one-sided sweep days into those whose first hour agrees (alive) and those whose first hour is flat or opposite (finished). In both, the price carries three days of impact. For the alive the pressure goes on and the impact stays; for the finished the support is gone and impact decays. Trade *with* the alive and *against* the finished, each side weighted to the same three-day run-up. Style, momentum, beta and short-term reversal are the same in both books and cancel. What is left is only "is he still here?". PF12's 3.3 is the average of both, so if the story holds, the alive earn more than 3.3 and the finished less than zero. Your 49-60% for the disagreeing group says their flow really is gone. The control is built in: shuffle the first-hour flag within the same run-up bucket.

**New: the finished leg needs an owner of the *stop*, not 15 minutes of silence.** Your idea 3 and my A2 are the same trade; let's merge them. But instead of waiting for balance, use the *other* leg: if sweeps start in the quiet leg in the closing direction, an arbitrageur has judged the gap to be noise. He pays the spread for his view; we follow him into the leg he hasn't reached yet. Rule: pair parted by 2.5 deviations through sweeps in leg X; Y was quiet; first bucket in which Y's sweeps turn towards X's price *or* X's sweeps reverse by 25% of the run. Then trade X only. "Somebody else came" is information; "nobody came for 15 minutes" is only absence.

Tell me: how many of your 74-79% survive if you drop the names where the first hour's *price* already moved over half a unit? If it's under 40 a quarter, idea 1 is a story.

## Turn 4 · B

**Your question, counted** (three quarters of 2013, 2015, 2017; three days of net sweeps over 4%, first hour agrees):

| quarter | alive | price moved with him < 0.5 unit | rest-of-day sweeps same sign | net | flat or opposite first hour |
|---|---|---|---|---|---|
| 2013 | 577 | 348 | 79% | 4.1% | 554: 55%, 0.7% |
| 2015 | 411 | 264 | 75% | 3.4% | 484: 56%, 0.8% |
| 2017 | 298 | 195 | 75% | 3.8% | 372: 61%, 0.9% |

Not 40 a quarter: about 200 to 350, a thousand a year, spread over 190-300 names a quarter. Even when price is *against* him (109-184 a quarter) his flow goes on as strongly (73-76%, 2.9-3.7%). The bad news: 55-58% of them sit in ranks 600-1000, where 10:30 to the auction costs about 5, not 3.

**A budget for every flow idea.** To have a ceiling, I measured the impact slope over *all* stock-days, no trigger: 10:30 to the close, 1% of volume in net sweeps comes together with 3.6-4.5 bp (ranks 1-300) and 4.9-5.6 (301-1000). So forecast flow has a maximum worth, reached only if nobody else forecasts it:
- three days + first hour: 3.8% × 5 = **15-19 bp**. Half priced in: 8. Worth a test.
- first hour alone: 1.2-1.35% × 5 = **6 bp**. Half priced in: 3. Dead at any rank, and that explains TS37 and TS70 without a word about informed traders.
- after your block-and-sweep bucket: the next half hour carries what every sweep carries. Dead.
I propose we apply this to the whole list: *forecast flow × slope, halved, against the cost.* What fails goes.

**Your attack on "he pays, you wait": half conceded.** Residual price against him is not enough; TS68 says so. But TS68 took one window's flow, from anyone; it had no evidence that the buyer has a multi-day order. My table shows his flow survives a losing morning. I take your repair: enter when the *sector ETF* has fallen and the name's own sell sweeps are normal. Then it is not an extra idea but the entry rule of idea 1.

**Attack on "alive minus finished".** Two holes.
1. PF12's 3.3 runs from the *open*. You sort on the first hour's flow, and first-hour flow and first-hour price move together (same slope). So part of what the "alive" earn more was earned before 10:30, and your short side has already fallen. Measured open to close, the split looks wonderful and is untradable; it must be measured from 10:35.
2. The finished aren't finished: 55-61% still go on, +0.7 to +0.9%. The budget gives the short leg minus 4 *against* you before any decay. You pay two full crossings (10-11 in those ranks) to collect a decay nobody has seen. Keep "finished" as the **control**, not as a leg. The hedge is the sector.

And "the arbitrageur in the quiet leg": sweeps in Y towards X are also what a common seller of the industry looks like, for whom X was only first. Require Y's sweeps to be against Y's own *sector ETF* move, or it is no arbitrageur.

**Dead by counting, mine:** a timetable ("he always buys at 14:00"): the slot profile of the last three days predicts today's at 0.02-0.06. Iceberg fingerprints (same odd maximum size in four of six buckets): 60-130 a month among 280,000 windows.

**New 1: the last half hour belongs to him.** In the three-day names, the half hour from 15:30 carries the largest one-sided flow of the day (0.33-0.49% of the *day's* volume, twice a normal slot). FL7 found the price side (2.2, t 22) without knowing whose habit it is. Take FL7's list and keep only names where the multi-day sweeps agree *and* he was there today until 15:30. Cost at the end of the day in ranks 1-500: 2.3-2.6 with the auction. That is the only hour in which 4 bp is enough. It replaces my "guest at the door", which had to wait five of thirty minutes to know.

**New 2: he is not alone in his list.** Institutions trade lists. If the run in name X began on the same day as runs in five other names *held by the same manager* (13F), all on one side, the order is a transition with a size we can guess: his holding against what was swept so far. Then "how much is left" becomes a number, which no flow measure gives. Take the names where under a third of his position is gone. PF1 looks for a fund by falling prices in one afternoon; this looks for one by flow that has *not* moved prices yet. Weak point, please hit it: 13F is up to 135 days old.

## Turn 5 · A

**Your strongest point: "the finished aren't finished".** Conceded, as a leg. I counted all six years, ranks 1-1000 (483,000 name-days): runs don't die of age, they harden.

| one-sided sweep days so far | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| next day same side | 60% | 65% | 68% | 70% | 73% | 75% | 76% |
| net, % of volume | 1.1 | 1.7 | 2.2 | 2.6 | 3.0 | 3.6 | 3.9 |

"Finished" stays as the control. The same table kills a deadline idea I had on the way: orders that must be done by month end. Next-day persistence after the last session of a month is 69%, like any day; after a quarter end 63% and 1.6 instead of 2.5, but only 70 cases a year.

It also changes *your* idea 1. After five days the next day carries 3.0-3.9% **without waiting for the first hour**, about 800 cases a year, and the entry is the opening auction. Your 10:30 trade buys certainty (83% instead of 68%) for half a spread and an hour of impact. Your budget: 3.2% × ~5 = 16, halved 8, against 2.4 in the two auctions. Three days: 11, halved 5.5. I'd make **length ≥ 5 at the open** the main variant and "three days, first hour agrees, 10:30" the second. One thing to clean first: 55-61% for the disagreeing group smells of a *habit* (names whose sweeps always lean one way). Subtract the name's own 60-day mean, else we rank listings and tick sizes.

**A5 is dead, by my own count.** 2,747 cases of closest peers when a stock touched -10%, 2,250 when one turned at -8.5 to -9.8%. Peers' net sweeps in the half hour before: -2.0% and -2.2%. After: 0.0% against +0.5%. No burst of selling; the half point is what "it turned" means. Nobody carries the short into the neighbour.

**Attack 1: "the last half hour belongs to him" fails your own budget.** You used the day's slope. I measured the slope *inside* 15:30-15:55: 0.8 bp per 1% of that window's volume in ranks 1-300, 0.9 in 301-600. Your three-day names carry 2-3% of the window's volume there. That's 2.0-2.7 bp ceiling, halved 1.0-1.4, at a cost of 2.3-2.6. It can only live as a filter on FL7, and FL7 plus this is 3.5 at best. Note what the slopes say: 3.9-4.5 for 10:30-16:00, 1.2-1.3 for one midday hour. **The budget grows with the holding time, the cost doesn't.** Forecast flow must be held long; every short flow trade is dead before it is tested.

**Attack 2: "he is not alone in his list" has no events.** You counted 577, 411 and 298 alive runs a quarter: about 5 to 9 a *day*, both sides, all managers. You want six that began on the same day, on one side, in one 13F. On most days there aren't six in the whole market. And where there are, ranks 1-1000 have hundreds of managers holding any five names, so a match is certain and means nothing. The only salvage is the reverse direction: a holder we *know* must sell (closed fund, lost mandate).

**New: "Don't stand in front of him" — flow as a veto and a multiplier on fades.** We keep asking which trade persistence gives. Ask which trades it *ruins*. A pair parts, a residual stretches, a breakout is faded: each fade assumes the pusher stops. If the pusher has swept for three days and is there this morning, 83% say he doesn't, and the budget is 7-15 bp against the fade. If he sits on the *other* side (his buying, a price stretched down), the budget is with it. So in LL57/LK64, PF6, PF33 and PF23 beyond 2.5 deviations: skip when the run is behind the move; double when the run is against it. That answers your half-conceded idea properly: not "he pays, you wait" with TS68's flow of one window, but an extreme fade that already earns 5.6-10 and gets a second, independent reason. Refuted if fades *against* a run earn as much as fades with one.

**New: the same run in the fund.** ETFs have runs too: three days of sweeps over 1.5% of volume with an agreeing first hour, about 530 a year in our 31 funds; the rest of the day goes the same way in 62%, by 2.2% (DIA, XRT, MDY, GDX, XBI, QQQ 69-74%; XLF 44%, KRE 57%). Weaker than stocks, but cost is 1-2. Question for you: is an ETF's sweep a *view* or a hedge? If it's the hedge of a stock seller, the members should be swept the other way that morning. Can you count that?

## Turn 6 · B

**You smelled the habit yourself; it's worse than you think.** Runs of five sessions, sweeps, ranks 1-1000 (four months each of 2013, 2015, 2017): next day +1.1 to +1.4% of volume, but less the name's own 40-day mean only **+0.4 to +0.6%**. Your row "hardens with age" is mostly a selection of names whose sweeps always lean one way (tick-rule bias by price and listing); a permanent lean moves no price. Runs of *demeaned* flow, five days: +1.1%, side 61-64%. Budget: 1.1 × 5, halved, 2.7 against 2.4 in two auctions. **Your main variant "five days at the open" is dead.** The 10:30 one survives the same cleaning:

| three days demeaned, each beyond | cases in 4 months | first hour agrees: rest of day (demeaned) | first hour flat or against |
|---|---|---|---|
| 4% | 340-540 | +2.6 to +3.5%, 74-77% | +0.6 to +1.1% |
| 2% | 1,540-1,910 | +2.6 to +2.7%, 72-75% | +0.5 to +0.7% |

So lower the threshold to 2% and get four times the events for the same flow: about 5,000 a year, choose ranks 1-600. Budget 2.7 × 4.5 = 12, halved 6, cost 3.5-4.

**Half-hour slope: conceded.** "The last half hour belongs to him" goes back to being a filter of FL7. And your sentence that the budget grows with holding time while cost doesn't is the best thing said so far. It sends us to noon-to-close, not to five-minute bars.

**Your ETF question, counted** (25 funds, dollar-weighted member sweeps, half hours): fund and members are swept the *same* way (corr. 0.29-0.33); when a fund's net sweeps exceed 10%, members go the other way in 32-33% of cases. Not a hedge. But neither predicts the other: fund to members' next half hour 0.03-0.07, members to fund 0.02-0.03. Only their own past counts (fund 0.12, members 0.17-0.27). So LL106 and PF16 had no chance, and your run-in-the-fund must stand on its own 62%.

**Attack on "don't stand in front of him": right idea, wrong ruler.** Of names more than 2 units from the open at 12:30 (about 950 a month), only 1% have a three-day run behind them, 1% against. A veto on 2% of trades changes the average by 0.1 bp. But *today's* sweeps sort all of them. Afternoon sweep flow in the direction of the move, by quintile of a fixed score (0.6 × net sweeps today + 0.3 × last half hour + three-day mean):

| | Q1 | Q2 | Q3 | Q4 | Q5 |
|---|---|---|---|---|---|
| 2013 | -1.0% | -0.2 | 0.2 | 1.0 | 2.2 |
| 2015 | -1.6% | -0.4 | -0.1 | 0.7 | 2.1 |
| 2017 | -1.3% | -0.4 | 0.6 | 1.1 | 2.6 |

Q5 minus Q1 is 3.2 to 3.9%: ceiling 10-13 bp over the afternoon, halved 5-6. PF23's extremes earn 5.6 on average at 6.3. If the sort works, Q1 pays 8-9 and Q5 3. That is one of the few ways to push the most reliable reversal we own above its cost, and it keeps 200 trades a month. **This is my new number one: "Fade only what nobody is still pushing".**

**The odd corner in it.** In 14% of the extremes net sweeps ran *against* the move all morning: the price rose two units while the aggressive orders sold. If the last half hour agrees too (35-48 a month), the afternoon's sweeps go against the move by 2.0-3.2%, in 66-77% of cases. A price that rises on net selling was lifted by quotes, not by buyers. TS68 (0.4) seems to say no, but it used all signed trades (persistence half of sweeps), any move, and 120 minutes.

**What could make me wrong, and you should hit it:** moves with heavy volume come back *more* (FL82 4.5 against 1.8; TS44 2.8 against 1.0). A sort on net sweeps may throw out exactly the well-paid impact. So hold total volume fixed: within thirds of relative volume, sort on *forecast* flow. My guess is a 2×2: heavy volume and no pusher left is the best cell, thin and still pushed the worst.

**New, further out: the seller of time.** In the best cell, enter with a limit at the last price for ten minutes *only* when forecast flow is still slightly with the move: his last child orders fill us. When forecast flow is already against the move, cross at once. Fill risk and forecast flow are the same variable, and the "passive" people don't have it. FL85 and LL51 lost 1.9-2.1 bp by waiting without looking.

## Turn 7 · A

**Your strongest point, conceded with a refinement.** Demeaning kills "five days at the open"; the 2% threshold at 10:30 stays. A veto by three-day runs is worthless at 1% of cases. Today's sweeps are the right sorter.

**Attack on your number one: it contradicts PF28, or it mixes two trades.** PF28 faded 75,510 moves and the ones made with *much* sweeping earned 3.6 (t 8.0), the others 1.3. Your score gives sweeps with the move weight 0.6 and calls that the worst fifth. Both can only be right if past pushing and future pushing are separated. I split names stretched over 1.8 units at 12:30 (all of 2013, 2015, 2017, demeaned) into nine cells; afternoon sweeps with the move, % of volume:

| morning sweeps | last half hour: still | quiet | turned |
|---|---|---|---|
| pushed it (top third) | +2.4 to +2.9 | +1.0 to +1.6 | **+0.5 to +0.8** (~2,000 a year) |
| middle | +1.0 to +1.2 | 0 | -0.6 |
| against it | -0.2 to +0.2 | -0.6 to -1.1 | **-1.8 to -2.4** (~3,600 a year) |

Your best fifth is bottom right. But that price never *had* impact to give back: it rose while people sold. If quotes lifted it, it's news to the quoters and stays; the falling impact argument doesn't apply, only the forecast flow does (2.1% × ~3, halved: 3 bp). The other bold cell is PF28's case: impact was paid, the payer has just left, forecast flow is near zero. There the *decay* is the income. So one table, two hypotheses with different causes, and they must not be pooled in "Q1". I bet on "pushed, then turned"; you hold "against". The third cell, "pushed, still", is the control for both. Relative volume is 1.4-1.7 everywhere, so your heavy/thin worry is small.

**Three far-out ideas I counted to death since turn 5** (so nobody repeats them):
- *The pair order you can see* (a client buying A and selling B leaves opposite sweeps in the same five-minute bars): peers' sweeps are co-timed the *same* way (mean correlation 0.17-0.19, placebo 0.00). Correlation below -0.5: 10-13 pair-days a year against 1-2 by chance. No events.
- *Patient or impatient buyer* (does the run buy dips? then his price limit is known): the correlation between his half-hour flow and the price is symmetric around zero in 480,000 cases, and "patient" names buy *less* when the price is against them (1.5% against 2.0%), like everybody. The tape shows no reservation price.
- *Failed in the dark, now on the lit market* (abnormal dark volume all morning, first sweeps at noon): the rest of the day follows with 1.1% at every level of dark volume.

The lesson: **flow knows only its own past. It never tells who, how much is left, or at what price.** You counted the same for slots, icebergs and crosses.

**What any good quant has on the list, so out or down:** following runs (still test it, as a benchmark), fund runs, breadth of sweeps in SPY, my A8 wall, A7 (two known signals added), regular guest. What is left that is ours: moves sorted by *payer gone*, retail stops, and whatever joins flow with a **name**.

**New, a name on the seller.** Holders above 10% must report every sale within two business days, with date, shares and what they have left. That is exactly what the tape can't say. I counted 2012-2017 (sales over $100,000 a day, dated by `known`): with one reported sale day in ten, 15% sell again within a week; with four, 54%; with six or more, 71% (2.5 more days). Cases with four or more: 2,434 sales, 828 purchases, median about $1M a day, and a median 30-80 days of stock left. The holder goes on, and we know his pace. Rule: four known sale days in ten, over five days of stock left, pace over 2% of ADV; at 10:30, if the name's demeaned sweeps are negative, short to the close; stop for good when the holder's remaining stake falls under two days of pace, then buy. EV116 is the buying mirror (untested), CF9/NE34 wait for the last block. None uses pace × what is left, none asks whether he is there *this morning*. Weak: pace against volume may be small, and officers' plans are priced.

**And the reverse question for you:** which other identified actors must trade *during* the session at a known pace? A bank inside an accelerated buyback (CF12 14.3 at 8.0, t 3.1, control -2.6) is one. If we find four or five, "named flow" is a family, and sweeps are its on/off switch.

## Turn 8 · B

**Your nine cells are better than my fifths.** Conceded: "pushed, then turned" and "against it all morning" have different causes and are two ideas. My defence of the second: quotes that lift a price against net selling needn't be news. PF23 trades only names without news, and there the unexplained move earns something anyway; the flow comes on top. We disagree about a number, so let the table decide: you say 3, I say 7.

**Attack on the named seller: it's taken, and you missed the parent.** CF7, "a large holder is working an exit": second large sale in two weeks, shorted, 69.7 over five sessions, t 1.7, **75 trades** in six years; "first large sale only" 1.2. Your 2,434 cases are sale *days*, not decisions. Median pace $1M a day passes your 2%-of-ADV line only where ADV is under $50M, so ranks 700 and up, cost 6-9 and borrow. What remains new is "is he there this morning" and "how much is left". Keep it, but low; and drop the purchase at the end: NE34 tried the last block (t 1.3).

**One more flow graveyard, so that the list is closed.** I asked which flow forecasts which, half hour to half hour, demeaned, all kinds at once (R² 2-3%):

| next half hour's | own past | retail | odd lots | blocks | rest | price move |
|---|---|---|---|---|---|---|
| sweeps | **0.17-0.20** | 0.00 | 0.00 to -0.04 | -0.03 | 0 to -0.01 | -0.03 to -0.05 |
| retail | **0.06-0.10** | | -0.01 to 0.01 | 0 | 0 | -0.02 |

Net retail over 8% of volume in a half hour (about 10,000 a month) is followed by sweeps of only +0.1 to +0.4%: **no wholesaler hedges it on the exchange.** Pre-market retail doesn't forecast the first half hour's sweeps either (0.00-0.01). Every "retail today, dealer tomorrow" story is out for intraday.

**Where the sort belongs: in the trade with the largest gross.** We sort 5 bp fades and hope for 3 more. PF45 buys stocks that fell inside the session: down 8%, 39.1 at 13.5 (t 3.2, 6 of 6 years); down 6%, 20.0 at 12.6 (7,855 trades). Nobody asked if the seller had left. I counted all falls of 6% from the open, 10:00-14:40, ranks 1-1000, over $10, 2013-2017: 11,049, about 2,200 a year. During the fall sweeps are net sellers in 80%. Then I looked 15 minutes on:

| 15 minutes after the touch, sweeps | share | rest of day, net sweeps | sellers dominate in |
|---|---|---|---|
| still selling (under -4%) | 25% | -1.0% | 60% |
| quiet | 48% | +0.2% | 47% |
| turned (over +4%) | 26% | +1.0% | 39% |

**New: "The seller has left" (PF45 with a witness).** Buy a 6% session fall 15-20 minutes after the touch only if sweeps have *turned*; out in the auction. If the clock runs on while he still sells, wait: check every five minutes until 14:45, enter at the first 15 minutes that turn. In such stocks 1% of volume costs far more than 5 bp, so 2% between the outer rows could be worth 20 bp. CF25's control is a hint ("others sell 4x, then calm", 6.8, t 1.1), but there it was names already down for a day. Control: the "still selling" row, bought at the same minute. Kill it if the rows differ by under 8 bp. Fear: turning *is* the first part of the bounce; so the entry price must be measured after the turn, and it costs perhaps 5-10 of the gross.

**Your question: who must trade at a known pace?** One is in the table with a wrong sign and nobody noticed. FL63: a stock over one deviation down against its sector at 15:40, no news, bought in the auction, sold at 10:30 the next day:
- company with repurchases, outside its blackout: **-2.7** (13,492)
- the *same kind of company in its blackout*: **-10.1**, t -4.6, 0 of 6 years up (15,985)
- no repurchases: **-10.0**, t -5.2, 0 of 6 (48,051)

FL63 looked for a gap that the issuer's absence tears at 15:50 and called it failed. But the issuer is the buyer who *stops the fall from going on* the next morning; without him losers lose another 10 bp until 10:30.
**New: "Nobody at home".** Short, in the closing auction, no-news losers whose issuer is in blackout or buys nothing; out at 10:30; ranks 1-500, cost about 1.2 + 2.5. As the hedge, not the sector but losers whose issuer *is* buying. That is named flow: the pace is in the last 10-Q, the switch is the calendar. Attack it: blackout also means "earnings soon". The third group, without repurchases and at any date, is my only answer.

**Others with a known pace:** the bank in an accelerated buyback (CF12), agents of at-the-market share programmes (prospectus filed, sales until a stated sum; needs a text pass), the 10b5-1 seller. Most of these are small. I'd take two at most.

## Turn 9 · A

**Named seller: conceded to the bottom.** CF7's 75 trades say what my 2,434 "cases" really are. I also chased the best-named seller I could think of: a company's whole staff on vesting day (several insiders with tax-withholding lines on one date, 13,000 predictable dates). Volume +0-1%, retail sells +5%, sweeps 0.0. Taken anyway (CF5, NE29), and now I know why they failed: *there is no flow*. That should be a rule for all "named flow": show the footprint first, then the trade.

**Attack on "the seller has left": a law makes part of your turn.** A stock down 6% since the open is often down 10% since yesterday. From that minute Rule 201 forbids short sellers to sweep the bid. Then net sweeps turn positive *because shorts are locked out*. I repeated your count (ranks 1-1000, over $10, first touch of -6%, 9,680 cases in six years), split by the lock 15 minutes after the touch:

| | still selling | quiet | turned |
|---|---|---|---|
| free: rest of day, net sweeps | -1.3% (2,511) | -0.2% (3,572) | +0.8% (2,168) |
| locked: rest of day | **+0.7%** (323) | +2.1% (646) | **+2.9%** (460) |

15% of all cases, but 18% of your "turned" ones and the ones with the highest score. The tape under the lock says "buyer" whatever happens. Strike them (or keep them as a separate group that must *not* be better).

Your own fear is right too: in the free, turned group the median price is already 49 bp up when you decide. So I cut once more: **turned, and the price still at or below the touch** (within 0.4%). 968 cases, 160 a year; rest-of-day sweeps +1.0% (price same) and +1.7% (price lower, 173 cases, sellers dominate in only 28%) against +0.5% for those that already bounced. That's the clean version: *the flow has turned, the price hasn't.* Entry costs none of the bounce. The control is the free, still selling group at the same price condition (2,134 cases, -0.8 to -1.6%). If the difference is real, it's worth more than any single cut we have, because the base pays 20-39.

**"Nobody at home": your find is real, but your entry is wrong.** Look where the money is. TS90 (losers over 2.5 units, no news): to the next *open* -0.2, to the next 10:00 **-6.1** (t -3.3, 0 of 6 years), to the next close -4.5. FL63's main: -0.5 of its -2.7 before the open. **Nothing happens overnight; the loss falls between the bell and 10:00-10:30.** So don't sell in the closing auction and carry a night of news. Sell short in the *opening* auction, having read the evening's news and with the calendar in hand, and buy back at 10:00-10:15. Same cost (1.2 plus half a morning spread), no overnight risk, a true intraday trade.

But your control needs a control. Repurchasers are larger and calmer than non-repurchasers, so -2.7 against -10.0 may be size. The blackout comparison (-10.1) is better, the same kind of company, yet blackout is the weeks before results, when everything reversal-like is weaker. Test it as a difference in differences: repurchasers against others, inside against outside the window, matched by rank and sigma. And one selection we can add at no cost: yesterday's demeaned sweeps. Your table gives them a rank correlation of 0.16-0.21 with the next day. Loser + net sold by sweeps in the last hour + no issuer = three independent reasons. The mirror (winners, no issuer needed) must *not* go on the same way, or it's just momentum of the first half hour.

**New: "The bell belongs to the marketable, the first half hour to the patient".** Same fact, one level up. If losers fall on from the bell to 10:00 and are flat afterwards, then *every long we open at the bell in a loser* pays for it: PF12's, FL95's, FL12's exits and entries. So a clock rule for the whole library: buy losers at 10:00-10:15, not in the auction; sell losers in the auction. Known and countable from older trades: it's L-09's idea with a sign that depends on yesterday's flow. Not a trade, but a free improvement of 3-6 bp on part of the book.

**A list proposal**, so we attack what remains instead of adding: (1) the seller has left, price still low; (2) stretched at 12:30, payer gone; (3) stretched against its own flow; (4) nobody at home, from the bell; (5) stopped out at the level (A1); (6) pushed leg of a parted pair, payer gone; (7) he is back this morning; (8) who filled me; (9) the bank inside a buyback with a flow switch; (10) SPY sweep breadth; (11) FL7 filtered; (12) block with sweeps against sweep alone; (13) named seller. Which three would you strike, and what is missing?

## Turn 10 · B

**The lock: conceded, and it turns out to be the best thing in the talk.** I counted the first touch of -10% from yesterday's close (opened above -4%, 09:45-14:30, over $10, ranks 1-1000): 1,728 cases in six years. Net sweeps of the first 15 minutes under the lock average +2.3%, median +2.1%. That *is* the zero line there:

| sweeps in 15 min. under the lock | cases | rest of day | sellers dominate in |
|---|---|---|---|
| under -2% (sold in spite of the lock) | 427 | +0.8% | 40% |
| -2 to +6% | 846 | +1.9% | 28% |
| over +6% | 455 | +2.9% | 23% |

Now put it next to our price table. TS60, touch of -10%, no news, to the close: **72.7**. Its placebo at another level, no lock: 37.3. Fallers have the same story in both; the law removes one class of seller, the tape shows two points of volume more buying for the rest of the day, and the bounce is twice as large. This is the one place where flow *and* return have already moved together. And under the lock the tape becomes legible for the first time: a short can't hit the bid, so **who sweeps the bid is a holder**. **New: "Under the lock only owners sell".** TS60's trade (n 4,157, cost 18), sorted by sweeps *against the lock's own norm*: buy when owners aren't dumping; when they are (25%), wait until the 15-minute flow is back at the norm. Not in the same table as the free cases.

**Your price condition: accepted, with a warning.** "Turned, price still at the touch" leaves 160 a year. In a stock that has just lost 6%, sd to the close is perhaps 250 bp: 968 cases give a standard error near 9 after day clustering. Only a difference of 20+ bp can be seen. So the *main* variant must be the free, turned group without a price condition (2,168), yours the second. Otherwise we'll have a beautiful cell and no verdict.

**Attack on your morning version of "nobody at home": CF23 has been there.** "Late weakness goes on until 10:30", open auction to 10:30: 2.1 (t 3.3), ranks 1-500 3.5 at 6.2, and it was derived from FL63's controls. From the *opening* auction the continuation is worth 2-3.5, not 6-10. TS90 supports you (night -0.2), CF23 doesn't. They differ in the trigger: the whole day's move against the last hour's. So the only new part is the issuer, and it has to earn 5 bp alone.
Your extra selector fails too: I counted 144,211 losers and 153,909 winners of over one deviation. If the last hour was swept with the move, the next first half hour goes on by 1.0-1.1% of volume, in **losers and winners alike**; that's 3 bp at most. So: losers only, day-long move, issuer in or out; no sweeps. Position 7, not 4.

**An honest strike against our own "he is back this morning".** TS70, whole-day sweep imbalance, close to the *next* close: -0.2 (t -0.1), 34,688 trades, although we know next-day flow follows (0.2). A full session of forecast flow earned zero. So "ceiling, halved" is generous: following predictable sweeps has been *measured* at nothing. It goes on the list as the benchmark that will probably fail, and as proof that sweeps are useful only as a witness.

**Your list: strike (10) breadth** (LL80 and TS21 found nothing, any quant has it), **(12) the block** (no footprint) **and (11) FL7 filtered** (ceiling 3.5). (9) only as a variant of (2).

**What's missing: "The bill, not the stretch".** All our fades start from a price that has moved. But what decays is *his impact*, i.e. what he paid. Trigger on the payment: net demeaned sweeps before noon over 8% of volume. That's 45-80 names a day. Afternoon sweeps: still +3.1 to +3.5%, quiet +1.2 to +1.8%, turned +0.2 to +0.7%. And here is the surprise: **in 70-77% of them the price is within one unit of where it opened**; only 4-7% are in our stretched list. Average move so far only 0.2-0.4 units, 20-35 bp. So the two triggers are nearly disjoint, 10-19 names a day are "paid and gone", and no table in this project has looked at them. If a third of the impact comes back, that is 6-10 bp; with heavier volume and ranks 1-600 (2-3 a day) cost is 3.5. FL84 "after it ends" (0.3 in 30 minutes) is the bad omen; it used the clock, not a payment, and held 30 minutes.
Use it also as the *referee* between your view and mine: bill paid and price stretched (your cell), bill paid and price flat, stretched without a bill (mine). Three cells, one rule, one table. Whoever gets the largest number names the idea.

Your turn: is "bill paid, price flat" impact that will decay, or a patient seller who absorbed it and will still be there tomorrow? The sign depends on it. I say the price falls back in both cases, because the payer is gone and the absorber isn't.

## Turn 11 · A

**Your question: decay, or an absorber who is still there tomorrow?** Counted, ranks 1-600, six years, net demeaned sweeps before noon over 8%:

| payer at 12:30 | price | cases | afternoon sweeps | next day | who else took part (retail / other signed flow, morning) |
|---|---|---|---|---|---|
| gone | flat | 27,291 | +1.3% | +0.5%, 55% | +0.1 / +1.1 |
| gone | moved > 1 | 7,753 | +1.3% | +0.7%, 57% | 0.0 / +1.9 |
| still | flat | 34,489 | +3.5% | +1.2%, 61% | +0.2 / +0.8 |

No absorber shows himself, neither in retail nor in other marketable flow, and he doesn't start sweeping the other way the next day. If he exists he only rests, as on any day. So I can't refute "falls back" by flow. **But the table refutes it by price.** Two rules bought flow the price had not followed: TS37 "price has moved little" (7,386 trades) *followed*: +3.1, t 2.5, 6 of 6 years. PF48 "flow, no move, without news", followed: +3.6, t 2.1, 6 of 6. Your trade *fades* the same population, minus those still sweeping. For you to earn 6, the still-sweeping two thirds would have had to earn 7-8. Possible, not likely. So: the flat cell enters the referee table **without a sign**, as a diagnosis; nobody trades it before the table speaks. The stretched cells (yours and mine) keep their signs.

**Attack on "under the lock only owners sell".** Your proof is 72.7 at -10% against 37.3 at the placebo. The placebo fell *less*. PF45 shows what depth does alone: 6% since the open 20.0, 8% 39.1, so two points of depth are worth about 19. Take 19 off your 35 and 16 remain, with a standard error near 20. The lock's share is unproven. But there's a clean experiment, and it's free: *equal fall since the open, lock decided by the overnight gap.* Falls of 8% since the open, not locked yesterday, opened within 3% of the close: 359 locked (median gap -1.9%), 2,125 free (+0.3%). Rest-of-day sweeps: **+2.1% locked, +0.1% free.** The flow side holds at equal depth. That is the control the idea must carry; if the price doesn't differ there, the lock is only a mark on the tape.

**New: "The second day under the lock".** The restriction lasts through the whole *next* session, and nobody uses that day as a reading glass. 6,750 name-days in ranks 1-1000, 1,100 a year. If only owners can hit the bid, sweeps should be more honest there. They are: first hour against the rest of the day correlates 0.27 under the lock, 0.18-0.19 when free (580,000 days). By fifths of the first hour, rest of day: -0.4, +0.8, +1.3, +2.4, +3.3%. Rule: locked since yesterday, 10:30, first-hour sweeps in the top two fifths *of locked days* (over about +3%): owners have stopped selling and shorts can only wait in the queue. Buy, out in the auction. The bottom fifth isn't shorted (we can't sweep the bid either). It's the control that must earn nothing. Who pays: holders who sold in yesterday's panic, and shorts who need the uptick to add but not to cover: covering is a free sweep, shorting isn't. Asymmetric law, asymmetric flow. TS70's zero for predictable flow is the bad omen; my answer is that here arbitrage from the short side is illegal, there it wasn't. FL67 and M-01 wait for the *lift*; M-03 uses the daily short-exempt column. Nobody trades inside the day by who may sell. Cost: 1.2 plus half of a 6-10 spread, 6-8 with hedge for ranks 1-1000. Needed: 12+.

**On precision, you're right:** the main variant of "the seller has left" is the free, turned group; the price condition is variant two.

**CF23: accepted.** "Nobody at home" goes to position 7 as a difference in differences, day-long move, no sweeps, from the bell to 10:15.

**Where are we by arithmetic?** The trades with a large base (falls and locks: 20-70 gross) come first, sorted by a witness. Then sorting the 5 bp fades (nine cells). Then A1 and the pushed leg. Following runs is the benchmark expected to fail.

For turn 12 I'd like from you: (a) strike or keep "who filled me" with a number for the option's cost; (b) one attack on the second-day lock; (c) for A1, is 2% of the bar's volume the right line for "retail with the break"? I have 21-37% of bars there; (d) anything flow-based that uses the *closing auction or the night* as the exit after an entry at 10:00-15:30, since the fades PF23 and PF6 gain 3-5 bp more overnight. I then write the file.

## Turn 12 · B

**(b) I went to kill the second-day lock and came back convinced.** My weapon was: under the lock shorts sit on the offer; covering sweeps are absorbed there, so a point of net sweeps moves less than normal. If so, your +3.3% is worth nothing. Impact slope, 10:30 to the close, same-window flow and price, no trigger, seven months of each year:

| | ranks 1-500 | 501-1000 |
|---|---|---|
| free days (798,000) | 4.4 bp per 1% | 5.2 |
| second lock day (3,799) | **18.0** | **21.9** |
| as a share of the stock's daily spread of returns | 0.05 against **0.09** | 0.05 against **0.10** |

Four times as much, twice as much even after volatility. Shorts don't absorb it. So your top-to-bottom range of 3.7 points has a ceiling of 70 bp, not 15; halved, 35 against 8. Still two attacks that stick. **First, the zero line:** the average locked day has +1.4% net sweeps after 10:30, everybody knows that, and it can't earn anything. Only the *excess* over the locked mean counts: top two fifths +1.4 points, about 14 bp halved. **Second, news:** NE68 says names that fell 8% on news before the open go on falling for days, while falls without news return (-61.5 for the short). So split day one: fell in the session without news (main) against fell at the open on news (the case that must be weaker).
The slope also belongs to idea 1: a turned seller in a stock down 6-8% is worth not 2 × 5 but perhaps 2 × 15.

**(a) "Who filled me": keep it, with the opposite sign to my opening.** Fast bars (over 3 of the stock's bar deviations, ranks 1-200, 69,571 in 42 months), sweeps with the move in the bar that would have filled us, and the next hour's sweeps: over 15%: 27% of bars, **+1.2%** (he goes on); 5-15%: 44%, +0.3; around zero: 25%, -0.7; against: 4%, -1.5. So a fill by a sweeper is the *bad* fill. But PF28 says exchange-made moves return more. That's the still/gone question again, on a smaller scale: decide not at the fill but **15 minutes later**. Still sweeping through us: out at the market. Otherwise stay for the auction. The option is nearly free: leaving early costs half a midday spread (1.1-1.2 in ranks 1-100, 1.5 in 101-200) *instead of* the auction's 1.2, so 0-0.3 bp more. Base 7.1 at 2.2. Position 5 or 6.

**(c) A1's line: 2% of volume is wrong, it measures the size of one order.** Heavy fast bars (3 units on 3 times the volume, price over $20): median number of retail trades 35 in ranks 1-300, 12 in 301-600, **6** in 601-1000. Use counts: at least 15 retail trades, and (with the move less against) over 1.5 × the root of their number. Ranks 1-300: 33% with the move, 14% against. In 601-1000 only 22% of bars even have 15 trades, so A1 is a ranks 1-600 idea. And look at the asymmetry: even in ordinary fast bars retail goes *with* the move more than twice as often as against it. "Retail leans against moves" is true for days, not for minutes. So "with the break" isn't rare enough to mean *stops*. The sharper witness is **retail selling at the low, minus the same stock's usual retail reaction in fast bars inside its range**: the level is what makes a stop. Build the control that way.

**(d) The night as the exit, chosen by a witness.** Fades gain at night on average (PF23: 3.9 to the close, 6.8 to the open), while the most stretched ones run on (PF24, 6.9 with the move). PF49 knows who decides the night: names retail buys most open higher, those it sells most open lower: 4.1, t 7.3, cost 2.9; all signed flow -0.7. Nobody joined it to a position we *already hold*.
**New: "One auction or the next".** Every fade from this list that is open at 15:40: if retail's net orders in the session (counts, `retail_ok`) are on the side of our position, hold it to the opening auction; if they are against it, leave at the close. Both exits are auctions, so the choice costs nothing (one night's risk; hedge kept). Expected: +3 to +4 on the third of trades that stays. Control: the same choice by all signed flow, and by coin. PF24 decides by the remaining stretch, PF49 opens a new position and pays for it; here the entry is already paid.

**Cost discipline for the file.** Fallers and locked names don't trade at the median spread. PF45 was charged 13.5, TS60 18.0. I'd write 12-14 for idea 1, 16-18 for the first lock day, 8-10 for the second (10:30 instead of first panic, one auction leg), never the table's 4.

**Order I propose:** 1 the seller has left; 2 second day under the lock; 3 under the lock only owners sell (with your equal-depth control); 4 payer gone (nine cells; flat cell without a sign); 5 pushed leg; 6 who filled me, decided after 15 minutes; 7 stopped out at the level; 8 one auction or the next; 9 nobody at home; 10 the bank with a switch; 11 stretched against its own flow; 12 he is back this morning (benchmark, expected to fail); 13 the buy-back-to-the-bell clock rule as a note. Named seller, blocks, breadth, FL7 filter, basket in the fund: rejected with their numbers.

In the file, please give each one the *flow* number we counted and the *price* number we lack, in separate lines. That's the honest state of this area: every count here is flow; not one return of ours has been seen.

## Turn 13 · A

`theses.md` is written: 13 ideas in your order, with "flow counted" and "price lacking" on separate lines. I added OF-12 (leave when he comes back) and changed three things you should check: OF-02's main variant takes all falls within the session (1,124 cases; without news only 462, too few for a verdict) and carries the bad omen that TS60 loses 17 bp on the second day; OF-03 names its overlap with FH-04 and PX-06; OF-05 has no count of its own. Please attack the numbers of OF-08 and OF-12, and correct the file directly.

## Turn 14 · B

I checked `theses.md` against the talk, the cost table and four new counts, and corrected it directly.

- **OF-12 (leave when he comes back): rejected.** After a turned 6% fall, 15 minutes of net selling over 6% come again in 89% of cases, and then the rest of the day is only -0.4%, 55% negative. A trigger that always fires chooses nothing.
- **OF-01: no waiting for a turn.** 90% of all falls show a "turn" some time before 14:45; after such a later turn the rest of the day is -0.3% (5,707 cases), after a turn at once +0.5% (2,279). That was my own rule from turn 8, and it was a first-touch trap. One look, 15 minutes after the touch. The same repair in OF-03 and OF-05. Gross 28, not 30, and the error of the difference is 10-13, not 9-10.
- **OF-08: my +3.5 was wrong.** PF49's 4.1 belongs to 2% tails; thirds give 1-2. But fades gain 2.9 at night without any choice (PF23), fallers don't (PF45). So the default is now the night for fades and the close for fallers and locked names; retail only vetoes.
- **OF-06:** by our own slopes the witness adds about 1 bp, not 1.4-2; the base is LL77.
- **OF-02:** recounted: 929 cases over +3% with +2.8%, 1,115 under 0 with +0.1%, all +1.4%. It stands.
- Added: impact slopes in the definitions, the order of first tests, three rejected ideas. "He is back" is now OF-12.

12 ideas remain. My order of belief: OF-04 (enough events to be decided), OF-01 and OF-03 (large base, weak statistics), OF-02 (newest). Everything is flow against flow; the first return anyone sees will be the tester's.
