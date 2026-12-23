# Fades: rescue of reversals within the day

*Round 6, pair A and B, 2026-12-22. Results from the table of 2012-2017 only; no back-test, no look at the trade store (it was still
empty). All our own counts stop at the trigger: flow, volume, spreads and coverage, never a return after the event.*

## What the talk found

1. **"How do you see that he has finished?" is the wrong question.** Around a first touch of -6% without news (9,262 cases) net flow is
   -12% of volume in the bucket of the touch (biased: a touch is chosen for selling) and +1% in the next one; it has almost no memory:
   the fifth with the heaviest selling right after the touch shows -0.4% over the next half hour, the lightest +1.2%. Every rule that waits for calm loses
   (TS53 -4.7, TS55 beyond 2.5 ranges -5.6, TS59 -0.1). The price comes back because nobody presses any more, not because somebody buys.
2. **The better question: was there a seller at all?** A pushed price returns, a price that was only marked down stays (FA-01).
3. **Nobody is frightened.** Quoted spreads don't jump at the touch (-4%, ranks 1-500: 6.7 before, 6.6 at, 6.6 ten minutes after).
   Waiting makes a fade neither safer nor cheaper.
4. **Our cost model is too kind to fallers.** Half-spread five minutes after the touch, quoted mean against model: -6% in ranks 1-500
   5.3 against 3.2, in 501-1000 8.9 against 5.0; -8% in 501-1000 10.9 against 5.6 (72 sample sessions; 139, 214 and 69 cases, no crash
   day guaranteed). **All costs below carry a surcharge of 1-5 bp for this.** Against it: 2-5 bp of the modelled cost is impact at
   $25,000, which falls with the root of the ticket.
5. **A large order at one price pays only if it is in nobody's diary.** Third-Friday openings are 5 to 15 times normal and earn 0.2 (FL33);
   unexplained heavy auctions earn 9 to 52 (FL95, LL58).
6. **Rule for every "who": show his footprint in volume before asking for his return.** It killed European desks in ten minutes.

## Common definitions

- **Own news:** an 8-K, or a story with at most 4 tickers that isn't only a movers list, a "shares are lower" note, a halt notice or an
  option note, between the previous close and the decision. (The present filter calls these lists news and drops 426 of 5,354 fallers.)
- **Residual** `r`: move since the open less beta times SPY. **Cheap list, score, tails, exits:** as in PF23 (`f200_reversal_score.py`).
- **Flow:** tick-rule buys less sells from `D.flow`. Names under Rule 201 (`locked`) are left out of every rule that reads flow.
- **In:** two-minute VWAP from the minute after the decision. **Out:** closing auction, unless stated. **Hedge:** sector ETF at beta for
  the *net* of the book, unless stated. **Ticket:** $25,000; $12,500 for fallers.
- Gross and cost in bp per trade. "Story" in the evidence line means: no number of ours or of the table supports it yet.

---

## FA-01 · Pushed or marked: fade only the moves that somebody made

**Story.** Some moves are made by orders: sellers press, makers give way and take the price back later. Others happen without orders:
makers move their quotes because they know something. The first is pressure and returns; the second is information and stays. PF23 fades
both. The loser is the hurried seller, who pays for speed on purpose. It lasts because a reversal book looks at the price, and the price
looks the same in both cases.

**Rule.** 13:00, PF23's score, cheap list, no own news, top and bottom 5%. Pressure `P = k * sign(f) * sqrt(|f|)`, with `f` = net flow from
the open to 13:00 in dollars over 20-day dollar volume. `k`: slope through zero of `r`/sigma on `sign(f) sqrt(|f|)` over the 60 previous
sessions, same window, shrunk to the size group's slope (weight of one median name). Pushed share = `P / (r/sigma)`. Trade the **top third** of the day's
candidates by share, against the move. No hedge per trade; the book is held balanced. Out at the next open.

**Control.** Names whose flow points *against* the move (34% of the tails). They should earn about zero. Then both again within thirds of
the volume ratio. **Kill:** to the same close, top third less "against" under 3 bp (standard error of the difference about 0.8).

**Variants.** (a) Out in the closing auction. (b) Everything except "against". (c) Decision at 14:00.

**Evidence.** PF23 earns 3.9 to the close and 6.8 to the next open (56,332 trades). Trades *with* a strong flow that the price went against, the
"against" cell, earn 0.3 (TS68, 93,639). If a third of PF23 earns that, the rest earns 5.7 (TS68's price moves are mostly smaller than PF23's, so this is a guess, not a measurement). Same direction: many trades 2.8, few 1.0
(TS44); heavy 4.5, light 1.8 (FL82); sweeps and exchanges 3.6, blocks and off exchange 1.3 (PF28). Counted: the share is unrelated to volume (0.01),
depth (-0.05), price, size and own volatility (0.09). But flow explains only 5% of the move at the median: read the *order* of the names, not the level.

**Arithmetic.** 8-10 gross to the next open at 4.5 (variant a: 5.5-6.5 at 4.4). 3,100 trades a year; variant (b) 6,200. Capacity: ranks 1-600, wide.
**Data.** Have. **Nearest.** PF28 (asks which venue), TS68 (trades the unexplained part). Nobody faded the explained one.

---

## FA-02 · The price list: each stock is faded at the depth that pays for its own spread

**Story.** The gain grows with the depth *in percent*, faster than in proportion (6% 20.0, 8% 39.1, 10% 72.7: PF45, TS60), while the
cost depends on size and hour. One threshold for all is too deep for the largest names and too shallow for rank 900. The seller is anyone in a hurry in a single name; what we are paid
for is the fear that somebody else knows something. An explanation follows within two hours in only 3% of cases (counted, 9,452 falls of 6%).

**Rule.** Every five minutes from 10:00 to 15:00: first five-minute close with |`r`| beyond **2.5% in ranks 1-200, 3.5% in 201-500, 8% in
501-1000**; price over $10; no own news. Against the move, once a day per name.

**Control.** The same percentages exchanged between the groups (3.5% in 1-200, 2.5% in 201-500). **Kill:** gain at *fixed* percent (3-4%) in ranks 1-200
under two thirds of that in 501-1000. Then the curve is only the curve of the spread and no list can help. Report by own
volatility too: at fixed percent flat in sigma, or rising?

**Variants.** (a) Without names whose flow since the open opposes the move (19-25% of the events). (b) Falls only. (c) 6% in 501-1000.

**Evidence.** The upper half of the curve is measured, the lower half is not. PF26 (five deviations in an *hour*, about 3.5%) 11.0 at 7.9; PF23 beyond 2.5
deviations 5.6 at 6.3; both faster or cleaner triggers than this one, so we expect less than a straight line through them.
**Arithmetic.** Ranks 1-200: 6-8 at 4.5; 201-500: 9-11 at 6.5; 501-1000: 28 at 16 (falls 35-39, rises 20: PF45's mirror 19.8). Falls pay more than rises, so read variant (b) first.
Counted a year: 3,200, 2,760 and about 400 (own news there = 8-K or a story with one ticker).
The ten fullest days hold 3-4% of the trades in large names. **Data.** Have. **Nearest.** PF26, PF45: one threshold each.

---

## FA-03 · Reopenings: one print after a stop, with news or without

**Story.** Orders pile up while a stock is paused and execute at one price that nobody could rehearse. The jump overshoots, whatever the reason for the stop.
Round 3 saw it through empty minutes and found few cases; the reopening prints themselves are in our trade features (`n_reopen`).

**Rule.** `n_reopen` > 0 in a bucket between 09:35 and 15:20; reopening price (first price of that bucket after the stop) at least 3% from fair value (last price before the stop, moved by beta times
the sector). Against it, one minute after the end of the bucket. **Out after 30 minutes.** Ranks 1-2000, over $5; one per name and day; no short where Rule 201 is on. Sector hedge.

**Control.** The same dislocation reached by continuous trading within five minutes, same news state. **Kill:** under 50 gross, or not 25 above continuous trading.
**Variants.** (a) Jump over 6%. (b) No own news only. (c) Fewer than 5 names paused in that hour.
**Evidence.** News halts, jump of 3% faded: 120.1 at 14.0 (EV28, t 3.0, 56 trades), with four empty minutes 143.7 at 16.2 (t 3.0, 115), jump of 10% 258.9 (15). *Following* a pause with news loses 155.4
(TS61, t -3.4, 100). **Correction to the talk:** turn 6 read that last row the wrong way round ("reopenings with news go on"); they come back, so news is no filter here. Without news only 2-5 trades are known.
**Arithmetic.** 80-120 at 25. Counted: 678 reopenings in six years without 22 August 2013, 297 with a story of at most 4 tickers or an 8-K, 381 without; 113 a year before the 3% condition, perhaps 40-60 after it. Spreads after a halt are wider than our table: check on trades.
**22 August 2013** (713 name-days, all of Nasdaq shut for a fault) is left out and shown apart: a public reason, so we predict nothing. **Data.** Have. **Nearest.** EV28, TS61, PF51 (which wanted a list still to be built), FL68. **Different:** events from the prints, six to ten times as many.

---

## FA-04 · The session faller, repaired

**Story.** PF45 is the best fade we have (39.1 at 13.5). Four faults can be mended with facts that don't come from its returns.

**Rule.** First bucket after 09:45 with a low at 8% under the previous close, opened above -4%, ranks 1-1000, over $10, to 15:00. Changes:
(1) buy in the minute after the *bucket of the touch* ends, not five minutes later (flow has turned by then, spreads don't improve);
(2) lists aren't own news: 13-15% more events;
(3) no buy when results are *expected* within 15 days (date from last year's quarter plus 364 days, or the calendar as known; never the
actual date): there an 8-K follows within five days in 35% of cases, elsewhere in 11-19%;
(4) no buy when a 10% owner reported a sale in the last 10 sessions and keeps over half his stake (CF8's control: -38.8, t -2.8);
(5) ticket $12,500, so twice as many names for the same money.

**Control.** Each change alone against PF45 on the same days; for (3) the dropped names. **Kill:** all together not better than PF45 net of cost on
2018-2021. If the names dropped by (3) earn as much as the others, take (3) out.

**Variants.** (a) -6% in ranks 1-500. (b) The mirror: up 8%, sold (PF45: 19.8, t 3.1), only where borrow is easy.
**Arithmetic.** 38-45 at 15 (13.5 as modelled, 2-3 more for the measured spread, 1 less for the half ticket), about 420 a year, clumped in falling markets. Report without the ten fullest days.
**Data.** Have. **Nearest.** PF45, TS60, FT32, M-06. **Honest:** a repair, not a new effect.

---

## FA-05 · Who came to whom: resting orders in the largest names

**Story.** A resting bid 2.5 deviations under fair value can be hit in two ways: the stock falls to it, or the sector rises and lifts the bid
up to a stock that stands still. In the first case we serve somebody in a hurry. In the second nobody wanted anything: either the stock is late and
will follow, or the yardstick is wrong. The two have never been separated, and this row has one of the best ratios of gain to cost among the frequent rules (LL77, ranks 1-200: 7.1 at 2.2).

**Rule.** LL77 (`f98_resting_bands.py`), ranks 1-200, 2.5 deviations, its cancels. At the start of each minute label the order: **lifted** if over
half of the distance between fair value and last price comes from the sector's move since the 30-minute base; **served** otherwise.
Post both, book them apart. Exit: resting at fair value; what is left at 15:50 goes at the market (in ranks 1-200 half a spread then, 0.8, is no dearer than the auction LL77 uses).
Extra condition for *lifted*: the closest partner (residual correlation above 0.6) has risen too; if only the fund rose, it is one heavyweight's news.

**Control.** Each label is the other's control; then *lifted* with a partner that stood still. **Kill:** the two labels differ by under 4 bp.
**Variants.** (a) 3.5 deviations. (b) The rest in the closing auction, as LL77. (c) *Served* only when flow in the last 5 minutes is one-sided by more than 10%.
**Evidence.** Quiet laggards catch up 4.8 (PF57, t 8.0), so *lifted* may well be the better half.
**Arithmetic.** The better label 9-11 at 2.2; 15,000 fills a year together, perhaps 5,000-8,000 for one. **Fills:** trade-through in the bar, as in LL77;
check on the 120 quote sessions before believing it. **Data.** Have. **Nearest.** LL77, PF57.

---

## FA-06 · Only the leg that was hit

**Story.** Two twins part without news. Usually one was sold and the other did nothing. The quiet twin is the ruler, not a position: trading it pays a second
spread for no gain.

**Rule.** LK64's events (tested pairs and text peers that correlate, split without news, 11:00-14:30). Trade only the leg with abnormal volume,
only if it is in **ranks 1-500** and its net flow has the sign of its move. Out at the close, sector ETF as hedge.
**Control.** The quiet leg alone; the active leg with flow against its move. **Kill:** under 10 gross in ranks 1-500.
**Variants.** (a) Ranks 1-1000. (b) Three sessions (LL57 grows from 10.3 to 20.7).
**Arithmetic.** 10-12 at 5 (LK64: active leg 13.4 at 7.8, t 6.3, 4,119 trades, all sizes). About 300-400 a year. **Data.** Have.
**Nearest.** LK64. **Honest:** a cut that any good quant would try; it is here because its parent already earns.

---

## FA-07 · Heavy openings that nobody expected

**Story.** An order collected overnight and executed in one print ends with that print. It dislocates the price only if it surprises: expiry Fridays
are 5 to 15 times normal and earn nothing (FL33), unexplained heavy auctions earn 52.5 by 10:30 (LL58), light ones about -4 (by subtraction).

**Rule.** 09:35. Surprise `s` = opening volume over its 20-day mean, divided by the median of that ratio over all names of the size group that have opened
(this takes out expiries and index days). `s` >= 2; opening gap less beta times the sector's gap beyond **1.5 daily deviations**; no own
news; ranks 1-1000. Against the gap from 09:35 (names not open by 09:33: two minutes after their print, until 10:00). **Out at 10:30.**

**Control.** Same gap with `s` under 1.2; third Fridays with a high raw ratio and a normal `s`. **Kill:** under 20 gross, or not 15 above `s` < 1.2.
**Variants.** (a) 2.5 deviations (LL58's own). (b) Out at the close. (c) `s` < 1.5, but the first *minute after* the print over 5 times normal and the ten-session low
or high jumped by the gap: broker stops fire after the auction, not in it.
**Arithmetic.** 25-30 at 13 (main), 45-50 at 13 for (a) with 130 a year. Main: about 1,200 a year; counted 2,000 a year at 1.5% beyond the market
with a raw ratio over 2, before the sector adjustment. **Data.** Have. **Nearest.** LL58, FL30, TS26, CF39 (over 4 times normal, entered at 10:00: 5.9 at 9.2, ranks 1-500 11.7 at 7.6, so the first half hour matters). **New:** surprise instead of size.

---

## FA-08 · Fade only the side on which everybody is already full

**Story.** When SPY falls, dealers in every stock end up long. They charge for the next seller and welcome buyers. So on a falling day falls overshoot and rises
don't, and the reverse on a rising day.

**Rule.** 13:00, SPY's move since the open beyond 1.5 of its units (PF6's market state). PF23's tails, **only names that moved with the market's sign and further
than their beta**. Against them, hedged with SPY at beta, out at the next open.
**Control.** The other side on the same days; the same side in names matched on beta and size but not stretched, to take out the market's own bounce.
**Kill:** crowded side less other side under 5, or the matched names bounce half as much.
**Variants.** (a) Out at the close. (b) Down days only. (c) Without the ten fullest days.
**Evidence.** PF6 pools both sides: 7.6 to the close, 11.7 to the next open without a hedge (7,212). S-10's probe: long side 18.2, short side 3.7.
**Arithmetic.** 12-14 at 5.6; 600 a year on 25-30 days. **Data.** Have. **Nearest.** PF6, S-10, LL79. **Honest:** any good quant has this; the split by side is missing.

---

## FA-09 · Who moved, the stock or its yardstick?

**Story.** A residual of -2.5 arises when a stock is sold while its sector stands still, or when the sector rises and the stock stands still. The second has no
seller. PF23 mixes them, and on days with a large market move the second kind must dominate. So PF6's doubling may be catching up, not healing, and FA-08's story would be wrong.

**Rule.** PF23 at 13:00. **Movers:** own move since the open has the residual's sign and at least two thirds of its size. **Still:** own move under one third. Fade movers
at the market; for still names post a limit at the last price for 30 minutes, then give up. Out at the close.
**Control.** Movers and still names in the same volume third, on calm days and on moved days. **Kill:** the halves differ by under 2 bp.
**Variants.** (a) Still names at the market. (b) Still names only if the closest partner moved with the sector.
**Evidence.** Story, and a table that leans to "equal": laggards 4.8 (PF57), PF23 3.9. **Arithmetic.** The better half 5.5-6.5 at 4.4, still names by limit 3-4 at 1.5;
3,000-4,000 a year each. **Data.** Have. **Nearest.** PF57, LL63. Run it with FA-01: "still" and "against the flow" overlap.

---

## FA-10 · Healed on light volume: does the night belong to those who have begun to come back?

**Story.** The night adds 2.9 to the 13:00 fade, yet the same residual bought *at* the close earns 0.9 (LL59) and heavy stretches still out go on
their way (NE67 2.0 by the open, 7.0 by the next close). One explanation: the night's gain sits in names that have started to heal. Healing on *less* volume than the fall says that pressure left, not that a new buyer came.

**Rule.** Names in PF23's tails at 13:00. At 15:40: 25-75% of the 13:00 residual is recovered, *and* volume
over the half-hour norm (`dv20`) since 13:00 is below the same ratio from the open to 13:00. In the closing auction with the healing (long what fell), out at the next open.
For a fade already held, this is only the decision to stay.

**Control.** (i) Unhealed (under 25%). (ii) Same residual left at 15:40, never stretched at 13:00. (iii) Healed on *more* volume. **Kill:** healed on
light volume under 3.5, or not 3 above (ii).

**Variants.** (a) Any volume. (b) Residual at 15:40 between 1 and 2 units whatever the path.
**Evidence.** Story. **Correction to the talk:** the sum in turn 6 assumed 30% unhealed. Counted at the 13:00 tails (ranks 1-600, plain residual, 53,963 names): **81% are unhealed at 15:40**, 18% healed by 25-75%, 1% more.
So healers alone can't carry the 2.9 (they would need 15-24 each); most of the night must come from ordinary, still-stretched names, and only the heavy ones among them go on. PF24's own control (complete healing) has 62 trades, 21.9, t 0.8.
**Arithmetic.** 3-5 at 2.6 as a trade of its own; as an exit choice nothing extra is paid. Counted: 5,602 in six years, 930 a year (1,600 with variant a). **Data.** Have.
**Nearest.** PF24 (follows the unhealed), NE67. **Different:** the condition is the path and its volume.

---

## FA-11 · The speed thermometer

**Story.** How dear is patience right now? Look at things that should be equal: of the gaps that opened between twins in the last hour, how many closed within 20
minutes? When few do, the people who close gaps are busy or out of money, and every *other* fade is better paid.

**Rule.** Pairs of ranks 1-300, residual correlation of the previous year above 0.8 (or LL46/LL57's lists), no own news on either. A gap opens when the spread passes 2.5 of its units and is
still there two buckets later. Speed at 13:00 = share of the gaps opened between 11:00 and 12:40 that have halved within 20 minutes, less its 60-session mean.
Slowest third of days: PF23 at twice the size, in names that are in none of these pairs. Fastest third: no trade.
**Control.** The same cells within high and low SPY variance and VIX (PF31). At least 10 gaps, else no signal. **Kill:** slow less fast under 3 bp inside high variance.
**Variants.** (a) Speed of the last five sessions. (b) A rise in speed after a slow hour as the time to enter.
**Arithmetic.** 7-8 at 4.8 on a third of days (PF31's best cell: 5.9 at 5.3; the morning's fades lost: 5.7-6.1). 3,000 a year. **Evidence.** Story. **Data.** Have, pairs to be rebuilt.
**Nearest.** PF31, PF6, FT34. **Beware:** last prices are stale and bounce; hence halving, two buckets, large names.

---

## FA-12 · Bought last week by an insider, falling today without a reason

**Story.** The discount is fear of hidden news. An officer who bought in the open market within the last 20 days would have broken the law if he had known of any.
The seller of the hour doesn't stop to look.

**Rule.** FA-04's trigger at **-6%** (ranks 1-1000), no own news, and an open-market purchase (code P, over $25,000, officer or director) accepted within the last 20 calendar days before today.
Buy after the bucket of the touch; out at the close.
**Control.** Same depth, size and own volatility without a purchase; purchases 60-120 days old. **Kill:** under 10 above the first control.
**Variants.** (a) Three sessions. (b) -4% in ranks 1-500. (c) Price today below the insider's own.
**Arithmetic.** 30 against 20, at 15; 80 a year (488 counted in six years). **Evidence.** Story; EV113 (purchase *after* a fall: 90.7 in five sessions) shows the other order pays. The wider version (10-Q just
filed, offering just priced) failed: no fewer 8-Ks afterwards, and offerings go on falling (EV31 -28.5). **Data.** Have. **Nearest.** EV118 (untested), EV113.

---

## FA-13 · The innocent echo

**Story.** Makers in one stock read the tape of its twin. When the twin is sold hard, they lower this one, though nobody sold a share of it. If the push returns, the echo returns with it.

**Rule.** Faller: no own news, `r` beyond -3%, own net flow under -3% of volume, pushed share (FA-01) in the top third of the day. Partner: one of its three
closest (last year's residual correlation above 0.6), down over 1% against the market, **its own net flow within 3% or positive**, no own news. Buy the *partner*, once a day, out at the close.
Mirror for rises. **Control.** Partners that were sold too; echoes of a faller with own news (should go on). **Kill:** under 8, or not 5 above "sold too".
**Variants.** (a) Ranks 1-500 only. (b) At least two partners echo.
**Evidence.** Footprint counted: 3,363 pairs with a pushed 4% faller; 2,690 partners down over 1%, of these 1,637 sold too, 751 not sold, 302 net bought. **Against it:** peers that moved together
return less (PF26 2.6 against 11.0), a bystander dragged along -2.4 (NE48). And an unsold name is by FA-01 a *marked* one: the two ideas test each other.
**Arithmetic.** 8-10 at 5.5; 60-175 a year for falls, twice that with rises. **Data.** Have. **Nearest.** LK64 and PF27 (need the twins to part; here they fall together).

---

## FA-14 · The answer on the wire

**Story.** Fear has an address. When the company denies, clarifies or repeats its outlook, or an analyst calls the fall wrong, while the stock is falling, the frightened seller has lost his reason.

**Rule.** Stock down 4% or more since the previous close at that minute, story published 09:45-15:00 with at most 3 tickers. A reader (language model, text only, no prices) answers: what was feared; does this text contradict
it, and who speaks (company, analyst, other)? Buy two minutes after publication if it contradicts. **Out after 60 minutes.** Top 2000, over $5.
**Control.** Stories on the same kind of day that confirm or don't address the fear; the same fall without a story. **Kill:** under 25 gross, or most of it gone in the first two minutes (report the price from minute 0).
**Variants.** (a) Company only. (b) To the close.
**Arithmetic.** Story: 25-35 at 18 (two spreads); up to 100 a year by title words (377 defending and 219 denying name-days in six years), fewer after reading. **Data.** Have; reading costs a few dollars. **Nearest.** LK26 (next
morning: -2.0 to the close, -47.7 in three sessions, so no holding overnight), EV36, EV41.

---

## FA-15 · The curve without a company (a control that can be traded)

**Story.** If depth pays because people fear a hidden story in one firm, the same depth in an industry fund must pay nothing.

**Rule.** Industry and commodity-equity funds of our list; first five-minute close 2% away from beta times SPY since the open, 10:00-14:30. Against it, hedge SPY, **out at 15:25**, before leveraged funds
rebalance. **Control.** FA-02 at 2.5% in ranks 1-200, same days. **Reading:** zero or below supports the single-name premium; as much as in stocks refutes it, and then the fund is the cheaper trade.
**Kill as a trade:** under 6. **Variants.** (a) 3%. (b) From 15:30 to the close *with* the day's move (FL1 3.7 at 1.9).
**Arithmetic.** We expect 0 (sector moves were *followed* for 1.5 at 11:30, LL67); needs 6 at 3-4. About 350 a year at 2% and 110 at 3% (counted 1,329 down and 1,215 up at 2% with USO, TLT and GLD in, which are left out here: about one in seven). **Data.** Have. **Nearest.** LL67, TS6, TS11.

---

## In what order to test

1. **FA-01**: one run at 13:00, nothing chosen on a return, and it decides how FA-02, 06, 09 and 13 read flow.
2. **FA-02**: its kill test is a statement about the whole family.
3. **FA-03** (a new event list for a rule that already paid), **FA-05** and **FA-09** (one split each of rules that exist), **FA-07**.

FA-01, 08, 09, 10 and 11 cut the *same* PF23 trades, FA-02, 04 and 12 share the deep fallers: their gains don't add up. If FA-01 holds, test the others *within* pushed names only.

Trades that both start and end between 09:35 and 15:55: FA-03, 05, 07, 14 and 15. All others start there and leave in an auction, except FA-10 on its own, auction to auction (it stands on a fade opened at 13:00).

## Rejected

| Idea | Why |
|---|---|
| Wait until the seller has finished (quiet, retest, reclaimed low, clean-up block, sweeps that stop) | flow turns within five minutes and has no memory; TS53, TS55, TS59, FL72 lose |
| The stop ledger: holders' purchase prices, a bid behind the last stop | levels add nothing (FL80, FL81 and their placebos); the late market order buys lower than the waiting one (42.8 against 21.5, different universes) |
| Stops at the bell | they fire after the auction, not in it; light auctions earn about -4. Survives as FA-07 (c) |
| Owners are finite once shorts are barred (Rule 201) | names locked from the open fall 43.7; the gain grows with depth where no law applies |
| European desks go home at 11:30 | no footprint: volume after 11:30 in the most European-held fifth differs by under 1%, also in the weeks when London closes an hour later and on its holidays |
| Programs that start together | FL84: against an order after its end 0.3; clusters of flow can't be told from luck |
| Takeover targets that widen together | 5 live cash deals a day in our table, 10 days in six years |
| The 10% owner whose holding reaches zero | 618 forms but 67 companies, three quarters filed in the evening; CF8 34.5, t 1.4. Its other half is filter (4) of FA-04 |
| The company that has just sworn (10-Q, offering) | same rate of 8-Ks afterwards (17% against 14-16%); offerings fall on |
| Dip-buyers sell in the last half hour | true (-0.35% of volume, se 0.04) and a tenth of a push: 1-3 bp, less than the late bounce |
| Leave when the explanation arrives | the price is gone in the same second; 3% of cases |
| Fade, last-half-hour habit and night score in one seat | counts the same money twice; mostly the 2.9 of the night, which FA-01 already holds |
| Two frenzies: sell the retail one, buy the short squeeze | 414 and 116 trades, borrow |
| Post orders after an index jump | few fills; LL77 is worse without its cancels |
| The dealers' book read from the summed net flow of 1,000 names instead of from SPY | it is SPY: correlation 0.77 at 13:00, and only 47 days in six years with heavy net selling and SPY not down |
| Buy only falls whose flow has already turned | flow in the five minutes after says next to nothing about the next half hour (-0.4 to +1.2% of volume) |
