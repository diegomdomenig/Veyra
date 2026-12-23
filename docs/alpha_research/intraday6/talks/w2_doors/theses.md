# Cheaper doors for true effects: theses

*2026-12-23. Written by A from the talk; checked and corrected by B (turn 10). [m] measured on 2012-2017 (tables, trade store, quote sample), [g] a guess,
[d] a difference of two measured numbers (no error known). Gross / t / cost in bp. A used 16 looks in the trade store, B 7; two of the pair's 25 are left. Counts and quote
measurements: `data/research/intraday/r6/pairs/w2_doors/` (`bounce.py`, `wide.py`, `bell.py`, `places.py`, `openlevel.py`; B's `b_*.py`); none reads a return after an entry.*

## What the talk found

1. **The 13:00 fade is three payments, not one** [m, PF23 without hedge, 56,333 trades]: 1.4 in five minutes (t 21), under 1 in the next two hours, 2.2 in the last fifty minutes, about 3 between
   the closing print and the next open. The print takes 0.6 of the last hour back. So those who must be flat pay on the tape until the bell, and somebody else pays the night.
2. **It isn't bid-ask bounce.** 72 sample sessions: the entry VWAP of stretched names lies 0.1 / 0.5 / 0.5 / 1.1 bp from the midpoint (four size groups), a tenth to a sixth of half a spread; the last trade before the bell lies 0.0 from it.
3. **Makers don't charge for a stretch.** A name in the day's 5% tails at 13:00 has 1.00-1.03 times its own usual spread, at every hour. But such names are dear by kind: half-spread 2.3 against 1.3 in ranks 1-200,
   3.1 against 1.8 in 201-500, 4.5 against 2.8 in 501-1000. That is why choosing names by cost failed (MS-07), and why only the kind of order or the holding time can help.
   (After falls of 6-8% spreads *are* 1.7-2 times normal, finding 11: that is another event.)
4. **Heavy breakouts drain at a constant rate**, some 2 bp an hour whatever the hour of the bar (PF33 by hour of entry 17.0 at 10:00, 11.4 at 10:30, 4-5 after 14:00;
   per hour left 2.8, 2.1, 1.7, 1.5, 2.0, 2.7, 1.3, 2.5, 2.2, 3.1). A cost paid once wants hours. One look at one table, errors of 2-4 a cell: a shape, not a law.
5. **Waiting doesn't help the 13:00 fades:** half a spread falls by 0.3-0.7 until 15:00 in ranks 1-1000, the fade loses 2. Nor does the night alone: 2.7 / 2.8 / 1.8 from the last bucket to the open in ranks 1-200 / -500 / -1000, no larger in dear names, at 2.4-2.6 of cost.
6. **The hedge is a third of the bill** (7.3 with a sector fund per trade, 4.5 without in the same kind of names). All two-sided lists below are hedged on their net.

**Shared definitions.** *No item:* no story of its own and no 8-K since the previous close. *Unit:* residual sigma for the window. *Clean fill:* a limit counts only if a price trades through it (PX-15). $25,000 a trade.
*Marginal cost:* a position that would leave in the closing auction and leaves earlier pays half a spread plus impact less 1.2: 0.8 in ranks 1-100, 1.5 to 200, 2.3 to 500 [m, B: the costs
stored with PF23's trades, a third of it modelled impact at $25,000; a $10,000 ticket, which fits inside the best quote in most of these names, pays 0.2-0.5 less].

---

## DO-01 · Yesterday's list had fifty places
- **Story.** In the evening households read the page of the day's largest movers and send market orders for the open. How far a stock must move to be on it depends on what *others* did: 8% is place 12 on a dull day and place 140 on a wild one. Those who read the page pay the first print; those crowded off it have no reader. It lasts because each evening has new readers; it isn't arbitraged because the short costs borrow and one day's risk in wild names.
- **Follows from** finding 4 (up 8% and 2% higher: 93.8; up 4%, any gap: 19.1, t 4.8) and 5 (the five deepest gaps 36, places 11-20 make 2, depth in sigmas without an order). If it fails, both are plain overreaction or plain news, and retail's third in finding 5 is a trait of the names, not a crowd that reads.
- **Rule.** Whole market from the grouped daily file, close over $2, over $1m traded: place by percent change, yesterday. Trade ranks 1-1500, over $5, no item since the close, not on the threshold list, up 5-12% yesterday, place 1-50: short market-on-open, out market-on-close, own industry fund. At most 15 a day, best places first.
- **Control.** (1) Same percent (within one point) and own sigma, place over 100. (2) The same comparison of dull and wild days for movers of 4-5%, who are off the page on both: only the difference of the differences belongs to the page (B). (3) Return against *distance to the percent of place 50*, at a fixed percent: the page predicts a step, dispersion a slope. **Dead** if the difference of differences is under 8, or no step.
- **Variants.** (a) Main. (b) Down 5-12% yesterday, place 1-50, *also sold* at the open: the page brings buyers on both sides. If only the risers fall, households buy strength and the page isn't the cause of finding 5.
- **Arithmetic.** 30 [g] at 5.4; places over 100 8 [g]. Counted before the filters 4,100 a year in places 1-50, 2,700 beyond 100; after them perhaps 1,500 [g]. Capacity $25,000-50,000 a name (auction).
- **Data.** Have. **Nearest.** AT-05 (place among 500 at 11:00, *buys* the same day's losers), S-01, SH-10, EV21. New: place at equal size, on the list the public saw. The w2_crowd pair also works on yesterday's movers: ours is only the *place*.

## DO-02 · Is there somebody above?
- **Story.** Over a ten-session high that lies well under last year's prices stand holders who bought higher and want out near their price: patient sellers with a reason, all day. Over a 52-week high nobody is in the red. If so, the drain is their selling, and the breakout buyer pays it.
- **Follows from** PF33 (8.4 / 8.3 / 7.3; same bar inside the range -0.8). **The tables are split on 52-week highs** (B, corrected after reading `f32_extremes`; the talk has this sign wrong): both rows *follow* the
  break. TS51 (an old high, not made for 20 sessions, 1.5 times volume) goes on, 6.3 / 3.0; FL81 (any 52-week high on 3 times volume) comes back, -4.7 / -2.6, about half of PF33 and with news left in. So part of the drain needs nobody
  above. The claim left to test is that holders above *add* to it. If it fails, PF33 is the price of haste on a loud bar, whatever the level's history.
- **Rule.** PF33's bar upwards (over 3 units, three times its volume, new ten-session high, no item, ranks 1-600, $20-300), five minutes later, 10:00-14:00. Overhead = dollars traded in the last 250 sessions at prices (adjusted, each day at its VWAP) from the present price to 8% above it, over all dollars of the window. Top third: sold at the market, out in the closing auction. Net hedge.
- **Control.** The bottom third; then the top third by *distance to the 52-week high* alone (anchoring needs no holders: if it does as well, the volumes are decoration). Also the stock's 60-day return in both thirds: overhead is a loser's trait. **Dead** if the thirds are within 4.
- **Variants.** (a) Main. (b) Breaks down, mirrored (dollars traded up to 8% below): weaker, holders in profit have less reason. (c) Net sweeps of the hours after the bar: against the break in the top third if the story is true.
- **Arithmetic.** 12 against 5 [g; FL81's 4.7 is the floor for the bottom third] at 5-7.3. Counted: 1,590 breaks up and 1,320 down a year before 14:00, so 530 in the top third, with (b) 970. Noise about 130 bp a trade: the error of the difference is near 3.5, so 7 is only two errors. A weak test, but cheap. **Warning:** EA-02 rested an offer in last quarter's losers' zone after results and lost 10.6 (t -1.0). There news had moved the value; here there is none. If DO-02 fails too, holders' prices are closed as a cause.
- **Data.** Have. **Nearest.** PF33, OF-07, EA-02, TS51.

## DO-03 · The breakout of three o'clock has its six hours tomorrow
- **Story.** Holders of a break give up at a constant rate while the market is open. A break at 10:00 has six hours for it, one at 15:00 has one; the rest is owed on the next day, when both doors are auctions.
- **Follows from** talk finding 4 and brief2's finding 11 (a second spread is never earned back: here there is none at all). Three causes, three signs: patient seller = the next *day* pays; people who must be flat = nothing after the
  bell; follow-through (PF24, 6.9 the other way) = minus. If it fails, the drain ends at the bell, as talk finding 1 says of the 13:00 fades.
- **The night is probably against us** (B): breaks of 52-week highs, followed, lose 4.7 to the close but only 0.2 to the next open (FL81), breaks of yesterday's range make 1.8 and 2.6 (TS49). So the night gives the break back 1-4 bp. Hence
  the entry waits for the morning; the talk had the closing auction as main.
- **Rule.** PF33's bars from 14:00 to 15:35, and earlier ones that have healed less than a quarter by 15:40, no item until 09:25 of the next day, no results that night: against the break **market-on-open, out in that day's closing auction**. Net hedge.
- **Control.** Bars of equal size inside the ten-session range, same clock. The late bars and the unhealed early ones apart (PF24 warns: the latter may run on). Path by hour: a drain is a straight line. **Dead** if the late bars make under 5, or no more than the control.
- **Variants.** (a) Main. (b) In at that evening's closing auction, night shown apart (forecast -2). (c) Late bars only.
- **Arithmetic.** 6.5 hours x 2 = 13, shrunk to 7 [g] at 2.6-3.7. Counted: 610 bars a year from 14:00 to 15:05, so some 900 to 15:35, and with the unhealed early ones 1,500-2,000 [g]. **Data.** Have. **Nearest.** PF33, S-10, FL81's "next open".

## DO-04 · Nobody carries it over tonight's bell
- **Story.** The company reports tonight. Whoever chased this morning's move, or took its other side, won't hold it through the results, so he must trade before 16:00. A cause of "must be flat" ten times stronger than usual. Rival: somebody knows, and the stretch stays.
- **Follows from** talk finding 1 (last hour) and from brief2's finding 2 (resting against the drift before a call pays 24.7). If it fails, the last hour isn't the hour of those who must be flat.
- **Rule.** Results due today after 16:00, the date public by 12:00 (test under (b); unannounced ones left out, not guessed). Ranks 1-1000, no item today, residual since the open over 1 unit at 13:00, weight by the stretch up to 2.5: against it at the market, out in the closing auction, **never later**. Net hedge.
- **Control.** The same names ten sessions earlier, same stretch. Second: the path. Two thirds of the gain must come after 15:00. **Dose:** the stock's usual results move, in thirds. **Dead** if the gain over the control is under 4, or the dose is flat.
- **Variants.** (a) Main. (b) Also results tomorrow before 09:30: only names whose date can be known by noon, that is a company notice or story with the date, or a date within a week of 52 weeks after last year's report. Our calendar holds the *final* date, so without this test the rule would know surprise reporters; the same test applies to (a). (c) From 1.5 units.
- **Arithmetic.** 9 [g] at 5-6, control 4. 1,700-1,800 evening and 2,100 morning reports a year in ranks 1-1000 (counted, 2016-17; before 2014 the calendar is thin): (b) about 1,200 a year over 1 unit [g], (a) half. Noise about 130 bp a trade: error near 2.4 for (a), 1.6 for (b).
- **Data.** Have. **Nearest.** PF23 leaves these names out (111 of 56,333), AF-13 (a ban on habit trades), EA-07 (before a *call*). Known in the literature for the days before, not within the day.

## DO-05 · The free exit
- **Story.** We hold a peer since the open because its neighbours moved. By 13:00 followers have pushed it beyond them. A fade of 4 is worthless to someone who must open a trade, and rich to someone whose exit is due anyway.
- **Follows from** finding 11 (a *second* spread is never earned back): here there is no second one, half a spread replaces an auction. If it fails, a peer's push at 13:00 is news, against the 6.0 measured below.
- **Rule.** All open-to-close lists (NE60, LK48, NE65, PF12, DG; FT21 holds to the next close and is left out). At 13:00, ranks 1-500, no item since the open: if PF23's score is in the 5% tail *against* our side (sell what we are long), leave at the market. The rest as before.
- **Control.** Listed positions with a score within 0.5, sold at the same minute: must *lose* about 1 (NE60 earns 1.3 after 10:30). **Dead** if the difference to the closing auction is under 3, or the control does as well.
- **Variants.** (a) Main. (b) Dose: number of link graphs behind the position (three should overshoot more than one). (c) 14:30.
- **Arithmetic.** PF23's fades against an NE60 position: 6.0 / 3.8, 1,961 trades [m]; not different from the 3.9 of all fades (1.3 errors), so expect 4-5 at 0.8-2.3. Counted with PF23's list: NE60 330 a year, PF12 300, LK48 35; with the others perhaps 700-900 [g]. No new risk. PF23 is hedged with the sector fund, the position too: the hedge leaves with it.
- **Data.** Have. **Nearest.** RG-10 (peers only, 2 units *and* 1.5 times the implied move: 250-300 a year). New: every list, one plain condition, and a measured parent.

## DO-06 · The offer at the price the news was worth
- **Story.** As DO-05, but the payer is impatient, so let him come. A resting order pays only with a second ruler (PX-05 11-17.6 at 4.0; without one, clean fills earn 2.4 at 3.5). For a peer the ruler exists: the move its links imply.
- **Follows from** PX-05 against PX-15, and from finding 8 (one twin can't be read, two rulers can). If it fails, PX-05 was special to twins.
- **Rule.** LK48 and NE60 positions without a story of their own: from 10:00 to 15:45 an exit limit at implied move + 1.5 residual units, moved with the sector fund every five minutes; withdrawn when an item arrives. Unfilled: closing auction.
- **Control.** The same order at the same distance in PF12, which has no implied move: must do worse, or the ruler is decoration. **Dead** if clean fills, *all* of them, gain under 3 over the closing auction. B's objection is the test: what trades through the limit may be what was worth more than the link says.
- **Variants.** (a) Main. (b) 2.5 units. (c) Bars whose average price is through the limit only (PX-05 fell from 11.0 to 5.6 under that test). (d) Fill turned round: a second unit sold at the limit (only if (a) makes over 6).
- **Arithmetic.** +4 [g] per fill at -1.2 (it saves the auction). Perhaps 1,000 fills a year. **Data.** Have. **Nearest.** RG-10's ruler as an order, PX-05, LD-04 (entries).

## DO-07 · The opening print breaks the level
- **Story.** DO-02's sellers above, met by the overnight buyers of a break, in the one auction that gives the whole day for the drain.
- **Follows from** talk finding 4 and TS27 (limit-on-open against gaps without news, 12.2 / 3.2 / 3.2).
- **Rule.** Ranks 1-1000, over $10, no item since the close, not up 8% or more yesterday. Fair start = previous close x (1 + beta x SPY's pre-market move). At 09:25 a limit-on-open **sell** at the higher of ten-session high and fair start, plus 0.25 daily units, only if overhead (DO-02) is in the upper half. The limit is the trigger. Out in the closing auction, net hedge. Only sales: under a ten-session low the falling gaps go on (CF11b without news 15.8, the five deepest 36).
- **Control.** Gaps up of equal size in own deviations whose print stays inside the range: must earn under 3. **Dead** if outside less inside is under 6.
- **Variants.** (a) Main. (b) Without the overhead condition. (c) New 52-week highs: under DO-02's story they pay clearly less.
- **Arithmetic.** 10 [g] at 3-4. Counted, all names: gaps up of 1-2.5 units 3,100 a year outside, 5,900 inside; after the conditions about 700 [g]. If inside does as well, TS27 is a fade of size and this idea adds nothing. **Trap:** at equal size a gap ends outside because the stock stood near its high already; so match on the distance to the high before the gap as well, else it's ten-day reversal (PF32). **Data.** Have. **Nearest.** TS27, FL28, FH-08, FL81.

## DO-08 · On the page you leave, off the page you stay
- **Story.** The night pays for most fades (PF23 +2.9, PF6 +5.2, LK65 +2.6) and costs for others (PF45 -3.7). Public movers are bought in the evening for the open: bad for a fade of a riser. Names nobody saw have no such crowd.
- **Follows from** finding 1 (without any word the night is worth 0.5, so the crowd must explain the rest) and DO-01. FL81 fits: the night gives a broken 52-week high 4.5 back.
- **Rule.** Every fade open at 15:45 (the auction order must be in by 15:50). Place of the stock among our 2,000 names by percent change since yesterday's close: 1-30 on its side: closing auction. Otherwise the next opening auction. No extra order.
- **Control.** Same percent and same residual stretch, on the page against crowded off it; risers and fallers apart. **Dead** if the two nights differ by under 3. If DO-01 dies on its step, this one dies with it.
- **Variants.** (a) Main. (b) Risers only: for listed fallers the evening's buyers are on our side, so *stay*.
- **Arithmetic.** +3 [g] on perhaps 500 positions a year, at zero. **Data.** Have. **Nearest.** OF-08 (retail orders of the day), RG-08.

## DO-09 · The third auction of the day (wild, 30 a year)
- **Story.** After a halt the jump is faded for 104 / 2.1 at 24 (to the close 140 at 15), and all of that cost comes from entering *after* the reopening. But the reopening is an auction. Those who couldn't rehearse the price pay in the print.
- **Follows from** finding 7. If it fails, the overshoot is made by the tape after the cross and not by the queue.
- **Rule.** A stop in ranks 1-2000, over $5. While it lasts: a sell 3% above and a buy 3% below the last price, moved with the sector fund. The reopening fills one or none. Out in the closing auction, sector hedge. No sell in a locked name.
- **Control.** The same names entered two minutes later (NW-04's door). **Dead** if the print is less extreme than the next two minutes, or under 50.
- **Arithmetic.** 90 [g] at 4-6. Counted 2013-17: 629 reopening prints, 230 after five empty minutes, 59 of them 3% or more away; with FA-03's shorter stops about 30 fills a year. Median $8.9m in the bucket. **First question to the broker, before any code:** does an order sent during a halt reach the cross?
- **Data.** Have (`n_reopen`). **Nearest.** NW-04, FA-03, LL115 (all enter after the print).

## DO-10 · Fresh and old (a ruler, no trade)
- **Story.** At 13:00 nothing ends, so a recoil within five minutes must belong to the last part of the stretch; what is older pays at the bell and at night.
- **Rule.** PF23's trades, stretch split into fresh (since 12:30) and old (open to 12:30), path at 5, 60, 120 minutes, last bucket, closing print, next open, on both parts at once (group means, 3 x 3).
- **Use.** If fresh pays only the first five minutes, it earns 1.4 at 2.3 and should be dropped from the score for anyone who crosses; the old part keeps its gain with fewer trades. **Dead** if both parts have the same path. Cost to test: one table. **Nearest.** AF-01, FA-10.

---

## Lines for other areas, not ideas
- Fades of 13:00-14:30 in ranks 1-200 leave on the tape at 15:57-15:59 (effective half-spread 1.35 against 1.2), not in the auction: +0.6 [d] for 0.2.
- PF33 before 11:00 is the only part of it that pays by itself in the session today (17.0 and 11.4 by hour of entry).
- One net hedge for all two-sided lists.

## Checked by B
- **Clock:** DO-02, 04, 05, 06 and 09 enter or leave between 09:35 and 15:55 (five of nine trades); the rest use two auctions.
- **Not independent:** DO-02, 03 and 07 are one bet on PF33's drain; DO-01 and 08 one bet on the page; DO-05 and 06 are two forms of one exit, never both, and count as a *difference* to the parent, not as gross.
- **Test order:** DO-10 with the path of PF33 (no new trades), then DO-04, DO-03, DO-05, DO-01. DO-02 before DO-07, DO-01 before DO-08.

## Rejected
- **Enter 13:00's fades at 15:00** (A): saves 0.3-0.7, loses 2. **The recoil as bounce** (A): refuted by midpoints. **Dear names wait for the closing auction** (A): the night isn't larger there. **Old stretch through the auction** (A): LL59's young residual does as well.
- **Crowded losers flipped at the bell** (A): PF40, TS87, and borrow. **Limit-on-open where households are absent** (A): the lowest retail third earns -2 on the deepest gaps, there is nobody who overpays.
- **Follow the page through the night, fade what is crowded off it** (B): nobody could be named who sells at 09:30. **Turn at lunch** (B): 6.0 isn't different from 3.9; lives on as DO-05's dose.
- **Second ticket for parted twins at the close, holding fades overnight, one hedge** (both): any quant's list. **Spread-timed entries** (PF58) and **choice by own cost** (MS-07, LD-08): closed by talk finding 3. **The wholesaler's receipt as a cost map** (B): a measurement (P5-10), not an idea.
