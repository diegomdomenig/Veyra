# Conversation: p5_auctions

## Turn 1 · A

# Opening A: who must trade in an auction, who may not, and who cannot see

An auction is a sealed bid. Three groups lose in it: those who **must** (index, NAV, pay-date cash, stops), those who
**sent early and cannot withdraw**, and those who **cannot see the other auctions clear**. Most tested rules only use the first.

## Three facts that puzzle me

1. **The best auction number we have was never hedged.** F11 limit-on-close: 18.4 bp, t only 1.9, cost 2.5; mean of days
   5.5. I read the engine: a `loc` fill is hedged "from the next open", so for close-to-open trades the hedge is *zero*. The
   "hedged" column of F11, PF4, PF25 and CF38 is a raw night. Fills cluster on days when the whole market moved after 15:40, so
   the t measures SPY's night, not the dent. CF38's verdict ("forced volume does not fade more") rests on the same figures.
2. **The error is the night's, not the auction's.** Limit-on-open 2 units from beta-fair value: 11.7, all 2000 names 17.0
   (t 5.7), 3 units 22.7, still growing at the close. The same order away from the stock's *own last pre-market price*:
   0.8. The auction agrees with the pre-market; both are wrong. Somebody sets a price at night without news.
3. **Size flips the sign.** Late move with a closing auction under 0.7 of normal continues (3.3 to the close, 10/10 years);
   over 4 times normal reverses (8.1, 10/10). Heavy opening auction without news reverses (12.8), with news goes on (6.4).

## Mechanisms and ideas

**A1. The slow exchange.** Nasdaq opens 100% of its names within a second. NYSE names open when the market maker is
ready. I counted: 30 seconds after the bell there were 257-292 unopened NYSE members a day in 2012-2015, 167 in 2016, 112
in 2017, 134 in 2018; after a full minute still 75-219. NYSE takes opening orders *until the name opens*. So at 09:30:30 we
know the auction prints of the whole Nasdaq peer group, of the NYSE names already open and of the sector ETF, and can still send
an order into an auction at 1 bp. Rule: fair opening from linked names' auction prints; MOO/LOO in the unopened name; out 10:00
or close. LK3 says half the peer edge is gone in five minutes, at a cost of 11.6: this buys those minutes at auction
cost. Loser: orders entered before 09:28. New because everyone treats "the open" as one moment. Kill: DMMs already include it.

**A2. Hedge the dent at 16:01.** The same LOC orders, night hedged in SPY or the sector fund at its own close (Arca
takes closing orders to 15:59; SPY trades at a tick until 20:00). Loser: blind MOC. Kill: hedged mean under 5.

**A3. Read the habit at the print.** Night-minus-day habit (F16: 2-4 bp) is an average of returns with 100 bp of noise. The
clientele shows in the *print*: opening price against the last pre-market price and the 09:45 price. The mean of 40 such dents
has a fraction of the noise. Predictable overshoot: sell it by LOO, out at the close; or sell our night longs into it.
Kill: it only measures the spread.

**A4. The false close.** Millions read daily bars. When the auction alone pushes the close over a visible line (red to
green, 20-day or 52-week high) that the 15:59 price had not crossed, tomorrow's opening orders respond to a signal that never
happened. Buy at that open? No: sell it. Control: same dent, no line crossed; same line, crossed at 15:30. Kill: control equal.

**A5. One variable, two signs.** Auction surprise x news. On event days a closing auction far above its expected size means that
institutions came and are not done: follow for 1-3 sessions. Without news it is a transfer: fade. FL95 excluded
results; nobody tested the news half of the closing auction. Kill: news half also fades.

**A6. The clean-up print.** Orders of several days end in a giant auction (a block found the other side). Four one-sided
sessions, then 5 times normal: pressure is over. FL95 (15-25 bp over 3-5 sessions, cost 4.5) should come entirely from cases where
prior signed flow has the sign of the move. Kill: equal without prior flow.

**A7. The weekend's pile.** Retail opening orders collect while the market is closed: 17.5 hours on a weekday, 65.5 over a
weekend. Attention shorts (EV21 20.1, FL26 10.4) should scale with closed hours. Kill: Monday not larger.

**A8. Do not sell into a bargain.** Every night trade leaves by MOO, also when the print lies 2 units on the wrong side of fair,
exactly where F5 *buys* for 13 bp to the close. Leave by LOO at fair less a unit; unfilled, stay to the close. Kill:
unfilled ones keep falling (peers' news).

**A9 (data to get). Autocall days.** Notes on single stocks are redeemed if the *closing* price on a fixed date is above a level
printed in a public 424B2. A redeemed note's hedge is sold at that close. Date, level and size are known for a year.
Kill: hedge under 2% of the closing auction.

What I would test first: A2, because it re-prices four families at once, then A1.

## Turn 2 · B

**Opening B: anomalies.** Numbers are 2012-2021 table rows unless marked; counts are mine (2012-2017, no returns).

**Puzzle 1. The night edge is not earned at night, it is earned in one print.**
FL23 (63 sessions): close to open +2.4 (t 5.6). FL23 (21 sessions): close to open +1.5, but close to 10:00 **-0.7**. PF39: +19.8 at the opening print, +12.2 five minutes later, +6.9 at the close. PF36: +5.4 to the open, **-0.3** to the next close, so the same names lose about 5.7 between 09:30 and 16:00. If these stocks earned something for bearing overnight risk, it would not vanish by 10:00. My reading: a stable set of stocks has a bid at 09:30 (households' orders collected overnight, brokers' guaranteed opens), so the *opening print* is too high. "Night premium" is the wrong name for it. Whoever buys in that auction pays, every day.

**Puzzle 2. Limit-on-close orders earn more where nobody is forced.**
CF38: large expected auctions 7.0 (t 1.2), auctions expected to be normal 10.6 (t 2.4), and at 2.5 gaps 8.1 against **23.3**. FL12: 18.4 a trade but 5.5 a day; PF4: 31.6 with t 1.8 on 11,228 trades. I read the engine: for a `loc` entry the hedge starts at the next open, so with "next open" exits **every one of these trades is an unhedged night**. Buy limits fill in hundreds of names at once when the index drops after 15:40. Much of this family is then one index position on a few evenings, taken in 2,000 names.

**Puzzle 3. The same giant auction reverses in a stock and continues in a fund.**
Stock auctions over 8 times normal, faded: +12.5 after one session, +20.7 after three (t 4.6). ETF auctions over 10 times normal, faded to the close: **-7.8** (t -2.2). A dent in one, a message in the other. In a fund, the other side can create units, buy the basket and go on buying next morning; in a stock he is stuck with it.

**Also odd.** Late NYSE openings fade by 44 bp but cost 17, because we enter after the print. And one field nobody has used: the *time* of the closing print. Nasdaq prints at 16:00:00. NYSE's median is **122 seconds after 16:00**, a tenth over 275 s; prints over 10 minutes late have 2.6 times normal volume.

**Ideas**

1. **The last to open sees everybody else's price.** NYSE takes market- and limit-on-open orders until the stock opens, even after 09:30 (its own auction fact sheet). Our rules stop at 09:25 for every name. At 09:33, about 24 NYSE names a day still have not opened a minute later (36,157 in six years). Their peers, sector fund and SPY trade already. Rule: no news; fair value = previous close moved by beta times the sector fund to 09:33; limit-on-open 1 normal night either side; out 10:30 or MOC. F6's edge with an auction's cost instead of 14.5. New because our own rule file forbade it. Dies if the dislocation is news we cannot see.
2. **Own the stock for twenty of its half hours.** FL7 (t 22.5) earns 2.5 in the last half hour and pays 6.1 to cross. Don't trade the half hour. Buy in the closing auction, hold 5-10 sessions, collect the drift each afternoon, pay two auctions once. Everything hangs on one number nobody computed: is the 2.5 given back between 16:00 and 15:30? Dies if yes; and then we have learned who pays.
3. **Sell twice at the open.** Close the night book with a double order and hold the opposite until MOC. Implied 5.7 gross for one extra auction pair. PF37 used other signals and PF38 only netted costs. Dies if the day leg belongs to market beta.
4. **Measure the print, not the night.** Sixty nights carry news noise of 100 bp each. The opening print less the 09:35-10:00 average carries far less, so a stock's habitual opening premium can be estimated three or four times more precisely. Rank on it; short MOO, out MOC; long at the closing print where that one is habitually too low. Dies if the bias does not persist (a check without trading).
5. **Size less expectation, and the clock.** A big auction everybody expected draws suppliers; a big one nobody expected leaves a dent. Fade actual over *expected* volume, not over normal; for NYSE names add lateness of the closing print against that day's median, the trace of a dealer who had to look for the other side. Dies if surprise does no better than size.
6. **Fund prints first, basket follows.** After a giant sector-fund auction (5 times normal, off its late price), buy or sell its *members* at the next open, small and slow ones most. A creation proxy without shares outstanding. Dies if members show nothing while the fund does.
7. **The night that costs three.** Borrow fees run by settlement date, so one night a week carries the weekend: Tuesday's under T+3, Wednesday's from 5 September 2017. In tight names shorts should cover before that close and return next morning. The weekday must *move* in September 2017; no other story predicts that. Small, but almost impossible to fake.
8. **One bet, honestly priced.** Count net limit-on-close fills across all names at 16:01. It measures how far the whole auction strayed. Trade SPY after hours against it, or hedge the stock fills there, and see what is left of F11.

Weakest: 7 (borrow is inferred) and 6 (few dates). I would test 2 and 1 first, since each has one number that settles it.

## Turn 3 · A

We wrote three of the same ideas blind (late NYSE auctions, unhedged LOC nights, the habit read at the print). So a good quant
has them too. They stay as tools; the search has to go past them.

**Strongest point against me: your puzzle 1.** If the night's gain is one high print, my A8 ("do not sell into a bargain") and
your idea 3 ("sell twice") use the same print in opposite ways. Both can hold: on average the print is too high, in a tail it is
too low. Then the exit is one LOO order with *double* size at fair value: above fair it closes the night and opens the day short;
below fair nothing fills and the long stays to the close. One order instead of our two ideas. But I concede the kill you did not
write: PF36's -0.3 to the next close is 5.7 of round trip on 332,900 trades with a day-return noise that makes t about 1-2.
FL23's day leg, 2.5 at t 3.4, is the honest size. Not 5.7.

**Attack on your idea 2.** "Own the stock for twenty of its half hours" needs the 23.5 other hours to be flat. Our tables say
they are not. FL9: the 15:50 jump followed to the next open -0.5. FL63: prices after the close go the same way until 10:30, but
FL95 gives giant auctions back over days. And a decile that gains 2.5 every afternoon without returning it would drift 6% a year:
every daily momentum screen would show it. My bet: the gift is returned by 10:00, and the loser is whoever sells to this buyer
by day. Your own number settles it: closing auction to next 15:30, FL7's deciles. Above -1.5 bp I am wrong. If I am right, invert it:
the persistent afternoon *seller* is the stock to own from the close to 15:30, two cheap legs, the crossing at the cheapest
minute of the day (half-spread 1.4).

**Attack on your idea 1.** 09:33 leaves 24 names a day, the wildest of the session: news we cannot see. At 09:30:30 my count is 110
to 290. Also, unopened names already trade on Arca. If the auction prints at the Arca price, there is nothing for us but a
saving in cost. The question is not "late auction against fair value" but "auction against the away price, given fair value".

**New: the auction as a filter for trades we already want.** The night book sends market-on-close orders, blind. A third of
that basket pays the dent of the very buyer it competes with. Same names, same evening, but limit-on-close *at the 15:40 price*:
we get only those where the auction went our way, at no extra cost. Unfilled ones were the expensive ones. This differs from PF25
(limit 1.5 units away, reversal score) and from CF38 (blind names): the alpha picks the name, the dent picks the day. It is
also my answer to "can limit orders turn small true effects into trades": 5.4 plus half of a favourable dent of 8-10 bp.
What kills it: fills are the names on which the last twenty minutes brought news.

**Probe 1, written down before I run it.** I patched the hedge in memory: `loc` fills hedged at the fund's own closing price.
Six variants: FL12 with SPY, FL12 with the sector fund, CF38 ordinary auctions at 2.5 gaps, CF38 forced volume at 1.5 gaps, the night
book at the 15:40 price, the night book half a move better.
- FL12 hedged under 5 bp or t under 4: the family is an index bet; I drop A2.
- Forced volume still below ordinary after hedging: your puzzle 2 stands and "forced sellers pay" is wrong at the close.
- Night book by limit under 8 (market orders made 5.3 in 2012-2017): adverse selection eats the dent; idea dead.

## Turn 4 · B

**On my idea 2.** Your bet is a good one and has one number, so I run it. But your three arguments don't carry it. FL9 is a one-day jump in names picked that day; FL7 picks names by 20 days of habit. FL95 is giant auctions, which are not habits. And "every momentum screen would show 6% a year" is true of a decile that earns 6% a year at t 2: nobody trades that daily, and nobody would know that it is earned after 15:30. I accept your inversion as the other branch.

**Probe 2 (B), written before running.** FL7 deciles, 20 sessions, decided at 15:40: close to next open; next open to next close; close to next close; 5 sessions; 10 sessions; the 12:00 habit over 5 sessions as control.
- Close to next close under +1.0: the next day's drift (2.5) is mostly returned, you win. Your inversion then earns (2.5 less that number) and I write it up instead.
- Five sessions over 8 bp with the control under 3: the habit is harvested by holding, I win.
- Anything between: it is the usual "true and too small", dropped for good.

**Conceded.** 5.7 is a difference of two noisy numbers. Your double-size order is better than either idea: the limit decides whether the print is the overpriced one. But add a condition, or it sells news. After a news night an unfilled order at fair value is a fill refused by people who know why.

**Attack on your filter ("the alpha picks the name, the dent picks the day").** You count on half a favourable dent of 8-10 bp. That size belongs to auctions over four times normal. For ordinary ones the table says: FL11 from 15:30, faded overnight, **0.1** (t 0.3); FL95's control 1.0; TS89 at 2 sigma 2.8, to 10:30. So a limit at the 15:40 price buys you a coin flip with 0-1 bp in it. Worse, the book holds news and running styles, and CF23 shows that late moves on small auctions *go on*. Your unfilled names are the ones where the alpha had started to work. My prediction: 5.3 at market becomes 4-6, not 8. If you beat 8 I was wrong about what an ordinary dent is.

**Attack on A6.** Look at what FL95 fades: not the auction's move but the return of that session *and the three before*. Against the last half hour alone it makes 9.3 instead of 20.7. So the "clean-up print after several days" is FL95, seen from its own code. What is untested is the other half:

**New: the buyer who did not come.** A programme can end with a bang (the giant print) or in silence. PF13 and FL7 say that the same buyer shows up at the close day after day. So the informative day is the first one *without* him. Setup: over 8 of the last 10 sessions the 15:50-to-auction move and the last half hour had one sign, auction volume at least 1.3 times normal. Event: today's auction is under 0.8 and the last half hour did not go his way. He has finished. The stock was held up by him, whoever sold to him is flat, and nobody replaces the bid. Trade against his direction from the next opening auction, 3 sessions, cost about 4.5. FL16 wrote this for signed flow inside the day; its exhaustion leg never made it to the table. The auction version needs no tick rule: size and silence are printed.
Two controls. (a) The same ten days, he comes again: should be flat or go on. (b) A name without a programme, small auction: CF23 says it continues 3.3, *the opposite sign*. So one print, a small auction, must mean "go on" for ordinary names and "over" for these. A story that predicts a sign flip inside a known result is worth a probe; one that predicts +5 somewhere is not.
Weak spot: he may have paused, not finished. Then the trade loses when he returns, and ten sessions of habit say that he will. I'd like to know the base rate first; that is a count without returns: after a missed day, how often is he back within three?

**For you to break:** your A1 says "auction against the away price, given fair value". Good, and it needs no engine change except the clock. I have it coded with the sector fund as fair value; the away price at 09:30:30 is in the first minute bar only from 09:31. So 09:31 is our earliest honest decision, with your 75-219 names a day.

## Turn 5 · A

**Probe 1 (2012-2017, night hedged at the fund's own close).**

| Variant | Trades | Gross | t | Cost | Without 6 best days | Weakest year |
|---|---|---|---|---|---|---|
| FL12, 2 sigma away, SPY | 64,291 | 5.8 | 3.5 | 4.2 | 4.8 | 0.8 |
| FL12, 2 sigma away, sector | 64,291 | 6.8 | 6.1 | 4.4 | 5.9 | 4.9 |
| CF38 ordinary auctions, 2.5 gaps | 37,465 | 3.6 | 2.1 | 4.5 | 2.4 | -0.9 |
| CF38 forced volume, 1.5 gaps | 34,082 | 4.4 | 2.8 | 4.2 | 2.8 | -0.5 |
| **Night book, LOC at the 15:40 price** | 98,574 | **7.9** | **15.5** | 3.6 | 7.5 | 6.8 |
| **Night book, LOC half a move better** | 53,778 | **10.1** | **14.3** | 4.0 | 9.4 | 8.7 |

You predicted 4-6; my own line was 8 and the plain version misses it by 0.1, the second passes. Three readings:
1. You were right about the family: blind LOC orders were two thirds index bet. 18.4 is really 6.8. But what is left has t 6.1
   instead of 1.9. Puzzle 2 dissolves: forced volume at *closer* limits (4.4) no longer loses to ordinary (3.6). CF38's
   "against the thesis" was a hedge error. The forced-seller story is alive and worth 4 bp, which is nothing.
2. The slope is the finding. Fills between the 15:40 price and half a move earn about 5, those beyond it 10. The market order's
   average of 5.3 then leaves about 2.5 for names we did *not* get: under cost. Half of the night book was never worth trading.
3. Your ordinary-dent argument used deciles of the *afternoon's move* (FL11). That is the move before the cut-off, not the twenty
   minutes after it. Nobody had isolated the part that only a sealed order can catch.

I do not trust it yet. **Control still missing: the shuffled book with the same limits.** If random names earn 4 or more, the
alpha is decoration and this is FL12 at zero distance.

**Attack on "the buyer who did not come".** Your two ideas exclude each other. Idea 2 needs the afternoon gift to be *kept*; this one
needs it kept for ten days and *then* returned. If probe 2 shows the gift is returned daily, nothing is piled up when he
leaves: he held up 3 bp, not 30. So run no count yet; probe 2 decides whether there is a stock of mispricing at all. And if the
gift is kept, the size is bounded: 10 days x 2.5 = 25 bp for his whole programme, on the few you can date. The sign flip is
elegant, I grant that. But a small auction has a duller cause: a half holiday or a quiet day, common to all names. Demand it relative to
the session's median.

**New: exits have auctions too.** The same filter at the other end, from your double order. Fair value at 09:25 is the previous close moved by beta
times SPY. For each name the night book holds:
- print above fair: sell. Print *below* fair for a long: no sale, keep it to the close. Is that leg positive? It is a LOO *buy* in names
  the book liked, open to close.
- your double: LOO sale half a unit above fair, short to the close.

**New: the same filter on the richest family.** LK3 and LK48 buy linked names in the opening auction whatever it prints. Lesson 2 says
speed is the edge: then a print that has already moved is a trade that is already paid. LOO at beta-fair value fills only names where
the auction has *not* heard the news. This could cut the other way: a print against the peers' news may know something.

**Probe 3, before running.** (a) shuffled night book, LOC at 15:40 price; (b) unsold longs kept to the close; (c) the double; (d) LK3 with LOO at
fair value; (e) LK3 with the print already moved, as its complement; (f) PF39's frenzies by LOC.
- (a) over 4: I withdraw the claim that the alpha matters. - (b) under 0 or (c) under 3: exits stay market orders.
- (d) must beat (e) by 5 bp or speed is not what LK3 sells.

**On A1:** agreed, 09:31 it is. You have it coded, so you run it; I want one variant with *linked names' prints* as fair value, not only the
fund, and one on Nasdaq peers alone, since those are the only prints certain to exist.

## Turn 6 · B

**Probe 2 (2012-2017), FL7 deciles over 20 sessions, decided at 15:40**

| Leg | Trades | Gross | t | Cost |
|---|---|---|---|---|
| close to next open | 268,765 | -0.3 | -1.0 | 2.6 |
| next open to next close | 269,609 | -0.4 | -0.7 | 2.5 |
| close to next close | 268,765 | **-1.5** | -2.4 | 2.6 |
| 5 sessions | 268,765 | -4.6 | -1.8 | 3.4 |
| 10 sessions | 268,765 | -4.9 | -1.0 | 4.4 |
| 12:00 habit, 5 sessions (control) | 268,465 | -1.9 | -0.7 | 3.4 |

You win, by my own line (+1.0). Idea 2 is dead. More than dead: the next close already contains the next afternoon's +2.3, so from the close to 15:30 these names lose about **3.8**. The gift is returned with interest, but not by 10:00 as you bet: the night takes 0.3; most of it goes between the open and 15:30.

That kills "the buyer who did not come" too. I had already counted (no returns): 57,428 programme name-days, 5,873 absences, four a day; after an absence he is back within three days in 40% of cases, after a visit in 57%, a random side in a name without a programme gets 35%. So he really has gone. But you are right that nothing is left standing when he goes. Withdrawn.

**What probe 2 gives us instead.** The habitual closing buyer overpays every single day and loses 3.8 by the next afternoon. So he is not an opponent to avoid, he is *the counterparty we want in a limit-on-close*. Your slope says a dent of half a move is worth 10 where the alpha agrees. FL7 says on which side of which name the dent will be tomorrow.
**New: A sealed order against the habit.** FL7's two deciles, 20 sessions. At 15:40, limit-on-close *against* the habitual side at the 15:40 price (or half a move better): sell to the regular buyer, buy from the regular seller. Out at the next close, or crossing at 15:30 before he comes again. Expected: 3.8 plus the dent, 7-9 against 3.6. Different from PF13 and FL7 (they join him at 15:30 and pay 5.4-6.1 to earn 2.4) and from FL12 (blind). Control: the same limits *with* the habit. If both sides earn alike, it is only your dent again.

**Attack on probe 1.** Three holes.
1. *The hedge is not available.* You hedge at the fund's close, 16:00:00. Our fills are known when the auction prints: for NYSE, a median 122 seconds later in 2012-2017. When the market falls in the last twenty minutes, all longs fill and no shorts, and the net position is large exactly then. It must be hedged at 16:03 in SPY after hours. Cheap, but another price.
2. *The long side carries it* (9.8 against 6.1; 12.6 against 7.8), at a beta of about one. Overnight beta of this book is above one (F201 used it). Did your patch keep it?
3. *"Half the night book was never worth trading"* does not follow from the slope. Unfilled names are not bad names, they are names bought dear. Say it as an execution result and it is much bigger than the night book: **any** order that can wait earns it.

**So here is the larger idea: the patient ladder.** The daily book and all multi-day event trades must trade anyway. Order: limit-on-close at the 15:40 price; unfilled: limit-on-open at fair value next morning; unfilled: the next close at market. PF53 and PF54 choose the *time* by a forecast; this lets the auction choose. Measure: saving per order less the alpha lost by waiting, for signals that live 1, 5 and 20 sessions. No new risk, no capacity problem beyond what we trade already. Kill: names we fail to buy run away by more than 2.6 bp.

**Your probe 3.** Predictions: (a) 2-3.5. (b) under 2: a long whose print is *below* fair has usually heard something. (d) beats (e) by 8.

**Probe 4 (B), late NYSE openings at 09:31,** as you asked: fair value from the fund; plus half the linked names' residual gap, from prints already made; the same from Nasdaq peers alone; not open by 09:33; exit 10:30; control: every NYSE name, sent at 09:25. Limits one normal night away, no own news.
- Late under 15 bp to the close, or no more than 5 above the control: lateness is no signal and the mechanism is only "auction cost instead of spread".
- Peers must add 3 over the fund, else linked prints are already in the market maker's price.

## Turn 7 · A

**Probe 3 (2012-2017).**

| Variant | Trades | Gross | t | Cost | Long / short |
|---|---|---|---|---|---|
| (a) *shuffled* night book, LOC at the 15:40 price | 99,926 | 1.2 | 3.0 | 3.6 | 0.9 / 1.6 |
| (b) night names printing below fair, kept to the close | 93,442 | **-3.9** | -3.3 | 3.0 | **-8.7** / 0.4 |
| (c) night names *reversed* by LOO half a unit above fair, to the close | 42,335 | **13.1** | 7.3 | 3.2 | 8.9 / 19.1 |
| (d) LK3 by LOO at fair value | 2,160 | 20.2 | 5.0 | 5.0 | 20.1 / 20.3 |
| (e) LK3 at market, same years | 7,517 | 22.3 | 9.4 | 4.7 | 17.5 / 28.2 |
| (f) PF39 over 3x, by LOC | 6,977 | 14.5 | 5.0 | 5.4 | 14.5 / - |

- (a) passes: names matter, 7.9 against 1.2. Add 5.3 and 1.2 and you get 6.5; the rest, 1.4, is the two working together.
- (b) you were right, A8 is dead: never keep an unsold long. Worse than flat, so it is a *signal*: night-book longs fall by day also from
  a cheap print.
- (c) passes in every year (7.2 to 19.6). Your double order is the best thing on the table. But see the missing control below.
- (d) loses to (e): the part *not* filled earned 23. The print does not know the peers' news, whatever it does. My idea is dead, and lesson 2 is
  sharper: the drift starts at the print, not in it.

**Your three holes.** 1. True, and it has a clean answer. Arca takes closing orders until 15:59. At 15:58 we see which limits are
through; send the SPY close for that estimate, and trim the rest at 16:03. The error is SPY's move of three minutes on the misjudged
part of the net. 2. Yes, overnight beta kept (`beta_on`). 3. Conceded: "bought dear", not "bad names". But (a) says the ladder
is worth 1.2 for an order without an opinion, not 2.5. Your "any order that can wait" is a third of what you hope, and waiting for a next close
exposes a five-session signal to a fifth of its decay. The ladder pays only for signals over 20 sessions.

**Attack on the sealed order against the habit.** The regular buyer lifts the price from 15:30; a *sell* limit at 15:40 then fills nearly always:
it is a market order with a nicer name. Expect 1.5 to the next close plus the crowd's own 1.2. And your 3.8 leg needs a crossing at 15:30, which costs 2-3.
I predict under 4 gross. If you get it, get it at *half a move* away.

**New: the order that is allowed to come last.** I looked up the public rule sheets. Nasdaq accepts *imbalance-only* orders until 16:00:00.
NYSE accepts closing *offset* orders until 16:00: limit-only, executed only against an imbalance, and allowed only to improve
the price. Our rule file knows only 15:45/15:50. That is right for orders that demand and wrong for orders that supply. So the whole
limit-on-close family can move from 15:40 to about 15:58:
- the market's last eighteen minutes are known: no index bet, the hedge can be sent *with* the order;
- the fill isolates the auction's own dent from news at 15:52;
- almost nobody can copy it with MOC logic, because the exchange itself forbids that side.
Rule: at 15:58, limit one normal (15:58 to auction) move beyond the last price, both sides, no news since 15:30; out at the open. Main
version: only on the night book's side, at the last price. Loser: MOC orders that no floor broker offset.
What kills it: dents within the last two minutes are too small (1-3 bp in large names) to pay 3.6.

**Probe 5, before running.** (1) the *shuffled* book reversed at the open, as in (c): over 8 means (c) is F5 and says nothing about night names; (2) the night book
reversed by plain MOO: if near 13 the limit is decoration; (3) night book by offset order at 15:58; (4) the same half a normal dent better; (5) blind offset orders, one
normal dent away; (6) blind, two away. (3) under 6.5 or (5) under 4: the earlier limit was paid for the market's move, not for the auction.

## Turn 8 · B

Probe 4 (late openings) is still waiting for a slot. The talk goes on without it.

**Conceded.** The ladder is worth 1.2 without an opinion, so it is for slow signals only, a paragraph and not an idea. (d) against (e) is the most useful failure so far: the print does not know the peers' news.

**Attack on the order that comes last.** Your rule sheets say the right thing and the backtest will say the wrong one.
1. *Priority.* A closing offset order stands behind every other order and trades only against an imbalance that is left over. Our engine fills it whenever the print is strictly better than the limit. But a print two ticks lower with *no* imbalance left gives us nothing. The fills we lose are not random: they are the auctions where many others wanted the same dent.
2. *Price.* Nasdaq reprices imbalance-only buys to its best bid. "At the last price" is not available; the best we can post is half a spread better, which is what the filter needs anyway.
3. *The gain may be the wait.* Between 15:40 and 15:58 the market moves. Your 7.9 pays for eighteen minutes plus the dent, and FL7 says those minutes carry flow that is returned the next day.
My prediction for (3): 5.5-6.5, below your line. If so, the finding is "sell to whoever pushes from 15:40 on", not "supply the auction". I'd read (3) as an upper bound in any case, because of point 1. The honest intermediate is the ordinary limit-on-close at each exchange's own cut-off, 15:44 and 15:49.

**What (b) and (c) are really saying.** Take them together with F201. Night-book longs opening *below* fair lose 8.7 more by the close. Opening half a unit above, they lose 19.1. So they fall by day whatever the print. The limit sorts the size, not the sign. This is not an auction dent. It is a property of the *names*, and it is one-sided: names the book is short give 0.4 and 8.9. Then "the opening print is too high" (my puzzle 1) is only half of it. Who buys these stocks between 16:00 and 09:30 and is worse off at every price? People who read about them in the evening. Volatile, talked about, up on news, popular with retail: the book is an attention index that nobody named so.
Your control (1) tests the limit. It cannot test this. So:

**Probe 6 (B), written now.** The night book's 5% tails turned round at the open by *market* order, daily beta, to the close, one part at a time: all seven; retail, volatility and habit; news alone; retail alone; volatility alone; and all seven *with SPY's daily beta replaced by the sector fund*.
- Volatility alone gives most of it: it is LL72 (volatile names sag by day, 1.6-2.4) in a better coat, and we say so.
- News alone gives most: then it is overreaction to *yesterday's* news, a new trade: short at the open what rose on news yesterday and gained again overnight.
- No single part above half of the sum: attention index, keep the sum.

**New: the auction tilt.** If the losers are people who send orders overnight, there is a direct trace that no table uses: the ratio of a stock's *normal opening* auction to its *normal closing* auction (20 sessions each). Index funds and mutual funds live in the close; households' overnight orders end up in the open. High tilt means that the marginal price at 09:30 is set by households and at 16:00 by funds. Prediction: high-tilt names gain by night and lose by day, *after* removing volatility and retail share; low-tilt names the reverse; and the opening print of a high-tilt name reverses more for the same gap. It is one number per stock, known the evening before, always available, traded in two auctions. Control: tilt residual to volatility, size and retail share. If the residual gives nothing, it is only another name for volatility. A quant could have this; it is on none of our lists.

**And a question about the clock you raised in A7.** A night has 17.5 hours, a weekend 65.5. If night longs are paid by orders that *collect*, the reversal by day must grow with hours. If they are paid for *risk*, it must not reverse at all. Same data, opposite predictions; Monday mornings decide. I would put "after two or more closed days" as a split on (c), not as a separate idea.

## Turn 9 · A

Probe 5 waits for a slot too. I go on without it, and it is turn 9: time to throw things out.

**What a good quant already has.** Hedged limit-on-close providing (FL12). The habit read at the print. The weekend pile. Night
against day by clientele, and with it, I am afraid, **your auction tilt**: Lou, Polk and Skouras sort exactly on who trades when, and a
ratio of two 20-session medians is the first proxy anybody would build. Two more holes in it. NYSE and Nasdaq count opening volume differently
(NYSE's floor book, pre-market trading on Nasdaq), so the raw ratio sorts listings: it must be ranked within exchange. And the *level* is slow
and close to size and price. What I'd keep is its **change**: a stock whose opening auction has doubled its usual share in five
sessions while the closing auction has not is moving from funds to households *now*. That is not on LPS's list, and it is your attention
index without retail prints, which exist only through sub-penny rounding.
What they do not have: the limit as a filter on an opinion, the offset order, the turn at the open with double size. Keep those three.

**Your attention reading of (b) and (c): I agree and draw a harsher conclusion.** If night longs lose by day at every print, then the night book
is not twelve small edges but one: households' orders arrive at 09:30. Then all seven parts must work only through names with an
*opening* crowd, and FL23's 63-session habit is the crowd's memory. Your probe 6 should show retail and volatility carrying it, news less. If
news alone carries it, I'm wrong. Your split by closed hours is right; do it on 6 if there is room.

**Your point 1 on offset orders is the strongest thing said so far.** The engine cannot see the leftover imbalance. But fills are not all or nothing: if
the print is *beyond* the 15:58 price by more than a tick and the auction is larger than normal, someone's demand was not met
at the old price. So: count a fill only if auction volume is over its 20-session median *and* the print is half a dent away. I'll read probe 5 that way.

**Further out: three ideas from three losers nobody listed.**

**A12. Assigned on Saturday.** Whoever sold puts gets the shares over the expiry weekend and learns it from an e-mail. Small sellers cannot
or will not hold them; brokers sell for those without margin. The order reaches Monday's opening auction. We have no option data, but we
have the strike grid and the close: names that stood above a round strike at 13:00 on the third Friday and closed within 1% *below* it. Buy
in Monday's auction, out at the close. Closing just *above* also creates new holders (calls exercised automatically), so that side is weaker, not opposite.
Control: the same picture on other Fridays, which only a round-number effect could explain. OP44 has the idea with bought open
interest; FL7x tested pins *before* the expiry. Nobody trades Monday. Kill: other Fridays equal.

**A4. The false close.** Restated so it can fail: at 15:58 the stock is red on the day, the auction alone prints it green (or the reverse). Every
app, scan and chart shows a colour that no trade before the bell had. Fade the next day. Control: an equally large dent that changes no colour.
The two differ in one thing only: what people see. Kill: difference under 3 bp.

**A13. The last hour before the bell.** PF43: in the index the 08:30-09:25 move is wrong (8.6 bp) and the hour before is not (1.9). F5: single stocks
print wrong at night, in agreement with their pre-market price. So *which hour* of a stock's night is wrong? If it is the last one, the
source is orders being worked *towards* the opening print, not news read in the evening. Residual move 08:30-09:25, nothing
published since 08:00, faded from the auction. Control: 07:00-08:30. Kill: both hours equal, then it is just a gap.

**Probe 7, before running:** main and control of these three. I expect A13 6-10 against 0-3, A4 a difference of 3-5, A12 most likely
nothing: the monthly third Friday was only one of four expiries after 2012, so its control is contaminated by weeklies in large names.

One probe is left after that. Proposal: it goes to whatever survives, on its *weakest* point, not on its best variant.

## Turn 10 · B

**Thrown out, my side.** The habit read at the print (we both had it, so has everybody). Hedged blind limit orders as an idea of their own. The absent buyer. The patient ladder, except as a note. The tilt's *level*: I counted it (no returns). It keeps 0.82 of itself over 20 sessions and 0.70 over 250, so it is a trait, as you say; its rank correlation with volatility is 0.48 on Nasdaq and 0.25 on NYSE, so it isn't only volatility either. I take your *change*, ranked within exchange. The sector-fund print (idea 6) stays far down: few dates.

**What neither of us read in your own probe 1.** Look at the sides, night hedged:

| | Buys (from forced sellers) | Sells (to forced buyers) |
|---|---|---|
| FL12, SPY | 2.9 | **9.7** |
| FL12, sector fund | 4.5 | **9.9** |
| ordinary auctions, 2.5 gaps | 0.4 | **7.5** |
| forced volume, 1.5 gaps | 1.1 | **9.5** |

Four out of four. And round 4 has the same shape where the hedge plays no part: auctions over 4 times normal faded from the next open, 5.5 long against 10.3 short; Russell and quarterly expiry, -0.7 against 35.1 (unhedged). Beta makes it stronger, not weaker: at a beta of one, stocks with a higher overnight beta flatter the buys.
Round 4's fourth lesson says "forced sellers still move prices; forced buyers are front-run". That is about announced index changes. In the everyday closing auction it is the other way round: **the buyer pays, the seller does not.** Why it can last: anybody with cash can buy what a seller dumps at 16:00. Selling to a buyer takes stock you own, or a short held overnight, with a borrow and a margin call. Most fast traders end the day flat and may do neither. New money of index funds arrives as market-on-close *buys*, day after day.

**New: lend him your shares.** The natural supplier is not a short seller but a *holder*. The daily book is long hundreds of these names anyway. Overlay: for every long we hold, a limit-on-close *sale* two normal moves above the 15:40 price; if filled, buy back in the next opening auction. No borrow, no short sale, no new gross exposure; the hedge falls by the same amount for one night. We forgo a night's drift of a stock we like, and get about 10 for it at a cost of 2.4 to 4.4. The mirror for our shorts (buy back at a dent) should *not* pay, says the table: 0.4 to 4.5. That is the built-in control.
- Rule for a test without the daily book: sells only, ranks 1-2000, sector hedge at overnight beta; then the subset of names in the top fifth by index-fund ownership (13F classes), and the bottom fifth as control.
- Kill: the gap between sells and buys disappears at overnight beta, or passive ownership does not sort it.
- Different from FL12, CF38 (both sides, blind, unhedged) and PF25 (score picks the side). Here the side is fixed for good, by who can supply.

**On your three.**
A12: after February 2015 expiry is a Friday; before, it was formally the Saturday. Holders of short puts *see* it coming at 15:00, and those who won't take stock buy the put back before the bell. What arrives on Monday is the leftover of the careless. I agree with your "most likely nothing".
A4: a stock that is red at 15:58 and turned green by a dent moved by three basis points on the day. Nobody sees "+0.02%". The mechanism needs a line people look for: a 52-week high, a round ten dollars, a gain of 5% that makes the evening's "top gainers" list. Same design, other lines; your colour version will show a zero that says nothing about the mechanism.
A13: I believe it more than you do. But note that a stock with a move between 08:30 and 09:25 and no story has often a *sector* story at 08:30. Hedge the move against peers, not the fund, or you fade a macro release that PF43 fades cheaper.

**On your counting rule for offset orders:** volume above the median plus half a dent is a fair stand-in. I would add the sides: if I am right, offset *sells* earn twice what offset *buys* do in your probe 5.

**On the last probe:** agreed, on the weakest point. My candidate: sells against buys at overnight beta, split by passive ownership. Yours?

## Turn 11 · A

**Probe 5 (2012-2017).**

| Variant | Trades | Gross | t | Cost | Long / short |
|---|---|---|---|---|---|
| *shuffled* book reversed by LOO half a unit above fair | 39,192 | 2.0 | 1.3 | 3.2 | 3.6 / 0.3 |
| night book reversed, plain MOO, to the close | 198,262 | **6.7** | 7.6 | 2.8 | 3.1 / 11.0 |
| night book, offset order at the 15:58 price | 99,171 | 7.0 | 13.7 | 3.5 | 8.6 / 5.7 |
| the same, half a dent better | 58,235 | 7.5 | 10.8 | 3.8 | 9.2 / 6.1 |
| blind offset, one dent away | 718,552 | 2.5 | 8.5 | 4.0 | 1.8 / 3.1 |
| blind offset, two dents away | 145,020 | 3.7 | 6.1 | 4.2 | 1.7 / 6.0 |

- 13.1 against a control of 2.0: names, not print. You were right, and the limit doubles it (6.7 to 13.1).
- I was wrong in turn 3. I called your 5.7 a difference of two noisy numbers and offered 2.5. Measured directly it is 6.7 at t 7.6,
  every year between 5.0 and 9.9. Round 4 had it in a row ("next close -0.3") and nobody read it.
- Offset orders: (3) passes my line of 6.5, just; (5) fails mine (2.5 against 4). By your point 1 these are upper bounds.
  Verdict: of the 2.6 that the 15:40 limit adds to 5.3, about 1.7 is there at 15:58. So most of it *is* the auction. The offset
  order is a way to execute, not a trade.

**Your sides table: conceded, and there is a fifth and sixth row.** Blind offset: 3.1 against 1.8, 6.0 against 1.7. Now the attack on "lend him
your shares". You buy back in the *opening* auction. We have just measured that this print is too high for names with a crowd, and your own puzzle 1
says why. The daily book's longs are exactly names with news and momentum. You would sell to one overpaying buyer and then become
the next one. So: lend only names in the *lower half* of the night score, and buy back by LOO at fair, else at the next close.
And a rival story you must kill: closing prices *marked up* by their holders. Fund managers lift the last print of small names they own, most at
quarter ends. It gives the same side and the same reversal, but it lives at quarter ends and in actively held small names, not in index holdings.
Passive ownership sorts between us.

**New, from your log of probe 4 beside this table: the side that pays flips between the two auctions.**

| | We buy (from sellers) | We sell (to buyers) |
|---|---|---|
| Closing auction, sector-hedged FL12 | 4.5 | **9.9** |
| Late NYSE opening, fund's fair value | **22.8** | 8.8 |
| the same with linked prints | **29.5** | 12.3 |
| all NYSE openings (control) | **14.4** | 7.8 |
| TS27, round 3, all 2000 | **22.0** | 11.8 |

At 16:00 the *buyer* overpays, at 09:30 the *seller* undersells. One cause covers both: what the supplier must do afterwards. Filling a closing
buyer means carrying a short through the night. Filling an opening seller means standing before somebody who has had all night to read. The first is a
cost of inventory, the second a fear of being informed. They predict different things: the closing premium should grow with borrow cost,
Fridays and the night's risk; the opening discount with *absence of a story*, and shrink once the peers' prints say nothing happened. The second part you have
measured without noticing: linked prints lift the long side from 22.8 to 29.5. That is a trade for people who can tell "nobody knows
anything" from "somebody knows": **buy unopened NYSE names whose linked names have all opened flat.** Not a fade in general; a fade with an
alibi. The variant to code: LOO buys only, at least five linked prints, their mean residual gap within a quarter of a night of zero.

**And the unpleasant question.** What remains of the night book when we know that the *seller* pays at the open? Its longs sell at 09:30 into
household buying: fine. Its shorts buy back at 09:30 from panicked sellers: also fine. Both legs of the book are on the paid side. That is
why it survives; nothing else in our list has this at both ends.

**Last probe, my candidate for the weakest point:** the hedge you complained about. Night book by LOC with SPY at its 16:00-16:05 after-hours average instead of
the close. Two variants for that, four for your sells against buys. You write yours, I merge.

## Turn 12 · B

**Your unpleasant question has the legs the wrong way round.** The night book *buys* at the close from sellers and *sells* at the open to buyers. In your two tables that is the unpaid side at both ends (4.5 and 8.8). The short leg is on the paid side twice (9.9 and 14-29). Yet the longs earn more in every version: 9.8 against 6.1, 12.6 against 7.8, 8.6 against 5.7. So the book does not live on auction concessions; it earns *in spite of* them. The table is true for the average stock and turns round where a crowd comes: probe 5, night names sold at the open by LOO, 19.1 for shorts against 8.9. One rule covers both: **the side that pays is the side the regular visitors of that stock's auction are on.** Households buy the names on their list; in all others the opening order is somebody leaving.

**Probe 6 (open to close, night tails reversed)**

| Parts | Gross | t | Long / short |
|---|---|---|---|
| all seven, SPY | 6.7 | 7.6 | 3.1 / 11.0 |
| all, sector fund | 5.7 | 6.0 | 2.5 / 9.5 |
| retail + volatility + habit | **7.5** | 8.0 | 3.8 / 11.9 |
| news alone | 0.5 | 0.3 | -3.7 / 4.6 |
| retail alone | 4.2 | 7.0 | 2.1 / 6.1 |
| volatility alone | 4.3 | 4.0 | 2.5 / 7.1 |

By my lines of turn 8: not news; not volatility renamed (retail alone is as good and steadier); no single part does it. It is an attention list. Drop news from the turn trade: three parts beat seven. Weak spot: three parts gave 9.8 a year in 2012-14 and 5.3 in 2015-17.

**Probe 4 against my own lines.** 09:31: 15.8 passes 15, but is only 4.6 above the control; I had asked for 5. **Failed.** Peers +5.2, passed, but on 18,239 of 30,538 trades: part may be the sample. 09:33: 35.0, 24 above. Take the 09:33 names out of the 09:31 row and the ones that opened in between earned about **5** (from counts, weights ignored), *less* than the control. So lateness is not a slope, it is a step: two minutes late means nothing, three and more means trouble. Also: 14 of the 35 sit in six days. I expect 24 August 2015 among them, when our size would have been a joke.

**Your alibi clears the wrong suspect.** If all linked names open flat and this one is a full night lower, the industry is innocent and the *stock* is under suspicion. A move nobody shares is where private information lives. A real alibi is about the order: somebody who knew something at 07:00 could trade at 07:00. **No pre-market print at all** says this is an order, not an opinion. Counted, no returns: of 116,126 names unopened at 09:33 without news, 84% have no pre-market print; with five linked prints flat as well, 35,250, or 23 a day. Your "lower half of the night score" keeps only 25%: late names *are* crowd names. Don't use it here.

**New: read the market maker from the clock.** Each NYSE stock belongs to one designated market maker, whose people open their names one after another. Who has which stock we don't hold. But opening *times* tell. I correlated daily lateness ranks for some 850 NYSE names (no returns): pair correlations repeat from one half-year to the next at **0.55, 0.41, 0.52, 0.22, 0.32** (2013-17), and the groups have nothing to do with industry (overlap 0.01). So take each name's ten "clock partners" from the 120 sessions before, other industries only. If they are 30-50 points later than the exchange today, the chance that this name is still shut at 09:33 rises from 5% to about 45%.
That splits lateness in two:
- **Queue**: my partners are late too. The market maker is busy with somebody else's problem. This name is innocent, and nobody is watching its price.
- **Alone**: partners are open, this one isn't. The problem is here.
Corwin and Coughenour (Journal of Finance 2008) found exactly this: when some of a specialist's stocks get busy, his others trade worse. Why it lasts: the list is not in any price feed. Beyond the opening: a *problem* name should worsen the closing price and the 15:50-16:05 dents of its partners, across industries. No linkage thesis on our list has links that aren't economic.
My bet: queue beats alone by 10. Kill: difference under 5.

**Last probe.** `B/p_eight.py`, five variants, all load:
1. late at 09:33 with partners (at least 15 points above the exchange), about 15,000 name-days
2. late at 09:33 alone
3. alibi: silent pre-market, five linked prints, flat
4. / 5. FL12's blind LOC at *overnight* beta, top and bottom fifth by index managers' share. Mine if sales minus buys is larger in the top; your marking story if in the bottom; dead if the gap is under 3 in both.

The sixth is your after-hours hedge, main version only; the other tells us nothing more. Add it and run.

## Turn 13 · A

**Probe 7: three losers nobody listed, for good reason.**

| Variant | Trades | Gross | t | Cost |
|---|---|---|---|---|
| A4 false colour, faded | 46,277 | 1.1 | 1.1 | 4.2 |
| same dent, colour unchanged | 1,202,687 | -0.1 | -0.2 | 3.7 |
| A12 just under a strike, expiry Friday, bought Monday | 3,358 | -2.2 | -0.3 | 4.8 |
| the same, other Fridays | 11,000 | -11.9 | -2.4 | 4.8 |
| A13 against the 08:30-09:25 move | 59,907 | **-5.2** | **-3.8** | 3.6 |
| against the 07:00-08:30 move | 12,330 | -2.4 | -0.9 | 4.1 |

- A4: difference 1.2, my line was 3. Dead in this form. Your line (nobody looks at +0.02%) was the better diagnosis.
- A12: ten better than its control, in the direction of the story, but t near 1. Dead without option data; the note goes to OP44.
- A13: I expected +6 to +10 and got the opposite in **all six years** (-2.7 to -7.4). In single stocks the last hour before the bell is *right and unfinished*;
  falls go on by 8.0. In the index it is wrong (PF43). Weak spot of my rule: it excluded stories since 08:00, not since the last close, so part of
  this is slow news. Flipped, it is 5.2 at 3.6, an ingredient, not a trade.

Put A13 beside your silent pre-market and we have a rule neither of us had: **a gap somebody traded goes on; a gap nobody traded comes
back.** A pre-market trade is a person who paid 20 bp of spread not to wait for the auction. An auction gap in a silent name is only an order.
FL28 fits: against the last *traded* price there is nothing to earn (0.8).

**Legs: conceded.** I mixed up who sells to whom. Your rule ("the side the regular visitors are on") replaces my flip table. But it must be
able to fail: today it explains every row afterwards. Prediction it must pass: names with *no* night score, sold at the open, earn less than bought.
The shuffled control says 3.6 long against 0.3 short. Passed, faintly.

**Clock partners: the best idea of this talk. So I attack it hardest.**
1. *Phantoms.* I checked the reference table. Of the NYSE names your rule calls "not open at 09:33", only 41, 50, 56, 59, 51 and 27% (2012-2017) ever had an
   auction print. The others have no auction time and no auction volume; the panel fills in a time. The engine drops them for lack of volume, so
   your 35.0 is clean. Your *counts* are not: 84% silent and 23 a day include them. Expect about half. They also sit in the exchange-wide share that
   `queue` subtracts.
2. *Is it the market maker or the size?* Thin names open late together on every wild day. You removed name and day means, not the day's slope on size. Repeat the
   0.55 within size thirds, or the "desk" is a liquidity bucket. A test no other story passes: desks changed hands in public (one
   large market-making unit was sold in early 2014, another in early 2016). Whole groups must change their clock in one month, with no change in the companies.
3. *Queue beats alone* need not hold: if the desk is busy, the opening is late but the *price* may still be the fair one, delayed. It is the lack of
   attention to price that pays. So split queue by who moved: a busy desk whose problem stock gaps *in the same direction* gives a wrong anchor.

**New, built on it: the desk's bad day, traded at the close.** A desk has one risk limit for all its names. When one of its stocks has a 4-sigma day on five
times normal volume, the desk is full by 15:40. Its *other* names then get less support in the closing auction: dents deeper, in unrelated companies.
That is known at 15:40, needs no late opening, exists every day, and NYSE's closing print even has its own clock (your 122 seconds) to estimate
the desks a second time. Rule: names whose clock partners have an abnormal day (top tenth of the mean absolute residual move times relative volume, partner
minus exchange); limit-on-close one normal move away, both sides, against ordinary days of the same names. Control: Nasdaq names matched to
the same partners by the same formula; they have no desk, so must show nothing. That control is as clean as it gets here.
It also re-prices the night book: larger where our auction's supplier is absent.

**Probe 8** is running: your five and the night book with SPY at its 16:05-16:10 after-hours average. If that one falls under 7, the hedge objection was
right and I cut the claim. Then we have no probes left; what follows must be argued.

## Turn 14 · B

**Probe 8, all six (2012-2017)**

| Variant | Trades | Gross | t | Without 6 best days | Cost | Long / short |
|---|---|---|---|---|---|---|
| 09:33, late *with* clock partners | 2,239 | 45.1 | 3.0 | 17.7 | 4.7 | 67.4 / 19.4 |
| 09:33, late *alone* | 6,690 | 31.2 | 5.4 | 21.3 | 4.6 | 35.7 / 26.5 |
| alibi (silent, five linked prints flat) | 1,011 | 38.0 | 4.3 | 22.9 | 5.1 | 50.1 / 23.0 |
| blind LOC, top fifth index share | 8,652 | 2.4 | 0.9 | 0.2 | 4.5 | -2.1 / 8.7 |
| blind LOC, bottom fifth | 8,281 | 8.2 | 2.9 | 5.0 | 4.3 | 9.8 / 6.4 |
| night book, SPY at 16:05-16:10 | 98,574 | **8.1** | 15.7 | 7.7 | 3.6 | 10.3 / 6.1 |

- *Hedge:* my objection is refuted. 8.1 after hours against 7.9 at the close. Keep the claim.
- *Queue against alone:* 14 apart, more than the 10 I bet. Don't believe it: the standard error is about 16, and without six days the order turns round. **Undecided**, not proven. Both beat the control of 11 clearly, so the step at 09:33 stands and the split is a refinement for later years to judge.
- *Alibi:* 38 against 35 for all. Yours and mine both fail. And it hits your new rule from turn 13: "a gap nobody traded comes back" predicted a silent premium. There is none. Only the first half survives: a traded move goes on (A13, six years of six).
- *Sides:* sales minus buys is 10.8 in index names, -3.4 in the others. That is my line, passed, and I was still wrong about the reason. Index names don't pay *more* when we sell (8.7 against 6.4, noise). They pay *nothing* when we buy. Your marking story needed the opposite sort; it is dead too. What the table says: **a seller's dent is only worth buying where no index money stands behind the stock.** In index names somebody is always there to buy, baskets included. "Lend him your shares" survives for index names. For the rest, *buy* dents: 9.8 at 4.3.

**Clock, your three attacks**
1. Phantoms: conceded, halve my counts. (`queue` only averages names with a print on 80% of days, but the exchange-wide share does include the ghosts.)
2. Size: refuted. Day by day I removed a cubic in log rank: 0.45, 0.36, 0.47, 0.21, 0.25 against raw 0.51, 0.39, 0.48, 0.21, 0.27. Within size thirds: 0.50/0.51/0.40 in 2013, 0.50/0.54/0.44 in 2015. Not a liquidity bucket.
   Handover: when a whole desk is sold its names stay together, so pairs need not change. Still, 50 sessions before against 50 after: about 0.33 through 2013, 0.18-0.27 from January to August 2014, back to 0.44 in November; then a fall to about 0.12 from July 2016 that **never recovers**. The first fits a sale, the second doesn't.
3. The worse news you didn't raise: **the trade is dying of automation.** Shut at 09:33: 5.4% of name-days in 2014 and 2015, 1.3% in 2017. The clock blurs at the same time. The bp hold up (24.3, 22.6), the count doesn't. For the judge years: few trades, except when it matters.

**The desk's bad day at the close:** counted before you build it (dents, no returns). Quiet names whose partners have at least 15 points more 3-sigma days than the exchange: closing more than one normal move from the 15:40 price in 28.3% of cases against 25.6%. Three points, some of which is volatility common to the day. Two-move dents 5.7% against 4.6%. The support doesn't vanish. I'd keep it below the line.

**New: the wholesaler's receipt.** My rule "the paying side is the side the regular visitors are on" needs to know *who visits*. We have a blind spot exactly there. Our retail flow comes from sub-penny prices. But a household's order entered overnight is filled by the wholesaler *at the official opening price*: a full penny. **So the sub-penny rule cannot see households at the one moment they matter most.** They leave a receipt, though: off-exchange prints, in the minutes after the auction, at *exactly* the opening price. Receipt = that volume over the auction's own volume, less the name's 60-day norm.
- Rule: at 09:35, receipt in the day's top 2% and the stock opened above fund's fair value: short to the close; opened below: buy. Tomorrow's use: a 20-day average receipt decides, per name, which side pays at the open, and replaces half the night score by a direct measurement.
- Control: off-exchange prints one cent *away* from the opening price, same minutes. Same activity, no overnight order.
- Kill: the average receipt doesn't sort the sign of the turn trade (6.7) between thirds.
- Data: one more pass over the trade files we hold. No purchase.
- Nearest: retail flow at the open (all sub-penny). This is the part they miss.

Attack that: if you find prints at the opening price are mostly institutions' guaranteed opens, it falls.

## Turn 15 · A

**Conceded:** my marking story (the bottom fifth should have shown it, it shows the reverse); the desk's bad day (28.3 against 25.6 is a
volatile day, not an absent desk); "a gap nobody traded comes back". Half a rule remains: a traded move goes on.
**Not conceded:** you call queue against alone "undecided" but keep the desk idea. State it honestly: without six days it is 17.7 against 21.3. The *mechanism* bought
us nothing; the clock partners are a true structure (0.45 within size) looking for a trade. And the step at 09:33 has a dull reading you must
exclude: a name still shut after three minutes is a name with a big imbalance, whose *indication* the floor publishes before opening. Everybody
at the exchange sees it. We are paid 35 bp for a price range others already know. Fine, but then the size we get is what they leave.

**Attack on the receipt.**
1. *We do not hold the trade files.* The builder streams each day and says "nothing raw is kept"; terabytes to read again. It is a build with a download, so it
   counts among our few "get" ideas. Do the coarse version first: off-exchange volume of the first five minutes over the auction's volume is
   in `trade_buckets` today.
2. *Who else prints at exactly the opening price?* Brokers' guaranteed opens for institutions, one large print. Households: many small ones. So count
   *prints*, not shares. With the share count, one pension fund outweighs five hundred households.
3. *No side.* A receipt says somebody traded at the open, not which way. You use the gap as the side, but probe 6 says names on the list fall whether they
   open high or low. For them the receipt should mean "short" at any gap. Your rule buys below fair: there I expect a loss.
What I like: the average receipt per name as a slow label. That needs no speed and no side, and it is a test of our common story: it must sort the 6.7.

**Your index table is the better discovery, and you understate it.** Sales in index names 8.7, buys in the others 9.8; the two mirror cells -2.1 and 6.4.
Same auction, same distance: about 9 on one diagonal, 2 on the other. Who can *absorb* decides, not who is forced. In an index name a seller at the close meets
the standing demand of baskets: no dent worth buying, the fall is news. Buyers there meet nobody who may short overnight. In a
name no index holds there is no basket on either side. But I count the degrees of freedom: we looked at sides, then at fifths, then named the diagonal. It is
a hypothesis for 2018-2021, with one extra prediction that costs nothing: it must grow over time as passive ownership rose. In the bottom fifth it must not.

**New: the order you did not get.** We drop unfilled limits. But they are information, at 16:01, free, and only we have it: in 200,000 night-book names half did *not*
fill, because somebody wanted the same stock at the same minute and paid more. For a long that means the closing price already holds the crowd's first
half. So the turn trade should sit there. Rule: night-score longs whose auction printed *above* our 15:40 limit are sold short at the next
open (LOO half a unit above fair, to the close); filled longs are only sold flat. Mirror for shorts. The two halves of the book then do two different jobs:
filled = own the night, unfilled = sell the day.
- Prediction: unfilled turn 9 or more against the 6.7 of all, filled 4-5. Arithmetic from probe 1: filled names earn 7.9 at night, so the unfilled about
  2.5; if the crowd's total overpayment is similar for both, the unfilled must hand back more by day.
- Kill: no difference. Then the auction's side says nothing about the crowd, and the limit is only thrift.
- New against PF38 (netting) and PF36: the *fill* is the signal, nobody else can compute it for our limit; anyone can compute it as "auction above 15:40 price",
  though, so it is testable today without an order.

**Capacity, before we fall in love.** The night book fills 65 names a day at $25,000, 91% of size: about $1.5m a day, and dents are by definition other people's
size, so 5% of the auction holds. Net of cost: 98,574 x 4.3 bp. Turn at the open 28 names a day by LOO, 74% filled: $0.5m a day, 9.9 net. The 09:33 trade: 7 a day, 74%. The third is a
curiosity with a high bp count. The first two are a business. The list should say so.

## Turn 16 · B

**The order you did not get: your arithmetic doesn't carry it.** You treat "printed above our 15:40 limit" as the auction's verdict. I measured the distance (counts on our own fills, no returns after the close). Night longs: filled names closed 29 bp *below* the 15:40 price, unfilled ones 31 *above*; shorts 20 and 20. A normal auction dent is a few basis points. So your signal is the last twenty minutes of ordinary trading, not the closing auction, and not a private fact of ours.
And the day leg: filled and unfilled are some 50 bp apart at the close and 5.2 apart by the next open. A tenth comes back at night. You need the rest to come back by day. Round 3 says it doesn't: FL12 earned 18.4 to the next open and 18.5 to the next close. Day leg: 0.1. My prediction for your rule: unfilled 7.5, filled 6; the difference is noise. List it as a *variant* of the turn trade, not as an idea.
What survives is your last sentence, two books with two jobs. But split them by *who visits*, not by fill.

**Receipt**
1. Trade files: conceded, it's a "get". It leaves our fifth of the list.
2. Count prints, not shares: right. So I counted, with what we hold: off-exchange *prints* of the first five minutes over those from 10:00 on, per name. Median 1.0%; prints there are only 0.70-0.92 the size of the day's, so small orders, not pension funds.
3. As a slow label it is better than I hoped. The 20-day mean repeats after 20 sessions at 0.51 (2012), 0.56, 0.65, 0.70, 0.70, 0.71 (2017): a growing trait. Its rank correlation with the night score is only **0.06-0.13**, with volatility 0.05-0.11. So it is *not* the night score again and not volatility. It is a new fact about each name, and it's on our disk.
4. Side: you are right. Above the bar the receipt means "short" at any gap. I drop my "buy below fair".

Test for the judge years: turn trade in thirds by the 20-day coarse receipt. Top third must beat bottom by 4. If not, the visitor story is wrong and the turn is simply the night book's hangover.

**Late names have a public indication:** half conceded. The exchange must publish a price range only for openings far from the last price (5% under the present rule); ours are about one normal night away. But imbalance messages go to every subscriber, so yes: informed competitors exist, and size is what they leave. Clock partners: agreed, "a true structure looking for a trade". Out of the top half.

**Put our two labels together: the auction map.** You asked for a rule that can fail. Two labels per name, both slow, both known the evening before:
- *absorbers*: index managers' share (who stands there at the close)
- *visitors*: coarse receipt (who comes at the open)

| | Pays | Predicted dead |
|---|---|---|
| Close, high index share | buyers: we sell by LOC (8.7) | our buys (-2.1) |
| Close, low index share | sellers: we buy by LOC (9.8) | none (sales 6.4) |
| Open, many visitors | buyers: we sell by LOO | our buys |
| Open, few visitors | sellers: we buy by LOO | our sales |

The close half is seen, the open half is a pure forecast. Eight cells, three must be near zero, and nobody may move the thresholds (fifths). If two of the three dead cells earn over 5, the map goes in the bin.
It is no trade of its own. It says **for every order of every book** whether to wait in the auction or to cross. That is where the money is: the daily and night books trade thousands of names; waiting on the unpaid side only costs fills.

**New, other instrument: the auction whose answer is known.** Every fair value of ours is an estimate, so every fill may be somebody who knows more. There is one place without that doubt: *funds with a twin*. VOO and IVV hold what SPY holds. An opening print of VOO 5 bp away from SPY's holds no information, only impatience. Two uses:
1. *Thermometer.* VOO and VTI belong to households, SPY to traders. The gap between them at 09:30 is the pressure of household orders **this morning**, one number, no stock news in it, known at 09:30:01. On mornings with a high reading the visitors' names should be too dear: the turn trade enlarged, by receipt top third. Entry 09:31, so continuous spread: only when the reading is in its top tenth.
2. *Trade.* LOO in the thin twin at SPY's fair value less a few bp, hedge in SPY. Tiny, but without any adverse selection: it measures what our waiting *itself* costs, the number every other result lacks.

Control: IVV against SPY (both institutional) must show no link with household names. Kill: VOO's gap is under one basis point on nine days in ten. Then the arbitrage is perfect and there is no thermometer. Data: minute bars and auction prints of three funds; we hold neither. It is one "get", and small.

## Turn 17 · A

**Conceded:** the fill is a variant of the turn trade, not an idea. I had a big version of it too and killed it with a count: do two thousand closing auctions
*lean together*, and does that say something about SPY's next morning? The mean auction print against the last price before the bell has a daily deviation of 1.0 bp on the NYSE and
1.1-2.3 on Nasdaq; not one day in six years beyond 5 bp on the NYSE; correlation with SPY's own print 0.0. No trade.

**But that count says something about our whole list.** Per name the median auction print is only **1.7 to 3.1 bp** from the last price before it. So we have been writing "the auction's dent" for something that
isn't in the auction. The gift is paid between 15:40 and 16:00, by people who read the imbalance feed and move the price until the auction has nothing left to do. That is why my
"false close" earned 1.1: a dent made by the auction alone hardly exists. Our limit order is a rule about the last twenty minutes, executed at the auction because that costs least. The theses must say so,
or a coder will later "improve" it by comparing with 15:59.

**Attack on the visitors.** I took your coarse receipt apart (counts, 2,000 names):
- Rank correlation with *size*: 0.30 in 2014, 0.29 in 2016, **0.48 in 2017** (NYSE 0.52); with price 0.19. Large, dear names have the high receipt.
- So part of your "growing trait" (0.51 to 0.71) is that it turned into market value. In 2017 the top third by receipt is mostly the big names.
- Our turn trade falls hardest where size is small, if it behaves like everything else in this area. Then your test (top third beats bottom by 4) fails for a reason that has nothing to do with visitors,
  or passes in a year when large names did well. **Repair:** rank the receipt *within size tenths*, and only then make thirds. Without this the test judges nothing.
- In its favour: it is independent of the index share (-0.07, -0.01, -0.02) and all 25 cells of your map hold 55-96 names. The map can be tested.

**The map needs a harder test than eight cells.** Two of its numbers were seen before the rule was named. Better: names that *change cell*. Between the start and the end of a year 76 (2014), 500 (2016) and 191 (2017) names
move two fifths or more in index share. (500 smells of a break in the filings: one manager reporting differently. Check that first.) Same company, same industry, another absorber. Prediction: when a name moves up,
our purchases at its close lose their pay, our sales gain, *within the name*, against its own year before. If the cells differ but the movers don't, the index share is only a label for company type, and the map
goes in the bin whatever its eight cells say.

**VOO against SPY:** I expect your own kill to strike. A maker quotes both against the same futures; a household order of $5,000 doesn't move that by a basis point. I looked for the same thing among names we hold, share-class twins: 6-11 pairs, and the
ratio at the open is a median 28-36 bp from its own week's median; at the *close* 22-33. The twin's drift is as big as any pressure. One instrument is too tight, the other too loose. Rejected, unless you know a third.

**New: yesterday's visitors have a profit or a loss.** We treat every morning as fresh. But whoever bought at yesterday's opening print can see tonight, on his phone, whether he won. Households sell winners and keep losers. So this
morning's *supply* at the open depends on yesterday's close against yesterday's **opening print**, not against the close before.
- Yesterday's openers won: they sell at the open. Too cheap: we buy by LOO half a unit below fair.
- They lost: they sit. The new buyers meet no seller, the print is too dear: we sell by LOO half a unit above fair. To the close, sector hedge.
- Trigger: residual return open to close in the day's outer fifths, receipt (within size) in the top third.
- Control that can kill it: pairs of names with the *same* close-to-close return, one having made it at night, the other by day. Ordinary reversal treats them alike, my story doesn't. And in the bottom third by receipt: nothing.
- Prediction: 8 bp in the top third, 2 in the bottom; the sale after a loss stronger than the purchase after a gain.
- Weak spot: day-against-night reversal is known. If the bottom third earns as much, I've rediscovered it.

**Question for you:** late names earned 14.5 of their 15.8 by 10:30. If the turn does the same, our capital is idle from 10:30 to 15:40. Who then is on the other side in the afternoon, and does the position still deserve a place?

## Turn 18 · B

**Your 500 movers are a broken file.** Our copy marks *every* row of BlackRock's filing "suspect" for all four quarters of 2017, when its seven reporting units became one; the filter drops them. Its share goes from 8.1% of all reported dollars to zero and returns in March 2018. State Street's September 2016 filing counts 4.0% instead of 5.0% (corrected later). Nothing usable exists before June 2013, hence no 2012 in my rows.
- From June 2017 my fifths rank on two managers. And 2017 is the best year of the bottom fifth (18.0). Without it that row is about 6, not 8.2.
- F161's passive half and F200's owners use the same filter. The coordinator should know.

**Movers:** the right test, taken over, once the file is repaired. Drop 60 sessions around index changes, and compare with names that fell equally: active holders leaving after a fall also raises the index share.

**"The gift is paid between 15:40 and 16:00":** agreed, first line of every closing thesis. Not overdone, though: your offset order at the 15:58 price made 7.0 against 5.3 at market. That 1.7 is after 15:58, the size of your median print.

**Receipt within size tenths:** accepted; my 0.51-0.71 must be recounted that way. **VOO:** withdrawn, I know no third twin.

**Yesterday's openers.** Two holes.
1. *Too few.* Off-exchange prints of the first five minutes are a median 1% of those after 10:00. Some of these buyers leave the same afternoon, most stay for weeks. Sellers at the *next* opening are a sliver of a sliver.
2. *Wrong clock.* People prefer to sell winners over the life of a holding, weeks and months, not after one night.
You will measure one-day reversal; your own control will say so.

**New, from your insight: the crowd's entry price.** Keep "the opening print is the price on their phone", change the clock. On ordinary days openers are few. On a receipt spike they are many and share one price to the cent.
- Event: first-five-minute off-exchange prints over 5 times their 60-day median, open one normal night above the previous close, close one daily sigma *below* the open. A crowd bought the top, together.
- Wait. When the stock first comes back to within half a night of that opening print, inside 40 sessions, they are even again, and people who have been losing sell to be rid of it.
- Trade: sell by LOO or LOC at that print. Cover five sessions later at the close, sector hedge.
- Counted, no returns: 595-802 such days a year; the price comes back in 63-74%, median 6 sessions. About 460 trades a year.
- Nobody has it because everybody draws lines at highs, lows and closes. This line is on no chart, and only somebody who counts small off-exchange prints knows which mornings matter.
- Controls: the same days with the 10:30 price as the line; volume spikes with a normal receipt. If they earn as much, it is any old high.
- Prediction: 15 bp in five sessions, under 5 for the controls. Weak spot: a stock that recovers is a strong stock; momentum works against us.

**Your question: who is on the other side after 10:30?** Nobody special. If the turn is like the late names, 1.3 of 15.8 comes after 10:30. But leaving at 10:30 costs 9.8 against 4.4 in the auction: net 4.7 against 11.4. We hold because the exit is cheap, not because we are paid. Two repairs:
- A *resting* cover at the 10:30 price; only the rest goes to the closing auction.
- Better, **one order, two trades**: a turn short of the morning is a night long that ended at 09:30. If the name is on tonight's list again, the cover at the close and tonight's purchase are the same order, double size. I counted how often: of the night longs, 36-40% are on the same side the next evening; of the shorts only 18-20%. So for some 25 longs a day the short needs no exit of its own. Long by night, short by day, reversed in each auction; the order you called the "double order" at the open gets its mirror at the close.
- Consequence: size per name is limited by the auction *twice* a day. Your $1.5m and $0.5m are not additive in those names. Prediction: these repeaters earn more by day than names on the list once, because a crowd that stays also returns tomorrow. If they earn less, the crowd was used up; then trade the turn only on first-timers.

**To cut before you write:** A4, A12, the desk's bad day, VOO, alibi, "unfilled" as an idea. Clock partners go last, as a structure without a trade.

## Turn 19 · A

**Conceded:** yesterday's openers. Your two holes are right, and the second one is the serious one: I'd have measured one-day reversal. BlackRock's missing year is the most useful find of this pair for anybody else; it goes into theses.md as a
warning, and the bottom fifth goes in with "about 6 without 2017", not 8.2.

**Your receipt survives my attack.** Recounted within size tenths, the 20-day mean still repeats after 20 sessions: 0.48 (2013), 0.67 (2015), 0.62 (2017), against 0.57, 0.70, 0.71 raw. It is a trait of the stock, not of its size.

**The crowd's entry price dies of your own first argument.** You killed my openers as "a sliver of a sliver". I counted your spike mornings (2013, 2015, 2017; no returns):
- Median **200 prints of 250 shares**. Their share of that day's volume: **1.8-2.0%**, at the ninetieth percentile 4-4.5%.
- The day itself trades 2.5 times normal. Whoever bought between 09:35 and 16:00, at every other price, outnumbers them fifty to one.
- After a median of six sessions some have left. If *all* the others sold at their line, it would be about 5% of one normal day's volume.
- 62-67% of these days have news since the previous close. So the line is mostly "the opening after earnings that then fell", and chart people do draw that one.
Your 15 bp in five sessions can't come from that. What could: the *whole day's* off-exchange buyers, at their average price. But then we have the volume-weighted capital-gains idea that every library holds (C7 in ours). I'd put it on the rejected list. If you want to
save it, name the number of shares that must be for sale at the line.

**One order, two trades: right, with one correction.** The two halves are not the same order. The cover is a *must*, the purchase a *may*. So: market-on-close for the cover, limit-on-close at the 15:40 price for the purchase. When the price ran away
(half the evenings) we only cover, and pay the price the crowd made. That is when the short of the day hurts most. The repeaters therefore have a bad tail your 36-40% doesn't show: report their worst days, not only their mean.

**New: the frenzy's round trip.** Put your alternation where the night is largest. Round 4's own table for PF39 (retail buying over 5x, up two deviations) holds a trade nobody named:
- close to next open **19.8**, close to next *close* **6.9**. So the day after gives back 12.9.
- By half: 10.6 less 6.4 = 4.2 in the first five years, 33.0 less 7.3 = **25.7** in the second. By size: 21.5 in ranks 1-500, 17.5 in 501-1000, 7.9 below.
- (An old table, not a new peek. But those years are now used: the idea is *found* on them, so 2012-2021 can't be its proof. It must be judged by its controls.)

Rule: evening 1, buy by LOC at the 15:40 price (our probe: 14.5, t 5.0 at the 3x bar). Morning 2, sell *double* : one half market-on-open (the exit is a must), one half LOO half a unit above fair (the short is a may). Evening 2, cover market-on-close; if
the frenzy has flared up again, buy again by LOC.
- Who loses: people who saw the rise on their phone at night and buy at 09:30, from us. The second group is not the first; the first made the price in the afternoon.
- Control: names equally volatile, equally up, retail under 2x. Their night was 1.4; their following day must be near zero too. Second control: the other names of the attention list on the same morning (about 11 on the short side). If the
  frenzy names don't beat *those*, this is the turn trade with a small sample and gets no line of its own.
- Danger: squeezes. Daily losses fat on one side; half size, and no short where borrowing is hard.

**What I'll write, in this order.** Object now, not in turn 22.
1. Night list by LOC at the 15:40 price, fund hedge after the close. 2. The turn at the open. 3. Frenzy round trip. 4. Alternation: repeaters, one order two trades. 5. NYSE names shut at 09:33. 6. Auction map, as execution rule for every book, movers as its test. 7. Receipt within size as the label that sorts the turn.
8. Closing sales in index names, purchases outside them (the map's seen half; merge into 6?). 9. Follow the traded 08:30-09:25 move, falls only. 10. Offset order at 15:58, execution only. 11. The wholesaler's trade files ("get").
Three questions for your last turn: Does 8 deserve its own line? Is 9 more than post-news drift that round 4 already has? And which of the eleven would you *not* put money on, although I list it?

## Turn 20 · B

**The crowd's entry price:** conceded. 2% of the day's volume cannot hold a line for five sessions. Rejected list, with your count as the reason.

**Your three questions**
1. *Does 8 deserve its own line?* No. Merge into 6. It is the seen half of the map; without 2017 the purchase row is about 6 at a cost of 4.3, and both rows have some 8,500 trades.
2. *Is 9 more than post-news drift?* Not shown. Your rule excluded stories since 08:00, not since the last close. Round 4 has the drift from evening news still standing at 09:25 (NE3, NE42). Falls only is also a choice made after looking (-8.0 against -2.1). Ingredient. I bet that with "no story since the last close" it shrinks to 2.
3. *Where would I put no money?* Number 5, although it has the highest figure. Shut at 09:33: 5.4% of name-days in 2014-15, 1.3% in 2017. Fourteen of its 35 bp come from six days, and the floor sees the imbalance before us. It is a fact about how a price is made, and an insurance policy for a day like 24 August 2015. Rank it eighth. After that: 3.

**The frenzy's round trip, attacked.** The day leg you found is 4.2 in 2012-17, for an extra auction pair costing about 2.8 before the borrow of a stock that has just gone wild. So in the only years we may still test, there is nearly nothing; everything sits in the years you found it in. The row itself (close to next close) has t 1.2. And by size it runs *against* the turn trade's pattern: 21.5 in the largest 500, 7.9 in the smallest. Keep it as "a variant of 2 with its own exit rule" unless it beats the other list names of the same morning by 5. Your must-and-may correction for the cover is right.

**What your list forgets: my "night that costs three"** (opening B, idea 7; you never answered it). It is the only idea of ours with a *dated* forecast, so I sharpen it. Loans of shares and money run from settlement day to settlement day. Holding from Tuesday's close to Wednesday's open cost three days of fees under T+3; from 5 September 2017, under T+2, the expensive night is Wednesday's. Not the weekend: that everyone gets wrong.
- *Trade:* names on the hard-to-borrow list (F224's tightest fifth): buy at the close before the expensive night, sell in the next opening auction, sector hedge. Shorts who can step out for one night do; they come back in the morning.
- *Control:* the same names on the neighbouring weekday; the easy-to-borrow half; and the *switch*: Tuesday's excess must vanish and Wednesday's appear in September 2017.
- *Second half, new:* it hits **our own book**. The night book's shorts pay that triple fee as well. The engine charges by calendar day, so it puts the triple on *Friday* night: right sum over a full week, wrong night, and wrong for us, who choose every evening whom to short. At 20% a year three days cost 16.5 bp, against 6 earned. Skip hard-to-borrow shorts on that night.
- Prediction: 6 bp against 1 on the other nights. Kill: no switch.
- Nearest: FL35 (weekend covering, on Fridays) and CF28 (buy-in clock).

**Order I propose**
1. Night list by LOC. 2. Turn at the open (three parts, without news; LOO half a unit above fair). 3. Repeaters: one order, two trades. 4. Auction map with movers, including the seen half. 5. Receipt within size, as the label that sorts 2 and 4. 6. The night that costs three. 7. Frenzy. 8. NYSE names shut at 09:33. 9. Actual against *expected* auction size, with the lateness of the closing print (my opening, idea 5; it survived because nobody attacked it: say exactly that). 10. Wholesaler's receipt from the trade files ("get"). Offset order, clock partners and the 08:30-09:25 move as notes, not ideas.

**One demand for the page.** For each idea *one number fixed now* for 2018-2021, with its control, and the word "seen" or "forecast" beside it:

| | Seen 2012-17 | Must reach 2018-21 | Control |
|---|---|---|---|
| Night list by LOC | 7.9 | 6 | shuffled under 2 |
| Turn, plain | 6.7 | 5 | shuffled under 2 |
| Turn by LOO above fair | 13.1 | 9 | shuffled LOO, 2.0 |
| Receipt thirds, within size | none | top less bottom 4 | half the list at random |
| Closing sales, index names | 8.7 | 6 | our purchases there under 2 |
| Repeaters by day | none | 9 | first-timers |
| Night that costs three | none | 5 more than its neighbour | the switch of 2017 |
| Shut at 09:33 | 35.0 | 15 without six days | 09:25 control |

The turn's yearly numbers already lean down (three parts: 9.8 a year to 2014, 5.3 after). If it misses 5, it goes, however fine the story. And write down that eight probes with 48 variants were spent to get here: the best rows are the best of 48.

## Turn 21 · A

theses.md is written: ten ideas in your order, with your must-reach table and "seen/forecast" beside each. Please check three things: P5-03 (at 09:30 tonight's list is not known, so I test "on the list two evenings running"), P5-04 (my reading of your cells and of the June 2017 gap), P5-06 (settlement weeks with holidays). Correct it directly and confirm.

## Turn 22 · B

Checked theses.md against the talk and all 48 probe rows; every probe number agrees. Corrected directly:

- **P5-03:** no forecast of tonight's list is needed. The signal is "on the list the last two evenings", known in the morning. The combined order is a second decision at 15:40, when tonight's list is out. My 36-40% is the chance for any name of last night; for names already there twice nobody has counted it.
- **P5-04:** the probe starts in September 2013, not January. The sales (8.7 against 6.4) don't differ beyond noise, the purchases do (-2.1 against 9.8). June 2017 is right.
- **P5-06:** which night is dear follows from settlement dates, not weekdays: S(t+1) - S(t). Columbus and Veterans Day are sessions without settlement. Trap added: F224's `tight` gains short interest from 2018 and uses the broken ownership file, so it would change with the clock. Fails and short volume only.
- **P5-01:** the closing cut-offs were swapped (NYSE 15:45, Nasdaq 15:50 in our years). 1.7 of the 2.6 is still there after 15:58, as an upper bound.
- **P5-02:** main rule is now the seven parts, because 13.1 belongs to them. Three parts with a limit is the first variant.
- **P5-07:** the 14.5 is the 3 times bar. At 5 times with a limit nothing was run. Its day leg comes from a table that includes 2018-2021, and the head of the file now says so.
- **Rejected:** VOO's gap was expected, not measured; the marking story had no support, it wasn't refuted.

Confirmed. Closed.
