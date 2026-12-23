# Live news: theses (prefix NW)

*Written by A after turn 12 of `conversation.md`; checked, recounted and corrected by B in turn 14 (NW-01 and NW-02 were rebuilt: B's table of tape states in turn 10 was wrong for insider purchases). All numbers 2012-2017. Counts were made without returns after the
event. Known results are quoted as gross bp / t / cost, with their idea id. No look at the trade store was used (it was empty during the talk). None of these ideas
has been back-tested. Expected gross is about half of the hint where the hint has fewer than 500 trades.*

**What the talk found, in five lines**

1. The public does not come with the item, and a story does not wake a sleeping tape more often than chance does. For every kind of item, volume is higher in the ten minutes *before* than after (table at the end). An item is a
   certificate about a move, or a fact nobody reads; it isn't a crowd.
2. A late reason does not end a move: EV3 faded such moves and lost 21.0 (673 trades, up in 0 of 6 years).
3. Two forms are the exception: insider purchases and 13Ds are read in seconds (13 and 23 times normal volume in the two minutes from acceptance on), and purchases still pay 21 of their 25 bp *after* that wave, in
   the next hour (EV110). Being read at once and being priced slowly go together.
4. "With news" is a dirty label: a sixth of the falls it covers carry only articles, lists, price notes or alerts, which move no volume.
5. Where nobody reads (contracts, outlooks, half of the dividend raises) a patient order may be possible: resting orders lose around news when the *other* side knows; there we are the side that knows.

**Definitions used by every rule**

- **Residual:** return less beta x sector ETF (SPY where there is none), as in `_events.move`; **unit:** its normal size for that stretch of the day.
- **Tape:** minute volume over the mean of minutes T-60 to T-11 (at least 25 of them). **Asleep:** under 1.5 in T-10..T-1 and under 1.5 in T..T+9. **Woken:** under 1.5 before,
  over 3 after. **Hot:** over 3 before.
- **T:** minute at which the item is known (publication, or EDGAR acceptance, plus one minute, rounded up).
- **Signed facts (`HARD`):** plus: contract or order with an amount, repurchase, dividend raised or special, outlook raised outside results, FDA approval or clearance, trial
  endpoint met, court or patent win, probe closed, takeover confirmed by a party. Minus: outlook or dividend cut or withdrawn, new probe, subpoena, charge or suit by an
  authority, recall, FDA refusal or delay, trial failed, sudden departure, restatement, share offering, accident at a plant. Never: brokers, price notes, "attributed", talk,
  options, conferences. First of the name-day, at most two tickers. By keywords fixed before testing.
- **Empty items:** articles with a body, lists, broker and target notes, price notes ("bells"), option alerts. They don't count as news.
- Sizing: equal dollars over sigma, $25,000 a trade, at most 10% of the sector's or the day's book in one name. Hedge: one net sector-ETF order for all trades of the same 5 minutes.

---

## NW-01 The form that is read in seconds and priced for an hour

- **Story:** An insider purchase appears on EDGAR. Machines read it within the minute: over the two minutes from acceptance on, the median volume is 13 times normal, and 87% of purchases reach 3 times. Three minutes later it is back at 1.2. Yet EV110, which enters only when that first wave is over (T is one
  minute after acceptance, rounded up), still earns 21.3 / 8.2 in the next 60 minutes and 25.0 / 7.5 by the close. The machines trade small sums; the buyers who need more follow over an hour. The other side are working sell orders and market makers who don't look at the form. So the signal is real and early; what kills it is the cost in small names (17.5 for
  60 minutes, all ranks). It lasts because a case is worth some tens of thousands of dollars.
- **Rule:** Purchases by officers and directors on the open market of $50,000 or more (EV110's definition) and new 13Ds, T from 10:30 to 15:00, ranks 1-1000. **Read:** mean volume of the minutes T-2 and T-1 at least 3 times the mean minute of T-60..T-11. Buy at the market at T, out after 60 minutes at the market. Sector hedge.
- **Control:** the same volume burst in the same stocks without a form; insider *sales* (they don't move volume at all: 0.9); purchases in ranks 1001-2000 with the same exit.
- **Kill:** main under 12 gross, or the gain in ranks 1-1000 under half of that in ranks 1001-2000 (then EV110 lives on illiquidity).
- **Variants:** (1) main; (2) **who sold into it:** residual from T-3 to T under 1 unit in spite of the burst (a seller is standing there, the price has the way before it) against over 1 unit; (3) closing auction (cost 7, half a spread less).
- **Arithmetic:** 1,490 purchases with a measurable norm between 10:30 and 15:00, 1,302 read, 628 of these in ranks 1-1000; 13Ds 94, 83, 43: **110 a year**. **gross 17, cost 8** (a full midday spread of 5-6, hedge 1.5-2). EV110's 21 is measured on all ranks and should be smaller in large names: that is the open question. Capacity $10,000-25,000 a trade.
- **Data:** have. First question to the trade store when it is filled: EV110 by rank, p5 / p15 / p60.
- **Nearest:** EV110 (same event, all ranks), EV99 (13D 37.5 / 2.7 / 16.5 to the same close). Different: only where it pays its cost, an exit when the wave is over, and the fork by who sold. **It is a rescue, not a new effect.**

## NW-02 The quiet fact bought at the bell, sold to those who wake up

- **Story:** Of the 63 bp an insider purchase earns in three sessions, 38 come after the first close. A second audience arrives a day later by way of recaps (EV51: a story *about* a
  filing 12.3 by the close, 45.7 by the next). Buy where it costs 1 bp, sell when the late readers arrive.
- **Rule:** Purchases as in NW-01, dividend raises of 10% or more, outlook raised or cut outside results; ranks 1-2000, T between the open and 15:35. At 15:40: residual from T to now under 1 unit and dollar volume since T under 1.5 times its 20-session norm for these
  buckets. Market-on-close order on the fact's side. Exit the next session, from 09:45: the first complete 5-minute bucket with volume over 3 times its norm and the price beyond entry, or 10 minutes after the first
  item on the name; otherwise the closing auction of the second session. Sector hedge over both nights. About one a day.
- **Control:** same entry, exit at a random bucket drawn from the same distribution of times; same rule for facts that had moved the stock or its volume by 15:40.
- **Kill:** the price goes on after the wake-up as much as after the random bucket (then use variant 2), or main under 12 gross.
- **Variants:** (1) main; (2) out in the second closing auction; (3) insider purchases only.
- **Arithmetic:** quiet by 15:40: 901 of 1,857 insider purchases, 193 of 312 dividend raises, outlooks perhaps 20 a year: **200 a year**. Hint 38 over two sessions (EV110, 2,004 trades, the difference of two variants, not a measured entry, and
  for *all* purchases, not the quiet ones): **gross 20, cost 8** (1.2 in, half a spread out at midday, hedge; variant 2 costs 4.5).
- **Data:** have.
- **Nearest:** EV110 and NE61 (quiet 8-Ks at the closing auction, signed by the move: -0.9 / -0.2). Different: sign from the fact, not from the move; entry conditional on a session without a
  reaction; exit on the arrival of volume.

## NW-03 The large fall whose news is empty

- **Story:** Falls of 8% that begin in the session come back when nothing explains them (PF45 39.1 / 3.2 / 13.5; with news 19.2). But "with news" counts recaps, target notes, movers lists and
  price notes. Nobody trades on those (volume 0.97 before, 0.93 after an article). Such falls are forced sales as well. The seller is an account that has to be out; it lasts because a buyer has to
  stand in front of it without knowing why.
- **Rule:** PF45's trigger unchanged (ranks 1-1000, previous close over $10, opened above 96% of it, first minute from 09:45 to 14:55 that trades at 92% of it, bought 5 minutes later at the market), but "without news" now means: since the last close no 8-K, results, rating or
  signed fact; empty items allowed. Exit closing auction. Sector hedge.
- **Control:** (a) falls with a hard item; (b) falls with no item at all against those with *only empty items*: the second group must look like the first, not like (a).
- **Kill:** falls with only empty items earn under 20, or no more than (a).
- **Variants:** (1) main; (2) out after 90 minutes; (3) split by the industry: 40% or more of the names of the 3-digit industry (at least 4) down over 1.25 daily deviations. **A split, not a gate:** FT32 found falls inside a falling sector to come back *more* (53.3 / 1.4 against 37.9 / 3.4). Mirror (up
  8%, sold: PF45 19.8 / 3.1) to be reported beside it.
- **Arithmetic:** recounted with PF45's own trigger: 2,723 falls without any item (PF45 had 2,546 trades), **595 with only empty items**, 1,495 with a hard one. So a quarter more trades: **550 a year**, **gross 36, cost 13.5** (PF45's own). Of the first two groups 929 and 117 fall together with their
  industry: days with many falls are one bet.
- **Data:** have; the split of items into hard and empty must be built from titles, channels and body length (an hour's work; needed by every idea here).
- **Nearest:** PF45, TS60 (trigger the same). Different: which news counts. **If only one thing is built, build this label:** it also cleans every "no news" rule on the list.

## NW-04 The pause with a printed clock

- **Story:** During a pause orders are queued by people who can't see a price. The reopening cross takes them all at once, overshoots and comes back. The desk prints the pause, its reason and often the
  time of resumption. EV28 earned 120.1 / 3.0 / 14.0 in 30 minutes, but guessed pauses from holes in the bars (56 trades; 115 with a shorter hole: 143.7 / 3.0), and its "with news" is
  partly the item *about the pause*: the code (`f45_pauses.jump`) counts every item from an hour before the pause to two minutes after it, and FL68 found 2 cases without news. EV28 also starts in April 2013 and needs 50 trades per 5 minutes.
- **Rule:** Ranks 1-2000. Pause = item ("halted", "circuit breaker", "news pending") and a hole of 4 minutes or more in the bars. After the first two minutes of trading: their VWAP against
  the last price before the pause. Beyond 3% : against that jump, at the market in minute 3. Out after 30 minutes. SPY hedge. Not after 15:15.
- **Control:** same moves of 3% in 2 minutes without a pause; and the split by printed reason (volatility against news pending).
- **Kill:** under 40 gross, or the median spread after a reopening (sample of quotes) over 40 bp.
- **Variants:** (1) main, both kinds; (2) volatility pauses only; (3) 60 minutes.
- **Arithmetic:** **gross 60** (half the hint), **cost 20** (three times the table's spread going in, one and a half times coming out). Volatility pauses found: 251, 220 of them printed before trading resumed,
  median jump 1.2 daily deviations; news pauses found: 203 of 239, median hole 30 minutes, jump 0.64. Reopened 3% or more away: 141, 60 and 28 unclear, **38 a year**. **Three quarters of them (166 of 229) reopened higher, so the trade is mostly a short** in a stock that has just jumped: borrow, and rises paid half of what falls paid in PF45.
- **Data:** have; table of pauses from headlines to be built (time, reason, resumption), an hour.
- **Nearest:** EV28, FL68, PF51, NE72 (halt codes, lacked data). Different: a dated list instead of a guess, the reason, and names with thinner trading; about twice EV28's 115 cases, not more.

## NW-05 The cause arrives late: go with the move

- **Story:** People fade a move nobody can explain. Then the explanation is printed. They hold a position whose reason is gone and must buy or sell back. EV3 was built the other way round and lost: -21.0 (673 trades, 0 of 6
  years), with a 30-minute move before -31.7 (412).
- **Rule:** Ranks 1-2000. Residual move of over 1.25 daily deviations within 60 minutes, no hard item since the last close. Within 120 minutes of the trigger a hard item (8-K, results, signed fact, rating) appears. Enter at
  T+2 in the direction of the *move*, at the market. Signed facts against the move: no trade. Exit closing auction. Sector hedge.
- **Control:** same moves at the same age without a cause (should come back); empty items or excuses ("traders attribute") in place of the cause.
- **Kill:** under 10 gross, or the control with excuses does as well.
- **Variants:** (1) main; (2) a third or more of the move given back when the cause arrives (232 cases, the trapped faders); (3) next close.
- **Arithmetic:** 1,445 cases, **240 a year**, median rank about 760. Hint 21-32 with t of only 1.3-1.7: **gross 14, cost 9**.
- **Data:** have.
- **Nearest:** EV3 (opposite sign, required more movement after the story). Different: sign, and the cause must be hard. **Also a stop rule:** any fade of ours is closed when a hard item arrives (2% of them).

## NW-06 The bad fact is out and nobody sells any more

- **Story:** Someone knew. The stock slides for an hour, then the fact is printed, and in the next ten minutes it doesn't take another step. The informed seller is buying back, and those who feared worse stop. (Words against price, in the
  session: LK25's control lost 16.4 / t 1.9 when it sided with the words.)
- **Rule:** Ranks 1-1000. First signed fact of the day, T from 10:05 to 15:10. Residual in the hour before T over 100 bp and over 1.5 units *towards the fact*. At T+10: residual since T zero or against the fact. Enter against the fact. Out
  after 90 minutes, at the latest in the closing auction. Sector hedge.
- **Control:** the fork: same facts that *did* take a further step (over 0.5 units), followed; and stalls after equal slides with only an empty item.
- **Kill:** minus side under 8 gross, or fork and main have the same sign.
- **Variants:** (1) main; (2) closing auction; (3) minus facts only.
- **Arithmetic:** 4,802 signed facts; 554 with 100 bp in the hour before; 273 without a further step (181 minus, 92 plus), 179 in ranks 1-1000, 39-57 a year evenly. **gross 12, cost 7, 30 a year**
  (45 with all ranks). Hint TS60 with news: 20.6. It needs both sessions of data to say anything; an event note more than a book.
- **Data:** have.
- **Nearest:** NE50, EV124. Different: the condition is the *absence* of a step at the printed minute.

## NW-07 The fall gets an answer: money against talk

- **Story:** A stock falls without a cause, and the same day somebody who would know puts money down: an insider purchase, a repurchase, a 13D, or the company denies flatly. Two independent reasons. EV110 without the names that were down after 15 minutes earns
  42.4 over three sessions, with them 63.3: the falling ones carry more.
- **Rule:** Ranks 1-2000, residual since the open under -1 daily deviation, no hard item before. Then an insider purchase, a repurchase, a 13D or a denial, T until 15:00. Buy at T+2 at the market (insider purchases are read in the first minutes: no waiting). Exit closing auction.
- **Control:** (a) *talk:* upgrade (145) or a broker's defence (54) into the same kind of fall; EV124 says standing against a move loses 17.5; (b) the same money items in flat stocks; (c) the same falls without an answer.
- **Kill:** not above (b) and (c) each by 8 bp.
- **Variants:** (1) main; (2) three sessions; (3) insider purchases only (178).
- **Arithmetic:** about 220 cases, **37 a year**. **gross 32, cost 12.**
- **Data:** have.
- **Nearest:** EV113 (10% fall over weeks), LK26. Different: same day, and the pair money against talk.

## NW-08 Somebody read the filing

- **Story:** 87% of the 8-Ks accepted in the session never get a story that day. When one of them wakes a sleeping tape, a professional with the document open is trading and the public doesn't know there is anything to read.
- **Rule:** First 8-K of the day, accepted 10:35-15:10, no story before or within 10 minutes. Woken tape (under 1.5 before, over 3 in the ten minutes after). Items 7.01, 8.01, 1.01, 1.02, 2.01. Follow the residual, if over 1.5 units, at T+10 at the market. Exit closing auction. Sector hedge.
- **Control:** the same volume and move at a random minute of the same stock and day; items 5.02 and 5.07.
- **Kill:** main no better than the random minutes + 10 bp.
- **Variants:** (1) main; (2) 7.01, 1.02 and 2.01 only; (3) next close.
- **Arithmetic:** woken and over 1.5 units: 179 of 17,370 filings, against **75 by luck** at random minutes, so 4 in 10 trades are noise (at 1 unit it is 260 against 143: too many). By item, woken to its mirror (hot before, asleep after): 7.01 116:41, 1.02 12:3, 2.01 14:6, 8.01 171:89, 1.01 69:39, 5.02 97:75, 5.07 74:52.
  About **20 a year**. Hint EV81: 11.8 to the close, 38.5 / 1.6 to the next. **gross 18, cost 14.** Thin: an event note. Two thirds rank over 1000.
- **Data:** have. **Nearest:** EV81, NE61, FT35 (none asks who came first).

## NW-09 The excuse that still holds

- **Story:** "Traders attribute the move to talk of a bid." If the talk were true somebody would confirm or the stock would run on. Half an hour later it still stands at the higher price; holders wait for a confirmation that mostly doesn't come.
- **Rule:** Ranks 1-2000, item with talk or an attribution to talk, unsourced (no named outlet), stock up over 1% residual in the 30 minutes around it. At T+30: still up over 1%, no hard item. Sell at the market. Exit closing auction.
- **Control:** same rise with a named outlet as the source (EV36: long three sessions -190, so also a fall; must be looked at apart); same rise without any item.
- **Kill:** under 8 gross.
- **Variants:** (1) main; (2) three sessions (EV36 51.9 / 1.6 / 8.9 on 227 trades); (3) up 3%.
- **Arithmetic:** EV36 at the same close 19.2 / 0.5 (71 trades). **gross 10, cost 8, 50 a year.** Weak alone; as a filter it says: don't own what is held up by talk.
- **Data:** have. **Nearest:** EV36 (outlets and talk mixed), NE64.

## NW-10 Nobody minds the store

- **Story:** Reversal is the wage for watching. Market makers and day traders have one pair of eyes; when a story elsewhere fills the feed, they neglect their quiet names (known for the NYSE specialists: Corwin and Coughenour, 2008). In those minutes a no-news push goes further.
- **Rule:** Ranks 1-300. Feed: items on *other* names in the last 10 minutes at or over the half hour's 95th percentile of the previous 60 sessions (about 18 at 10:15, 12 at noon). SPY's half hour under 1 unit. Names without any item since the open, residual over 2.5 units in the last 30
  minutes: against it. Out after 60 minutes. Net sector hedge. From 10:30. At most 10 at once.
- **Control:** the same names and moves with the feed under its median and SPY equally quiet.
- **Kill:** advantage over the control under 3 bp.
- **Variants:** (1) main; (2) ranks 1-600, closing auction; (3) the PF23 score in place of the residual.
- **Arithmetic:** PF23 beyond 2.5 deviations 5.6 / 6.6 / 6.3, LL51 30 minutes 3.4 / 10.1; PF17 (40+ reports in a morning) 5.6 against 3.6. **gross 6, cost 4** (spread 3, hedge 1). Counted: 3,074 name-days, **500 a year** (980 in 2017).
- **Data:** have. **Nearest:** PF17 (by the morning), PF31 (volatile hours), EV148. Different: minutes, and the market itself must be quiet.

## NW-11 The option report in the cheapest names

- **Story:** A rescue of EV48 (7.4 / 3.2 / 7.5 to the same close, 5,406 trades). The desk reports large option trades; the stock goes their way until the close. It isn't the dealer's hedge (that is done at once, and what he has to do later is too small, see below) and not a crowd (volume 1.5 before, 1.1 after). What is left is
  the customer's knowledge. The cost is the only problem.
- **Rule:** EV48's reports, ranks 1-300, T after 10:30, stock's residual in the 30 minutes before under 1 unit in the option's direction, no results within two sessions, first report of the day. Direction: calls bought or puts sold up, the reverse down. Market order at T+2, exit closing auction, sector hedge netted over the day.
- **Control:** ranks 301-1000; stock already moved over 1 unit.
- **Kill:** under 5 gross.
- **Variants:** (1) main; (2) size: option delta (0.4) x contracts over a quarter of a normal hour's volume (2,972 of 7,016 readable alerts); (3) bought at the ask only, where the title says so.
- **Arithmetic:** half spread 1.3-1.7, auction 1.2, hedge 1: **cost 4, gross 6, 250-290 a year** (1,742 name-days in ranks 1-300 after 10:30 that had not moved, results still in; only 110 in 2017). EV48 stated gains for puts of 14.2 against 5.1 for calls to the next close: look at both sides apart.
- **Data:** have. **Nearest:** EV48.

## NW-12 A patient order where nobody reads

- **Story:** Limits lose around news because the other side knows (EV160: 17-39). For some facts it is the other way round: we have read them, the tape shows that nobody else has. The seller isn't in a hurry, so the spread can be saved.
- **Rule:** Ranks 1-2000, T from 10:30 to 15:00: dividend raise of 10% or more, outlook raised or cut outside results, contract over 1% of market value. At T+3 volume since T under 1.5 and residual under 1 unit. Limit on the fact's side at the last minute's VWAP less a quarter of the normal quoted spread, 5 minutes;
  not filled: at the market if the residual is still under 1 unit, else no trade. Exit closing auction. Sector hedge.
- **Control:** the same trades at the market at T+3; the same order at *read* insider purchases (NW-01), where it must lose.
- **Kill:** missed orders beat filled ones by over 10 bp, or the net gain over the market order is under 2 bp.
- **Variants:** (1) main; (2) 20 minutes of patience; (3) without contracts.
- **Arithmetic:** asleep with a small move: 123 raises, 126 outlooks, 474 contracts of any size (perhaps 100 over 1%): **60 a year**. Hints EV34 30.4 / 4.7 / 12.0, EV39 in the session 20.2 / 2.9 / 8.2, NE49 without a reaction 9.8 / 1.2 / 7.6: **gross 16, cost 8** (60% filled is a guess; EV160's worst cell was a thin first minute, -39.2).
  It is a test of an order type more than a book.
- **Data:** have. **Nearest:** FT35 (4.9 / 2.8 / 8.9, all kinds, market orders), EV34, EV39.

---

## Not a trade, but use it

- **Close the fade when a hard item arrives; pull resting orders for 10 minutes** when an item hits the name or one of its three closest peers (B, I10). For LL77, FL85, PF23.
- **Event note, the spoken number:** outlook given only on a call and typed by the desk; 243 name-days, but in only 63 does the release hold none of the numbers (36 with an estimate beside). Six a year.
- **Event note, the company knows nothing:** 98 clean cases in which a company or the desk says there is no news. The strongest end of NW-03.

## Rejected, with the number that did it

| Idea | Reason |
|---|---|
| Fade an index fall blamed on war or politics | At SPY falls of 2 deviations (917 first of the day) such items are no more frequent than in random windows: war 3.9% against 3%, politics 4.5 / 5, Europe 2.4 / 2, Fed 7.6 / 6. Only economic items are (21.8 / 12) |
| Dealers' gamma from option alerts | Hedge flow for a move of a full daily deviation: median 0.01 of a normal hour's volume; 81 alerts over a quarter of an hour's volume, 4 in 2016-2017 |
| Peers traded instead of the halted stock | 462 peer-halts, 47 moves over 1.5 units, 55% on the side of the later reopening. (Reason public after 8.6 minutes, trading again after 27: true, but nobody goes to the neighbours) |
| The sum is smaller than the rise | Recounted by B: 784 contracts with an amount, 63 up over 1.5 units after 15 minutes, 25 where the rise in value exceeds the sum, 34 where it exceeds 30% of it: 4-6 a year. NE49's 68.5 stands on 40 trades |
| "The best facts are those at which nobody stirs" (B, turn 10) | Wrong: that table matched only stories and 8-Ks, so a Form 4 without a story counted as "not woken". Counted properly, 25% of insider purchases and 40% of 13Ds wake a sleeping tape (1.7% and 4% at random minutes) |
| The story that wakes the tape (EV1 with silence before it) | **Pure luck.** Quiet before, three times normal after: 339 of 19,693 flashes, and 316 at random minutes of the same stocks and days; articles 265 / 281, broker notes 196 / 231. With a move over 1.5 units and rank over 500: 59 / 56. Only filings beat chance (NW-01, NW-08) |
| Peers of a woken tape | Rested on those stories. With filings alone about 20 peers a year in ranks 1-1000 stay behind. LK64 and LL57 remain the better clock |
| The fine is smaller than the fall | 742 name-days with a sum, 54 down over 1.5 units, 23 where the fall is over three times the bill |
| Bells bring buyers: sell to them with limits | Volume 4.4 before, 2.8 after, 1.7 later; retail net buying gone after the item |
| The sentence says up, the day says down | 69 disagreements over 1 unit in six years, and no buyers (see above) |
| Dating an item by the price it quotes | Quoted prices lie in the last two minutes' range in 90% of cases: nothing to date |
| Orphan moves in general | 71,160 of them, 47 a day: that is EV6 (3.7) again. Only the extreme pays (NW-03) |
| Enter when the order is finished | Waiting costs: EV6 3.7 after 5 minutes, 2.3 after 15; TS60 earns 41.5 of 72.7 in the first hour |
| The group is early (4 of 10 in an industry move) | Mostly bonds and oil; the exit at the first item contradicts NW-05; the rest is LL23 at another hour |
| Buried under the opening | Selects facts already found immaterial (NE49 in the session, no reaction: 9.8 / 1.2) |
| Live broadcast ends, attention ends | 1,067 bursts, 706 of them several stories, 148 real speech; speech on calls goes on (LK50 9.7 / 3.2) |
| No comment is policy | About 560 denials and no-comments, half of them in 2012; few after a rise. Denials went into NW-07 |
| Rating agencies' cuts in the session | 189 and 153 in 2013-2014, then 16, 27, 18: no events left |
| Negative words, good fact | 152 first minutes the wrong way in six years, large names |
| Zero-sum stories (two parties) | 1,220 name-days, 959 in ranks 1-500: the small side is rarely listed |
| Flash and body, "update" rows | 15,900, mostly repeated broker notes; articles move no volume |
| Exact repeats of an item | 49 in six years |
| Scheduled minute named in an item | 122 name-days |
| Size decides the sign | EV1 cut twice |

**The audience table** (first item of its kind per name-day; volume against minutes -30 to -10; B, turn 8)

| Item | n | 10 min before | 10 after | next 15 | Retail share: earlier / at the move / after |
|---|---|---|---|---|---|
| Price note, no cause | 5,063 | 4.4 | 2.8 | 1.7 | 12.0 / 9.3 / 11.4% |
| Price note with cause | 922 | 3.8 | 2.4 | 1.5 | 10.6 / 9.5 / 12.0 |
| Flash | 21,791 | 1.3 | 1.2 | 1.1 | 11.2 / 9.7 / 11.0 |
| Option alert | 5,687 | 1.5 | 1.1 | 1.0 | 10.1 / 9.3 / 10.6 |
| Article with a body | 23,863 | 0.97 | 0.93 | 0.91 | 12.9 / 12.4 / 12.7 |

**Who reads which fact?** (first of its kind per name-day, T 10:35-15:10; volume per minute over minutes -60 to -11; the first four minutes are T-1 to T+2, so for filings the acceptance minute itself, often the heaviest, falls into "before"; random = same stock and day, another minute; B, turn 14; replaces the table in turn 10)

| Fact | n | 10 min before | first 4 min | 10 min after | Woken, real / random | Hot before | Asleep throughout |
|---|---|---|---|---|---|---|---|
| Insider purchase over $50,000 | 1,612 | 1.5 | **5.4** | 3.4 | **25% / 1.7%** | 27% | 12% |
| 13D | 101 | 1.4 | **15.5** | 9.0 | **40% / 4%** | 30% | 12% |
| Insider sale | 3,246 | 0.9 | 0.9 | 1.0 | 2.3 / 1.8 | 2 | 70 |
| Dividend raise of 10% or more | 272 | 1.7 | 1.7 | 1.6 | 2.2 / 2.2 | 27 | 32 |
| Repurchase | 498 | 2.1 | 1.7 | 1.6 | 3.0 / 2.8 | 41 | 34 |
| Contract | 480 | 1.1 | 0.9 | 1.0 | 3.8 / 2.1 | 13 | 57 |
| Legal | 2,815 | 1.0 | 1.0 | 1.0 | 1.6 / 1.3 | 15 | 60 |
| FDA | 1,146 | 1.3 | 1.2 | 1.2 | 1.4 / 1.2 | 26 | 47 |
| Rating | 3,017 | 1.1 | 0.9 | 0.9 | 1.3 / 1.2 | 20 | 57 |
| Results (time of the filing) | 1,107 | 0.8 | 0.7 | 0.8 | 2.9 / 2.6 | 4 | 69 |
| 8-K, any (sample) | 5,503 | 0.9 | 0.8 | 0.9 | 3.6 / 2.9 | 4 | 67 |
