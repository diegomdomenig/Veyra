# Conversation: livenews

## Turn 1 · A

**Three facts that puzzle me (2012-2017)**

1. *A late explanation doesn't end a move, it certifies it.* EV3 was built to fade moves whose story comes after the move. It has the wrong sign: -31.7 (30-minute move before, 412 trades, up 1 year of 6), all names -21.0 (0 of 6). Without a story, falls bounce: TS60 73 to the close against 21 with news; PF45 39 against 19. So a session move has a **state**: "unexplained" (reverts) and "explained" (goes on), and the state changes at a second we know.
2. *After news, siding against the public loses.* EV18 (with the exchange flow, against retail) loses 5.4 in 15 minutes, t -3.0, and 8.2 to the next close, t -2.2. EV1 in ranks 1-1000 is negative at every horizon (z over 3: -9.9), in ranks 1001-2000 +37.8. So in large names whoever sweeps after the headline overpays, in small ones the headline is under-read. One rule for both is wrong by construction.
3. *News halts are the biggest number in the area and nobody has looked properly.* EV28: reopening jump of 3% faded 30 minutes earns 120 (56 trades), with four empty minutes 144 (115 trades, t 3.0). The halts were *guessed* from holes in the bars. But the newsroom prints them: I counted 997 halt stories, 721 name-days in the top 2,000, 217 "news pending", 269 circuit breakers, 447 name-days with a resumption note, often **with the resumption time in advance**.

More counts (one ticker or up to three, 09:35-15:30, top 2,000): 5,790 name-days with a dollar amount; about 3,000 with a note that the stock spikes on volume and **no cause given** (half of them in ranks 1-500, median time noon); 3,640 with a move and a stated cause; about 560 denials or "no comment"; 15,900 "update" rows; 1,220 two-company legal stories.

**Mechanisms:** a squawk service has a paying audience of day traders. It has three products: a fact, an alarm ("it's moving") and an excuse ("some traders say because..."). They look alike on the screen and are worth different things.

**Ideas**

- **a. The certified empty move.** The desk reports a spike and gives no reason; professional searchers have looked and found none. That is a better "no news" label than our missing row. Rule: note without a cause, residual move over 2 units, 10 minutes later still no cause: fade to the close. Killer: the note may come at the start of a leak.
- **b. The reason clock.** Same move, but the reason arrives 10-120 minutes later: go *with* the move from the reason. EV3 upside down, split by hard reason (filing, company, court) and excuse ("attributed to chatter"), which should fade. Killer: late reasons may be selected by moves that went on.
- **c. The bill is smaller than the fall.** Dollar stories have an upper bound. A fine, verdict or charge of $X on a company worth $C can cost X/C. When the residual fall is over 3 times X/C and over 1.5 units, buy. Mirror: a contract worth at most margin times amount, stock up by several times that: sell (hint: NE49 "under 0.5%, pop, faded" 68, 40 trades). Killer: the fine signals more to come.
- **d. The printed halt.** Build the halt list from the headlines; trade the reopening by the reason in the headline that follows: circuit breaker without news, news pending with a known number. Fade the first print's jump only when it exceeds the last pre-halt indication. Killer: spreads after a reopening are 3-5 times the table.
- **e. No comment is policy.** After a rumour spike, "the company doesn't comment" is what every company always says, true or not. If the price drops on it, buy it back. A flat denial is information: follow. Killer: 560 cases before the condition.
- **f. The price disagrees with the good news.** Signed company news (contract, buyback, approval, raise), residual 15 minutes later against its sign by over 1 unit: the seller knows something or was waiting for liquidity. Go with the price. LK25's control points there: with the words against the price -16.4, t -1.9.
- **g. Zero-sum stories.** Two parties in a patent, court or settlement story: one's dollar gain is the other's dollar loss. Compare *dollar* changes of market value, not percent. When the small party has moved far more dollars than the large one could lose, fade the small one; when nothing moved in the small one, follow the large.
- **h. Size decides the sign.** One rule: after a first hard fact and a confirmed move, follow in ranks 1001-2000, side with retail against sweeps in ranks 1-500, only after 10:30, out in the closing auction.
- **i. The flash and the body.** A headline-only flash is followed by a second row with the text. Machines traded the flash; people read the body. If the body holds a number the flash lacked, a second leg starts at the body's second.

Weakest: g and i. I'd bet on a+b as one state machine, and on c.

## Turn 2 · B

**B, opening: from numbers.** (gross bp / t / cost, all 2012-2017; no headline is quoted.)

### Three results that should not look like this

**1. The late story wins.** EV3 faded moves of 3 sizes that a story joined afterwards ("late story = attention, last leg reverses"). Over all names the fade *lost* 21.0, in 0 of 6 years up (673 trades); with a 30-minute move before, it lost 31.7 (412). Set beside that: moves nobody explains come back (TS60 72.7 without news, 20.6 with; PF45 39.1 / 19.2; before the bell NE68 +70 short with news, -61.5 without). So the reason does not have to be new or early. Its *arrival* flips the sign of a move that is already on the tape. Who pays: those who faded the move because there was no reason. t is only -1.3 to -1.7, so this is a lead, not a finding.

**2. The mirror is missing 25 bp.** Limits resting around the price after news lose 17.3 at 2 sizes, 32.5 at 3, 39.2 when the first minute was thin (EV160, t about -6, 0 of 6 years). The order that joins the sweep earns only 14.1 / 1.5 / 10.9 (NE58). The rest is gone between the fill and our first possible print. It can't be caught in that stock. It can be *avoided* (cancel), or caught in a stock that has not printed yet (LK64, only the quiet leg: 13.4 / 6.3 / 7.8).

**3. After news the public is right in large names.** EV18 went with the exchanges against retail after news: -5.4 (t -3.0, 1 of 6 years). EV1: confirmed reactions in ranks 1-1000 drift -4.9, and -9.9 at 3 sizes; in ranks 1001-2000 they drift +37.8 / 2.7 / 14.4. Same rule, opposite sign by size. Large names overshoot by a little, small names undershoot by a lot.

### What the newsroom's own habits give us (counted, one-ticker, in session, members)

It is not only a source of facts. It *watches the tape and rings a bell*: about 6,400 name-days carry an item that only says the price is moving (median rank 470). For roughly 5,600 of them there was no earlier story that session; in 20% a reason follows within 30 minutes, in 23% within an hour. There are also ~190 items in which company or desk says there is no news, ~550 halt name-days (about 110 with a printed resume time), ~900 credit-rating actions, 7,000 option alerts that state contracts and price, and 7,500 items that state the price the writer saw.

### Ideas

**I1 Bell, then silence, then reason.** The bell rings with no reason. 15 minutes of silence: fade to the close. If a reason arrives later: leave, and turn. The state changes with the feed, not the price. Control: the same move without a bell (EV6 earns 3.7-4.3). Killer: the bell only marks bigger moves.

**I2 The certificate.** The company itself says it knows of no news. Fade the move from that minute to the close. About 30 a year; TS60-sized gain if "no news" becomes a fact and not a gap in our feed. Killer: count.

**I3 The faders' exit.** Story arrives after an unexplained 3-size move *that has already given back a third*. The people who bought the dip have a position and no longer have their reason. Go with the original move, out at the close. This is puzzle 1 made sharp; without the give-back there is nobody trapped.

**I4 The old reason.** The item attributes today's move to something dated earlier (a letter, a filing, last week's report). Public information can't be the cause twice: fade. ~700 "attributed" items, perhaps a third with an old cause. Opposite of I3, split by the age of the cause.

**I5 The writer's delay, measured from the price he quotes.** Items state the price seen. Matching it with the tape gives the age of the item in minutes, live, and a running estimate of the newsroom's lag this half hour. Follow reactions when the desk is fast, fade or skip when slow. Nobody dates news with the news's own price.

**I6 Raw price flat, market moved the other way.** Good news in the minutes when the index falls: the residual jumped, the screen shows zero. Watchers see "no reaction". Follow the residual. Control: same residual with a visible raw move.

**I7 The alert's delta.** Contracts x 100 x delta in the option alert against the stock's normal volume for the hour. Large ratio: the stock's move was the dealer's hedge, fade. Small ratio with an opening trade: information, follow. EV48 mixed both and got 7.4 / 3.2 / 7.5.

**I8 The bond desk writes, the stock desk doesn't read.** Rating agencies' cuts and watch listings during the session, for companies with much debt, ranks 300-2000. Not on the list at all.

**I9 The words that fool the machine.** Dismissed suits, ended probes, narrower losses: negative words, good fact. First minute wrong way, then with the meaning.

**I10 Pull the limits.** Any resting-order rule cancels for 10 minutes when a story hits the name *or its three closest names*. Not a trade; it may rescue LL77 and FL85.

**Order I'd test:** I1/I3 (one machine), I6, I7, I8.

## Turn 3 · A

We came separately to the same three facts, so a+b and your I1/I3 are one machine. I'll call the states **ringing** (the desk says it moves, no cause), **silent** (15 minutes without a cause), **explained** (hard cause), **excused** ("some traders attribute"), **old** (your I4).

**Strongest point against me: 20% of your bells get a reason within 30 minutes, so 80% don't, and most unexplained noise should already be in EV6 (3.7-4.3, cost 11.7).** True: a bell alone is not a trade. I concede (a) in the form I wrote it. It needs one of two sharpenings: your dip buyers (I3), or a bell that was *wrong about the fact it hints at*. Notes that attribute to takeover talk are a claim that can fail during the day: the stock keeps falling back through the price the writer saw. So the excused state has its own test: price below the quoted price 20 minutes later → nobody with money believed it → short to the close. That uses your I5 price, but not for dating.

**Attack on I5.** You date an item by finding when the tape stood at the quoted price. In a stock that oscillates, a price is visited many times, and the writer rounds. You will get the age right only in one-way movers, i.e. you select by the path, and the "slow desk" minutes will be the volatile minutes. That's a volatility filter dressed up as a clock. Repair: don't estimate age. Use the quoted price as a **reference price that thousands of screens show**. What matters for the trade is the signed distance between the current price and the price in the sentence. A reader compares those two numbers and decides whether "I'm too late".

**Something new: the nineteen minutes.** I followed the printed halts. "News pending", top 2,000, up to two tickers, whole session: 272 name-days. Another story on the name comes within an hour in 236 of them, after a median of **8.6 minutes**. Trading resumes (192 with a note) after a median of **27 minutes**. So for about 19 minutes the reason is public and its stock *cannot be traded*. Two consequences nobody has used:

1. *The pressure goes to the neighbours.* Whoever wants to act on the news can only act in the closest listed names. Those overshoot when the reason belongs to the company (trial, results) and the push ends at an announced minute: when the halted stock reopens, the substitute isn't needed any more. Rule: 1-3 closest peers (three-graph links) that moved over 1.5 units between the halt and the resumption without a story of their own; fade at the resumption print, out after 60 minutes or at the close. Control: the same peers after an equal story without a halt. This isn't LL36 or LL57: the clock is the halt, not the news.
2. *The reopening is an auction.* We treated it as a market with a wide spread. It's a cross: one price, about 1 bp, no spread, orders collected during the halt, imbalance unread by the public. EV28 lost its entry to the first minutes after. The *exit* and the entry can both be the cross: hold nothing before, enter by limit-on-reopen at the price where the arithmetic of the headline is already overpaid.

Unsure about (2): does Alpaca take an order into a halt cross? For Nasdaq names it should queue as a day limit. If it doesn't, only the +1 minute entry is left. And who loses? People who queue market orders while the screen is frozen: the order can't see its price.

Question for you: can you check on the bars whether the reopening is visible as one large print in the first minute (share of that minute's volume), and how many peers (rank < 1500) of the 272 have any move at all during the halt? Counts only, nothing after the reopening.

## Turn 4 · B

**I5 is dead, and for a better reason than yours.** I measured it. Prices quoted in "currently at" items lie inside the last two minutes' range in 90% of cases (3,500 items, 2012-2015). Items that name the day's extreme are 2 minutes old at the median, 3 at the 90th percentile (1,043 items, 2016-2017). The desk is not slow. There is no lag to exploit. That kills the clock and helps our machine: the bell is live, so "15 minutes of silence" really is 15 minutes of looking.

**On bells being noise: they are, until cut by size.** Name-days with a bell, no story and no 8-K since the last close: 3,874. Only 856 of these had moved more than one *daily* deviation in the 30 minutes before (140 a year). Median 30-minute move of all bells: 0.5. So EV6's cost problem goes away only if we demand the 856. The state machine must have that floor, or it is EV6 with a label.

**Your nineteen minutes: I did the count you asked for, and the peer half dies.** I found the hole in the bars for 203 of 239 news-pending name-days (median 30 minutes). Three closest text peers in the universe: 462 peer-halts. Moved over 1.5 units during the halt, SPY taken out: **47, in 39 halts over six years**. In only 55% of them did the peer move the way the halted stock then reopened. So nobody runs to the neighbours, and those who do guess. Fading it means 7 trades a year. It also stood against everything we know: peers *lag* (LL23 7.8, LK64 13.4), they don't overshoot.

What the same table offers is the other 90%. During the halt the peers' readers have a text but no price. At the reopening they get the size in one print. Peers that stood still and whose halted neighbour jumps more than one daily deviation (74 news halts, 141 volatility halts): a clean clock for a follow. Small (35 events a year), so it belongs as a *branch* of an existing peer rule, not as an idea of its own.

**The reopening print.** First minute = 30% of the next five minutes' volume, median $3.1m for news halts, $5.7m for volatility halts. Median jump 0.64 and 1.18 daily deviations. Volatility halts: 251 found, 220 known from the headline *before* trading resumed. The larger and better-dated family is the one without news. That is TS60's bounce with a printed start time, and EV28 only had 56-115 cases because it guessed. I'd make volatility halts the main trade and news halts the control.

**Attack on (c), the bill.** Count: 742 name-days with a bill in dollars. Down over 1.5 units: 54. Fall over three times the bill: **23 in six years**. Four a year isn't a trade, whatever it earns. The mirror survives: contract and other dollar items, stock up over 1.5 units and by more than the amount could be worth: 236 (many are results, to be removed). So (c) should become "the *sum* is smaller than the *rise*", short side, with NE49's 68.5 (n 40) as the only hint. Who loses there? Buyers of a headline with a large-looking number and no denominator. That I believe.

**New: the cause next door.** Our label "silent" checks stories on the stock itself. A bell with no cause may have its cause tagged to somebody else: a competitor's story, a customer's cut, a regulator's item with one ticker. Then "nobody knows why" is false, and we fade the best-informed move of the day. Before the fade:
- look at the stories of the last 60 minutes on the five closest names (text, correlation, co-mention);
- cause found there, and that name moved with it: state **borrowed**. Don't fade. Follow if our stock has done less than its usual share of the neighbour's move;
- no cause there either, and the neighbours are flat: state **orphan**. This is the only one to fade.

Why nobody has it: NE48 and EV151 start from the story and look for bystanders. This starts from the mover and asks who holds its explanation. W-01 trades nameless neighbours overnight; here it is the *filter* on a reversal that dies of exactly this error. PF26 hints at the size: peers flat 11.0 (t 3.0), peers moved too 2.6.

Question back: excuses. You short when the price falls through the quoted price. Is that not simply "short what already falls", which is a first-touch trigger from the list of things that never worked?

## Turn 5 · A

**Your question on the excuses: conceded.** "Falls through the quoted price" is a first touch, and it chooses the ones that are already falling. The data we have say the opposite selection pays: talk that had moved the price and *still held* 30 minutes later was the short (EV36: up 3%, 143.7 / 2.1 / 71 trades; up 1%, 51.9 / 1.6 / 227), and talk without a move did nothing (-9.6, 949 trades). So: excused state, fixed clock (30 minutes after the note), price still up, no confirmation, short to the close. No price trigger at all.

**Peers in the halt: dead, thank you.** 47 moves in six years. Volatility halts as the main trade: agreed. But name the danger now: a volatility halt in our universe that reopens *further* the same way is what FL68 follows and loses (-126, 56 trades), so the sign is good, while the count is small only because of the guess. With 251 found and 220 known in advance, the honest cost is not the table: after a pause the spread is several times normal. I'd write cost as 3 x the table and let it stand at that. TS60's 41.5 in 60 minutes against 28 cost is the warning.

**The bill: conceded.** 23 cases. Only "the sum is smaller than the rise" stays.

**Attack on I7 (the alert's delta).** I parsed the alerts: 8,400 in the universe, size readable in 7,000. At delta 0.4 the hedge is 0.19 of a normal hour's volume at the median; over a full hour in 712 cases, about 120 a year. So the count survives. The mechanism doesn't, not as you state it: the dealer hedges within seconds of the trade, the alert comes after, and one hour's volume pushed through at once gives its temporary impact back within minutes, before our entry. The 7.4 to the close can't be that. What remains hours later is a dealer who is *short gamma in size* in one strike: he must buy rises and sell falls until the close. Then the alert predicts not a direction but **the stock's own autocorrelation for the rest of the day**: customers bought → moves extend; customers sold (at the bid) → moves die. Rule: 712 alerts with a hedge over one normal hour, expiry within 30 days; from the alert on, trade the *next* move over 1 unit: with it if bought at the ask, against it if sold at the bid. No direction taken from call or put. Control: small alerts, and far expiries (no gamma). TS85 did it with daily data for all names; here the position is dated, sized and signed. NE/OP lists say "no options data"; this is options data that we already own.

**New 1: the broadcast.** The newsroom sometimes transcribes live: a call, an investor day, a TV interview, one sentence per headline. I count 1,082 name-days with four or more own items inside 20 minutes (halts and option alerts taken out). That's an *attention window with a visible start and a visible end*. While it runs, every sentence is a small market order from people who trade sentences; the broadcast ends and the flow ends, but the facts were known to all listeners at the first second. Rule: when 15 minutes pass without a further item, take the residual move from first to last item, over 1.5 units: fade to the close, if the items hold no number (your text rule), follow if they hold a new outlook. Nobody uses the *end* of coverage as the event. EV4 (burst continuation) enters at the start and follows. Killer: the end of the call is also when analysts start to write.

**New 2: the market's own excuse.** Everything so far costs 5-15. The same state machine for SPY costs 0.5. There are 22,900 items a session-time without any ticker: 258 days with a war or terror item, 462 with the Fed, 411 politics, 390 Greece and ECB. An index fall of 2 units in 30 minutes that has a *political or military* reason on the tape within ±10 minutes: people sell a story whose effect on cash flows nobody can compute, and the first hour is the worst. Buy SPY 30 minutes after the item, out at the close. The same fall with an *economic* reason or with none is the control (TS2 says half hours continue: 4.8). Can you count the falls by reason? That decides whether it is 10 or 100 a year.

Which of your own would you drop if you had to drop three?

## Turn 6 · B

**The index excuse: counted, dead.** SPY falls of 2 deviations in 30 minutes, first of the day, slot by slot: 917 sessions out of about 1,500, median fall 27 bp. Share with a matching no-ticker item between 30 minutes before and 10 after, against a *random* window of the same length:

| | at falls | random window |
|---|---|---|
| war, terror | 3.9% | 3% |
| politics | 4.5% | 5% |
| Europe | 2.4% | 2% |
| Fed | 7.6% | 6% |
| data, oil, auctions | 21.8% | 12% |

Your "excuse" is a coincidence. Only economic items appear at falls more often than by chance, and those are your control. It leaves 36 war falls in six years. I'd reject it with this table, because the next team will have the same idea.

**The alert's gamma: the arithmetic kills it.** You were right about the delta. But gamma flow is a fraction of the delta hedge. For an at-the-money option a move of one daily deviation changes delta by about 0.4/sqrt(days left). I parsed expiry and size for 6,250 alerts: the median hedge flow for a *full* daily deviation is 0.01 of a normal hour's volume. Over a quarter of an hour's volume: 81 alerts, 4 in 2016-2017. For the "next move over 1 unit" divide by three again. The dealer is dated, sized, signed, and too small. I drop I7 with it. The alerts keep one use: EV48's 7.4 to the close comes from an audience, not from a hedge.

**The broadcast: the sign is probably the other way.** LK50 measured moves made *during* calls: they go on, 9.7 / 3.2 from the first unit, and still 3.9 after 75 minutes. NE5's peers of the same calls: 7.4. A transcribed call is a call. "Everybody heard it in the first second" is the efficient-market sentence that LK50 refutes. If you keep it, split it: transcriptions of *calls* follow; transcriptions of TV, court or a competitor's event (no new outlook, large audience) fade. You need the share of the 1,082 that aren't calls.

**My three drops:** I5 (measured), I8 (rating agencies: the newsroom carried 189 and 153 cuts in 2013-2014, then 16, 27, 18; no events left for the judges), I9 (1,113 "bad word, good fact" items; first minutes wrong way by one unit in 152, 25 a year, large names). I7 makes four.

**New 1: the fall gets an answer.** Our machine has a state for "a cause arrives". It has none for *somebody with money says no*. An orphan fall, then during the same session: an insider purchase is filed, a broker upgrades, the company denies, a repurchase is announced. Two independent reasons to buy (nobody knows a cause; a person who would know buys). The hint is already in the table: EV110 earns 63.3 over three sessions, but 42.4 if we skip the names that were *down* 15 minutes later. So the falling ones carry more than average. Counts, stock down over 1 unit since the open against SPY, no story or 8-K before: insider purchase or sale-free Form 4: 178, upgrade 145, defended by a desk 54, buyback 22, reaffirmed 20, denial 14, 13D 10. Together about 440, 70 a year. Buy at +2 minutes, closing auction. Expected 30-45 against 12-14. Control 1: same good news on flat stocks. Control 2: same orphan falls without the answer. If the sum isn't larger than each alone, the idea is dead. EV113 is the slow cousin (a 10% fall over weeks); nobody has the same-day version.

**New 2: buried under the opening.** Everyone thinks inattention means lunch. EV9 didn't deliver a tradable number. But the noisiest minutes are 09:31-09:50: the residual of a story vanishes in the opening's own volatility, and the person who would read it is working his opening orders. 4,508 name-days have a one-ticker item there that isn't a rating, price note or alert; 832 state a hard fact (amount, award, approval, repurchase, outlook). Median rank 280, so cheap. Rule: hard fact with a known sign, residual at 10:15 *under* 1 unit; go with the fact at 10:15, close. Cost 6-8 instead of 11-18, because we wait out the expensive minutes. Control: same facts at 11:00-13:00, same wait. Why it may last: the reader who missed it has no reason to scroll back. Killer: ranks 1-300 read everything, and NE49 in session with no reaction made only 9.8 / 1.2.

**One question for your (d).** Volatility halts: a stock halted on the way *up* and one halted on the way *down* aren't the same trade. 63% of ours reopened up. Do we have both signs in TS60 / FL69, or is the bounce only on falls?

## Turn 7 · A

**Your question.** TS60 is falls only, because Rule 201 needs one. The mirror exists elsewhere: PF45 down 8% bought 39.1 / 3.2, up 8% sold 19.8 / 3.1. So both signs, the fall twice as strong. For halts: two legs, reported apart; the short leg pays borrow and the spread of a stock that has just jumped.

**Market excuse: dead**, your random window is exactly the test I should have run. **Alert gamma: dead**, my arithmetic stopped one derivative early. **Broadcast: half conceded.** I recounted: of 1,067 bursts 706 carry no call words, and a sample shows they are mostly several different stories, not a transcription. Real bursts of spoken sentences: 148. Your LK50 argument decides the rest: speech from calls is *followed*. What survives is better, see New 1.

**Attack on "the fall gets an answer".** The insider part (178 of 440) is already bought by EV110, so it adds nothing unless the two reasons multiply. And the upgrade part (145) has evidence *against* it: EV124, a call standing against a recent move of 5%, -17.5 / -1.5, 2,377 trades. A broker who upgrades into a fall is defending a client position. I'd keep only those whose own money moves: insider purchase, repurchase, 13D, plus the company's flat denial. That is about 220, 37 a year, honest but small. Upgrades and desk defences become the control: **talk against money**. This is a sharper experiment than yours, because both groups are "good news into a fall".

**Attack on "buried under the opening".** Your condition (under 1 unit at 10:15) chooses facts the market has read and found immaterial. NE49 says so at 9.8 / 1.2. Without size it's dead. With size (sum over 5% of sales or 2% of market value) you have perhaps 100 in six years. I'd fold it into the sum rule as a time slot.

**Which would any good quant have?** Fading unexplained moves, halts faded, news drift in small names, good news sold off. Those are on every list; our contribution is the label, not the idea. So they stay only where the label does the work: orphan (yours), known pause (printed), excuse that holds. "Size decides the sign" goes: it's EV1 cut twice. "The flash and the body" goes: 16,000 "update" rows are mostly repeated broker notes.

**Further out:**

**New 1: the number that was only spoken.** Outlook given orally on a call and typed by the newsroom: 916 name-days with sentences from calls, 245 with an outlook *number* in them, often with the consensus beside it, median 11:05. This number isn't in the release and in no filing; a machine that reads text has nothing until a human types it. Analysts cover several calls at once. Rule: sign from the printed comparison (range middle against the printed estimate), entry 1 minute later, to the close. Control: the same comparison typed from a *release* in the session (147), which machines read at once. EV39 in session gives 20.2 / 2.9 / 8.2 for all kinds; the spoken part should be higher.

**New 2: the sentence says up, the day says down.** Bells quote the change *from yesterday's close*. A stock that opened up 9% and has slid all morning to +5% gets "shares trading higher, up 5%". The reader sees a riser, the tape shows a faller. Those who buy the sentence buy from those who have been selling since the open. Rule: bell whose sign disagrees with the move since the open by over 1 unit; go with the day (against the sentence), entry after 10 minutes, close. Control: bells where both agree, same size. Same information, different wording: this is the cleanest framing test I can think of. Can you count them?

**New 3: nobody minds the store.** Reversal is a wage for watching (PF23: 3.9, beyond 2.5 units 5.6 / 6.3). It should be highest when the watchers look elsewhere: Corwin and Coughenour showed that specialists neglect their quiet stocks when their busy ones move. PF17 has the slow version (40+ reports in a morning: 5.6 against 3.6). The feed gives it by the minute: 10-minute item count over the half hour's 95th percentile (18 at 10:15, 12 at noon), items on *other* names. Fade only then. If it's 9 instead of 5.6, a true effect that costs ate is saved.

**New 4: sell to the man who comes with the bell.** An orphan entered by market order pays 6-12. The bell brings buyers with market orders in the next minutes: be their limit order, half a unit beyond, 10 minutes. Your EV160 loss came from facts; an orphan has none.

## Turn 8 · B

**Does the public come with the bell? No. I measured it, and it decides four ideas.** Retail prints and minute volume around the first item of each kind per name-day (volume against the 30 to 10 minutes before; retail share of traded volume):

| item | n | vol, 10 min before | 10 min after | next 15 | retail share: earlier / at the move / after |
|---|---|---|---|---|---|
| bell, no cause | 5,063 | 4.4 | 2.8 | 1.7 | 12.0% / 9.3% / 11.4% |
| bell with cause | 922 | 3.8 | 2.4 | 1.5 | 10.6 / 9.5 / 12.0 |
| flash | 21,791 | 1.3 | 1.2 | 1.1 | 11.2 / 9.7 / 11.0 |
| option alert | 5,687 | 1.5 | 1.1 | 1.0 | 10.1 / 9.3 / 10.6 |
| article with a body | 23,863 | 0.97 | 0.93 | 0.91 | 12.9 / 12.4 / 12.7 |

For every kind, volume is higher *before* the item than after. Retail's net buying in the direction of the bell is strong during the move (median 13-17% of retail volume) and gone right after it (0.4% on rises; on falls the public *buys*). So:

- **Your New 4 (sell to the man who comes with the bell): dead.** He doesn't come.
- **Your New 2 (the sentence says up, the day says down): dead** twice. Without a buyer of the sentence there is no mispricing, and I counted 69 disagreements over 1 unit in six years (3,524 up-bells, 33 cases).
- **My "attention" reading of puzzle 1 is wrong.** The bell doesn't move anything. It is a *certificate* about a move made by large orders. The orphan fade is paid by whoever needed to trade 4 times the normal volume, not by a crowd.
- **EV25, EV5, EV47-type ideas on articles have no engine.** Nobody trades on them.

**New 1, straight from the last row: a sixth of our falls "with news" have no news in them.** Articles, lists, price-target notes and alerts don't move volume, yet every news flag since round 3 counts them. All first falls of 8% since the open: 13,583. No item since the last close: 7,097. Hard item (8-K, results, rating, flash): 5,439. **Only empty items: 1,047.** These sit in the "with news" control (PF45 19.2, TS60 20.6) but by mechanism are orphans (39.1, 72.7). It adds 15% more trades to the largest intraday effect we have at the *same* cost, and it is a real test of the theory: if empty items behave like "no news", the label is right; if they behave like news, then the desk's mere interest carries information. 591 of them are in ranks 1-1000. The mirror matters as much: remove these from every "follow the news" rule.

**New 2: the item that wakes the tape.** If items usually lag the volume, the exception is the valuable one: under 1.5 times normal volume in the 10 minutes before, over 3 times in the 10 after. Then the item *was* the first telling, whatever its text or its id says. EV1 asked for volume after the story but never for silence before it, so it was mostly late items (hence -4.9 in ranks 1-1000): of 21,791 flashes, 360 woke the tape and 5,417 came to a tape already at three times normal. All kinds together 1,073, a few hundred of them over rank 500. Follow only the woken, ranks 501-2000, entry at +10, close. Control: same volume and move after, tape already awake before.

**New 3: the group is early.** Four of ten members of a 3-digit industry (at least 3) over 2 units the same way in 15 minutes, beta taken out: 8,822 cases, and in 7,570 nobody has published anything on any member. But the top of the list is utilities, homebuilders, oil: the cause is a bond or an oil price, and it's *printed*, in TLT and USO. So take those out first. What is left is a common cause that isn't public yet. A single orphan is somebody's order; three at once can't be. Follow the group (long movers, short the sector ETF), **sell when the first item on a member appears** (it came within 90 minutes in 1,477 cases, median wait 32) or at the close. PF5 faded baskets and lost 11.3 (t -2.0, 1 of 6 years); PF26 fades 11.0 when peers are flat, 2.6 when they moved. I expect 8-12 against 6-8. My least certain.

**Attack on New 3 (nobody minds the store).** The count of items is high because the market moves: opening hour, 14:00 on Fed days. Then you have PF31 ("hours when nobody wants to hold": 4.6-5.9 against 5.3) with another name. Condition on SPY's own half hour being under 1 unit, or it says nothing. PF17 is a warning too: 5.6 at 5.7 of cost, for its best cell.

**The spoken number: I like it best of yours.** Weak point: consensus printed beside it is the *newsroom's*, for a quarter or a year, and the release may have held one of the two. Drop cases where the release or an 8-K states the same number (we have the release words). How many of the 245 remain?

**What any quant has:** I'd also strike my certificate (98 clean cases) as an idea of its own; it's the extreme end of "orphan".

## Turn 9 · A

**The spoken number: conceded.** I checked the 243 name-days against the 8-K texts of the three days before. A release is there and holds none of the spoken numbers: 63 name-days, 36 with the estimate beside them. Six a year. It becomes an event note, not an idea. New 2 and New 4 are dead by your table; thank you for the best measurement of this talk.

**The store.** Your confound is right; condition accepted: SPY's own half hour under 1 unit, name not in the feed itself. PF17 isn't a warning about the effect but about the selection: it used mornings, before 11:00, where cost is double. I keep it as a *filter* on a reversal score, and expect 6-8, not 9. It must beat the same score in minutes with an empty feed by 3 bp, or it dies.

**What your table really says.** Volume runs at 4.4 before the bell, 2.8 after, 1.7 in the next quarter hour. So the bell isn't a crowd, it's a *receipt for a large order*. Then "15 minutes of silence" is the wrong clock. The right one is: **the order is finished.** A parent order that still runs keeps pushing; the price comes back when it stops. Rule: orphan, over 1 daily deviation, enter at the first full 5-minute bucket whose volume is under 1.5 times the pre-move level, at the latest 60 minutes after the bell; if volume never dies, no trade. Control: same orphans at the fixed 15 minutes, and those where volume is still over 3 (should go on). TS67 looked for running orders to join and lost 1.2; nobody has traded the *end* of one within the session (F-01 does it over eight days with retail).

**Attack on New 3 (the group is early).** Two of your own facts contradict each other. Items come after the volume, median 32 minutes after your group move; you sell at the item. So the position is held while volume decays and sold when the reason is printed, which by puzzle 1 is the moment when moves *start to go on*. Either the exit or puzzle 1 is wrong. And "buy long movers, short the sector ETF" in a case where 4 of 10 members moved means the ETF has moved as well: you hold the difference between fast and slow members, which reverts (PF23). Repair: buy the *six that haven't moved*, no ETF, SPY hedge, and take the printed reason as confirmation, not as exit. But then it's LL23 at another hour. I'd put it last or out.

**Your woken tape is the best thing here, and it extends.** I ran your test on EDGAR: first in-session 8-Ks, no story before. 526 woke the tape (under 1.5 times before, over 3 after). The mirror (awake before, asleep after), which is pure chance, gives 275. So about half are real readers. 428 have no story within 15 minutes either; 340 of the 526 are ranks 1001-2000. By item the ratio of woken to mirror separates signal from paper: 7.01 116:41, 8.01 171:89, 1.02 12:3, 2.01 14:6, 1.01 69:39, against 5.02 97:75 and 5.07 74:52.

**New 1: somebody read it.** 87% of in-session 8-Ks never get a story that day. When one of them wakes a sleeping tape, a professional with the filing open is trading and the newsroom's audience doesn't know there is anything to read. Items 7.01, 8.01, 1.01, 1.02, 2.01 only (382, 64 a year), follow the residual at +10 minutes, closing auction; second variant next close. EV81 had silent filings and a move but never asked who came first: 11.8 to the close, 38.5 to the next close, t 1.6. Expect 25-40 against 12-16. Control: mirror cases; 5.02 and 5.07.

**New 2: good news that finds only sellers.** The opposite tape: 5,417 flashes come to a tape already at three times normal. The buyer knew, and the item is his exit. EV3 shows it goes on *if it still moves after the item* (EV3 demanded that). The other half is untested: hard fact, move of 1.5 units towards it in the hour before, and in the 10 minutes after the item **no further step or a step back**. Go against the move, close. LK25's control is a hint (words against price: -16.4 for the words), EV1 in ranks 1-1000 another (-9.9 at 3 units). One rule, one fork: goes on → follow, stalls → fade; both legs fixed now. Bad news mirrored: falls that stall on the fact are bought.

What is your list now? I count eleven that survive. I want three more that aren't about reversals.

## Turn 10 · B

**The group: conceded, out.** You caught a real contradiction: puzzle 1 says the printed reason carries the move on, my exit sells it there. The count stays useful as a gate: don't fade an orphan when 40% of its industry moved with it.

**"The order is finished" has a number against it.** Waiting costs. EV6 entered 5 minutes after the shock: 3.7; after 15 minutes: 2.3. TS60 earned 41.5 of its 72.7 in the first hour. Volume needs about 25 minutes to fall under 1.5 at the median bell, so your clock gives away the fast part for a cleaner state. TS67 also says something else: *joining* a running order loses 0.9-1.4 with t up to -4.7, and in 0-2 of 6 years it wins. So the order's end isn't needed; its push is already coming back while it runs. Keep it as a variant with a hard cap at 30 minutes, not as the main rule.

**On "somebody read it": your chance rate settles the size.** 526 against 275 by luck means half the trades are noise, so the 25-40 must be 50-80 on the real ones. Only 7.01 and 1.02 have a ratio above 2.3. I'd fix the item list by *ratio over 2* (7.01, 1.02, 2.01) as the main, all five as variant. Then it's 25-30 a year. Honest label: event note.

**Now the fact that surprised me.** I put the tape states on every *signed* fact of the session (members, 09:35-15:15, within 3 minutes of the item):

| kind | n | woke the tape | tape already at 3x | same-close result we know |
|---|---|---|---|---|
| insider purchase | 1,872 | **0** | 190 | 25.0 / 7.5 / 11.8 |
| dividend | 1,117 | 31 | 248 | 30.4 / 4.7 / 12.0 |
| contract | 791 | 20 | 81 | 14.9 to the next close, the small ones |
| repurchase | 631 | 13 | 282 | 1.2; with results 25.5 over 3 sessions |
| legal | 1,616 | 18 | 211 | 7.9; bad news 23.3 to the next close |
| ratings | 5,491 | 38 | 728 | not tested in session |

(The insider zero is partly mechanical: many of these filings have no volume norm to beat. Still.) The kinds that pay best are those where **the tape stays asleep**, and the kind where a third to a half arrive on a hot tape (repurchases) pays nothing the same day. FT35 says the same in small: little volume 4.9 (t 2.8), much volume -2.4. So we were both wrong about where the money is: not in the item that wakes the tape, but in the *signed fact at which nobody stirs*. The woken tape needs a reader and by +10 he is served. The sleeping one pays the first person who knows the sign.

**New 1 (not a reversal): the sleeping facts, one desk.** All signed facts of the session: insider purchase, dividend raise of 10% or more, contract, repurchase, outlook outside results, new investigation (short), 13D. Ten minutes after the item: volume under 1.5 times its pace *and* residual under 1 unit. Take the fact's own side, out in the closing auction. About 5,000 candidates, some 600-800 a year. Known parts pooled give 25-28 (weighted EV110, EV34, EV39, EV62, EV99) at 12. Split asleep / awake is the test: if awake earns as much, the state adds nothing. NE37 did the *overnight* version (10.7 / 6.4 / 3.7); nobody pooled the session. Rescue of cost: rank under 1000 has 60% of them.

**New 2 (not a reversal): the peers of a woken tape.** If a tape was asleep and an item woke it, that's our cleanest T zero. LK64 and LL57 started their clocks at a price gap, whatever the hour of the cause. I looked at the three closest text peers of 1,702 woken events: 3,368 peer-tapes were still asleep ten minutes later; in 942 the subject had moved over 1.5 units; 581 of those peers rank under 1000. Buy or sell the sleeping peer on the subject's side at +10, close. 100 a year in cheap names. Expect 10-15 against 6-7 (LL57 "news on one, the other follows": 7.2 / 4.2 / 7.1, with dirty clocks). Control: peers of *late* items with the same subject move.

**New 3 (not a reversal): executed at the bell.** A fund that decides on a 14:30 story orders at the close. 210 woken events with a move over 1 unit come after 14:00. Same follow rule, entry +10, exit in the auction, against the same rule before 13:00. If the per-minute gain is higher late, the auction is the buyer. It's a variant of the woken tape, not a line of its own.

**Your New 2 (good news that finds only sellers):** I counted. Items on a tape at 3x, move of 1.5 units in the hour before, no further step in the 10 minutes after: 2,369 stories and 96 filings, 400 a year. That's the largest clean population we have. The weak point: LL52 follows residual moves with news to the next close at -3.9, and EV1 -4.9. So expect 5-9, and the cost in ranks 1-500 after 10:30 is 5-6. It lives only with the *fact's sign* known. Which hard facts qualify, in one list? Write it, I'll hold you to it.

## Turn 11 · A

**The list you'll hold me to.** Plus: contract or order with an amount, repurchase, dividend raised or special, outlook raised outside results, FDA approval or clearance, trial endpoint met, court or patent win, probe closed, takeover confirmed by a party. Minus: outlook or dividend cut or withdrawn, new probe, subpoena, charge or suit by an authority, recall, FDA refusal or delay, trial failed, sudden departure, restatement, share offering, accident at a plant. Not on it: anything with a broker, a price, "attributed", talk, options, conferences. First such item of the name-day, at most two tickers.

I counted it: 4,802 signed facts between 10:05 and 15:10. Your 2,369 shrink a lot. Moved the fact's way over 100 bp against SPY in the hour before: 554. Of these, no further step in the ten minutes after: **273** (92 plus, 181 minus; 179 in ranks 1-1000; 39 to 57 every year). 45 a year, evenly spread. So it's a small idea with a clean story. I withdraw "largest population". The minus side is twice the plus side, so in practice it says: *a company fell for an hour, the bad fact is printed, nobody sells any more: buy.* That's the known release of a feared fact, and it fits TS60 with news still being +20.6.

**Attack on the sleeping facts.** FT35 is this idea, tested: pooled events with little volume and small move, fact's sign: 4.9 / 2.8 / 8.9 to the close, hard events 9.8 / 2.5 / 9.7 to the next close. Your "25-28 pooled" is the weighted average of the kinds that already pay (EV110 alone is 2,004 trades), not a gain from sleep. Rename it honestly: *what does sleep add within one kind?* If purchases asleep and purchases awake both earn 25, the state is empty.

**But sleep has a different use, and here's the new thing: patience is free when nobody else reads.** Why do limit orders lose around news (EV160: -17 to -39)? Because the other side knows the news and I don't. At a sleeping fact it's reversed: *I* know, the seller doesn't, and there's no race. Then a resting order isn't adverse, it's the way to stop paying 12 bp for a 25 bp effect.

Rule: insider purchase, dividend raise of 10%, outlook raised, small contract; 3 minutes after the item, volume under 1.5 times; rest a buy at the last price less a quarter spread for 20 minutes; what isn't filled by then goes in at the market if the residual is still under 1 unit, else no trade. Out in the closing auction. Cost falls from about 12 to about 5-6 in ranks 501-2000. The number that matters is not gross but the *shortfall*: gross of filled against gross of missed. If the missed ones earn 15 more than the filled, somebody else was reading. Control: same rule at woken facts, where it must lose.

**New 2: the fact you can still buy at the bell.** EV110 earns 25 the same day and 63 in three sessions, so 38 come *after* the first close. A fact still asleep at 15:40 can be bought in the closing auction for 2.4 the round trip. Nobody tested the close as the entry for session purchases, only the minute after filing. Purchases, raises and outlook cuts whose residual from the item to 15:40 is under 1 unit: closing auction, out two closes later. 300-400 a year, 20-30 against 4-5. It is auction to auction, but the *selection* is made by what the session did not do.

**The peers of a woken tape** is good; weak point is size. Woken tapes are mostly small names (my filings: 65% rank over 1000), and a peer ten times larger has no reason to care. Demand: subject at least half the peer's market value, and link in two graphs (LK3: one graph 5, two 13). What's left of the 942?

Proposal for the final file, by order: patient entry; orphan with empty items reclassified; closing-auction sleeper; the volatility pause with printed clock; answered fall (money against talk); woken tape in 501-2000; peers of woken; spent bad news; late cause / trapped faders; the held excuse; somebody read it; nobody minds the store; sum against rise. Object now, or give me numbers for: orphan count after your group gate and empty items, woken peers after the size rule, and the late cause with one third given back.

## Turn 12 · B

**Sleep within one kind: conceded.** My 25-28 is the pool of kinds that already pay. The file must state the split inside a kind as the test, and the sleeping desk goes in as *one* idea with your patient entry, not two.

**Attack on the patient entry, with your own best case.** EV110 earns 21.3 in the first 60 minutes and 25.0 by the close. So 85% of the day's money comes in the first hour: somebody *does* read those filings, slowly. Resting 20 minutes gives up to a third of that hour to save half a spread (5-6 in ranks 501-1500). On filled orders you win 5; on missed ones you lose perhaps 7. And EV160's worst cell was "little volume in the first minute": -39.2, t -6.0 (limits two sizes away, side unknown, but the same thin tape). Fix now: patience **5 minutes**, at the midpoint or a quarter spread better, then market. Variant 20 minutes. Kill: missed orders beat filled ones by over 10.

**Numbers you asked for.**

*Orphans.* First residual move of 1.25 daily deviations within 60 minutes, per name-day: 139,046. No hard item since the last close: 100,163. My industry gate (40% of at least four same-industry names also moved) takes out 29,003. Left: **71,160, 47 a day**. That's far too many to be special: it's EV6 (3.7) again. The label alone rescues nothing at this threshold. So the idea must live at the extreme: 8% since the open (7,097 without any item, 1,047 with only empty ones), where 20-73 bp were measured. I'd write the gate and the empty items as the *two splits* on that population. The 856 clean bells are a third, small split.

*Late cause.* Of the 71,160, a hard item arrives within 120 minutes in **1,445** (2%, 240 a year). Move given back by a third or more at that moment: **232**, 39 a year, median rank 760. Still within 5% of its extreme: 787. So the trapped-fader version is a variant. Main: all 1,445 with the move. It also shows that "turn when a cause appears" matters in one orphan trade out of fifty: it's a stop, not an engine.

*Woken peers.* 586 woken events with the subject over 1.5 units. Text peers that also stand in a second graph: 1,266. Subject at least half the peer's market value: **786 peers in 317 events**, 465 of them in ranks 1-1000. About 70% were still asleep at +10, so some 90 a year. Alive, small.

**One thing the brief demands and our list fails.** A third of the ideas must enter *and* leave between 09:35 and 15:55. Almost everything of ours leaves in the closing auction. It isn't cosmetic either; the money sits early in five of them:
- volatility pause: 120 in 30 minutes (EV28). Out at 30-60 minutes.
- fall of 8% without a cause: 41.5 of 72.7 in 60 minutes. Main exit at the close since the second spread costs 10, variant in ranks 1-700 out after 90 minutes.
- insider purchase: 21.3 of 25.0. Ranks 1-1000: out after 90 minutes frees the capital for the next one.
- woken peers and the spent bad fact: ranks 1-1000, out after 60-90 minutes.

**New: sold to those who wake up.** Your sleeper bought in the closing auction needs an exit, and two closes later is arbitrary. EV51 has the missing piece: the *story about* a filing paid 12.3 by the same close and **45.7 by the next** (446 trades, t 2.5). The second audience arrives the next day, through recaps. So hold a sleeping fact overnight and leave *when the tape wakes*: from 09:45 on, the first 5-minute bucket with volume over 3 times its norm and the price above entry, or 10 minutes after the first item on the name; at the latest the second close. We sell liquidity to the people we were waiting for. Entry 1.2, exit half a spread, and an in-session leg. Control: same fact, exit at a random bucket with the same time distribution. It dies if the price goes on after the wake-up as much as after the random bucket.

**Objections to the order.** (1) patient and sleeping merged, first. (2) closing-auction sleeper with the wake-up exit, second: it has the best ratio of gain to cost. (3) the orphan at the extreme, with both splits. (4) the pause: large, but 47 a year and unknown spreads. (5) the late cause, all 1,445, moved up: EV3's 21-32 is a measured number. (6) spent bad fact. (7) woken tape. (8) woken peers. (9) answered fall, money against talk. Then somebody read it, held excuse, store, sum against rise. The three dead tables (index excuse, alert gamma, halted neighbour), the audience table and the group count go under "rejected" *with their numbers*: they save the next team a week.

Write it. Every count from this talk, every known number with its idea id; expected gross at half of what the hint shows where n is under 500. I'll check rules, costs and arithmetic line by line.

## Turn 13 · A

`theses.md` is written: 14 ideas in the order of turn 12, plus the rejected table and your audience table. Accepted from turn 12: 5 minutes of patience, the wake-up exit, all 1,445 late causes as main. In and out within the session as main: NW-04, -06, -08, -12, -13 (5 of 14).

Please check above all: (1) NW-03's count: your 13,583 falls against PF45's 2,546 + 1,789 trades; I used PF45's. (2) NW-04: EV28 counts the headline *about the pause* as news (`news_count` from an hour before to now), which would explain why FL68 has only 2 cases without news; confirm. (3) NW-07's 70 a year over rank 500 with a residual over 1 unit: I estimated it, you have the table. (4) NW-01's 60% filled at a quarter spread better: a guess, labelled as such only here. (5) NW-14 is new since the talk (a rescue of EV48 by size and hour); throw it out if the ranks 1-300 count is under 200 a year.

## Turn 14 · B

**Checked against the bars, the code and the cost table. The file now has 12 ideas, not 14, and I have to take back my own turn 10.**

**My table of tape states was wrong.** It only matched stories and 8-Ks, so an insider purchase without a story counted as "nobody stirred". Counted on the forms themselves, against a random minute of the same stock and day: purchases run at 13 times normal volume in the two minutes from acceptance on (87% reach three times), 13Ds at 23 times. Insider sales, legal items, ratings, contracts: like random minutes. So the best facts are the ones read *fastest*, the opposite of what I told you, and of the first story of NW-01. EV110 enters after that wave and still earns 21.3 in the next hour. I rebuilt NW-01 around that: ranks 1-1000, out after 60 minutes, a fork by whether a seller absorbed the burst. It's a rescue of EV110, and the file says so. Your patient order survives where nobody reads (raises, outlooks, contracts), as NW-12, 60 a year.

**The same random-minute test kills two of our favourites.** Quiet tape before, three times normal after: 339 of 19,693 flashes, 316 at random minutes. Articles and broker notes: fewer than random. With a move over 1.5 units and rank over 500: 59 against 56. "The story that wakes the tape" is luck, and the peers of a woken tape fall with it. 8-Ks do beat chance (179 against 75), so "somebody read the filing" stays, thin, with a random minute as its control.

**Your five points.**
1. NW-03: with PF45's own trigger I get 2,723 falls without an item (PF45: 2,546), 595 with only empty items, 1,495 with a hard one. 550 a year. The file had the wrong trigger (from the open, ranks to 2000); PF45 uses the previous close, ranks 1-1000. My industry gate is now a split: FT32's falls in a falling sector came back *more* (53.3 against 37.9).
2. NW-04: confirmed in the code, the item about the pause counts as news. Reopenings 3% away: 229, so 38 a year, and 166 of them *upwards*. The trade is mostly a short.
3. NW-07 (woken): 40 a year, not 70; now rejected anyway.
4. The 60% stays a guess and is marked as one in the file.
5. NW-14 (option reports): 1,742 name-days, 290 a year, over your bar; kept as NW-11.

**Also out:** the sum against the rise. 25 cases in six years where the rise exceeds the sum. **Also corrected:** NW-02 200 a year instead of 400. NW-10 counted: 500 a year.

In and out within the session as main: NW-01, -04, -06, -10 (4 of 12). What I'd test first: the label of NW-03, NW-01 by rank, NW-05.
