# Wild: outside analogies and wild cards

*Round 6, pair A and B, 2026-12-22. Table of 2012-2017 only; no back-test; the trade store held none of the rows we needed, so we took no look. Our own counts are events, volume and signed flow.*

**Read this first: our strongest result is what died.** We turned some thirty analogies into something countable. Every analogy about *human habit* (pay day, last race, head office on Pacific time, lists read
from A to Z, orders that wait for the Fed) and every *hidden hand* (same burglar, taxi meter, wall that needs no proof) failed its footprint. Three kinds survived:
1. **an answer that is missing** (a fall nobody can explain, WC-01, 02, 07);
2. **physics of the book** (holes come in swarms and take no side, WC-04);
3. **a public office that prints a list without tickers at a fixed minute, and a known way of misreading it** (WC-03, 09, 10, 11).

Each number carries its source: **[table]** a tested row, **[counted]** by us without returns, **[guess]** ours alone. IDs follow the order of our confidence. WC-01 to 06 are ideas, WC-07 to 12 are notes: small samples or cuts of known trades.

**Common definitions.** *Unit*: normal residual volatility of that window (`D.vol(..., resid=True)`). *Own cause*: an 8-K, results, or a story with at most two tickers. *In*: two-minute VWAP from the minute after the decision.
*Out*: closing auction unless stated. *Hedge*: sector ETF at beta, netted over the book. *Ticket*: $25,000.

---

*Checked by B in turn 14 against the talk, the results table and the cost table. Changed: definition and evidence of WC-02, two rows in WC-03, costs of WC-09 and WC-12, count of WC-07 (now an event note).*

---

## WC-01 · The patient without a diagnosis (one experiment, two arms)

**Story.** From a hospital. On the day of the collapse everybody runs to help. On the second day the ward waits for the diagnosis. If it doesn't come, the relatives begin to worry: a holder slept over a loss, asks his broker why, and he has
nothing to say. He sells. The buyers of yesterday's dip were day traders and are gone. If the reason *is* known, the frightened sell at the bell and are through by ten. Payers: in the first arm the holder who needs an explanation
before he can hold; in the second the holder who sells a day-old fact in the first half hour. It lasts because an ordinary book sorts falls by news on the day itself, not by the age of the answer.

**Rule.** Yesterday: residual fall of 3 daily deviations or more *within* the session (opened above -1), results or not. Today: gap within 1 deviation, not under Rule 201, ranks 1-1000. Cause = own cause known by 16:00 yesterday.
- **Arm A, no cause:** sell in the opening auction, out in the closing auction. No exit clause: a cause arrives between 09:25 and the close in only 4% of cases [counted], 89% have none when the day ends.
- **Arm B, cause known:** at 10:00, if still under yesterday's close, buy; out in the closing auction. No stop.

**Control.** Each arm gets the other's entry as well: 2 x 2, cause or none, open or 10:00. **Kill:** if (B minus A) at the *same* entry is under 8 bp, both stories are dead together. Arm A alone dies under 8 gross.
First line of the test: LK26's silent falls split into "fell in yesterday's session" and "gapped this morning". If the gaps carry the -35.4, arm A has a story and no money.

**Variants.** (a) Arm A for cause *and* broker silence (at least three brokers cover, none spoke). (b) Arm B with TS96's conditions (3x volume, close at the low). (c) Ranks 1001-2000.

**Evidence.** LK26's control, falls of 3 deviations on which no broker spoke: **-35.4 bought at the open, three sessions**, t -3.8, cost 5.6, 12,220 trades, 0 of 6 years up; without results -37.6 (t -3.0) [table]. TS60 without news 72.7 to the close,
55.7 to the next close: some 17 are given back (difference of two rows, not a measured entry). TS96, bought at 10:00 after a pause at the low, by yesterday's cause: results 33.7 (t 2.4, 231 trades, 6 of 6 years), other news 32.0 (t 1.0, 174), **no news -5.6** (138) [table].
*Against:* LK27, silent and no story, faded from the next close, three sessions: +3.0 (t 0.4). So the relapse lies in day two or nowhere. Three thin cells pointing one way are a hypothesis.

**Arithmetic.** Arm A 8-15 at 5 (two auctions 2.4, hedge 1.5-2, borrow), 288 a year. Arm B 15 at 8, about 100 a year (153 with a cause, before the 10:00 condition) [counted; gross guessed]. Capacity: open and close auctions of ranks 1-1000, no limit at our size.
**Data.** Have. **Nearest.** LK26 (bought *defended* falls), TS96 (cause only as a split), NW-06 (within the day of the fact), PF45 (day one). New: the age of the answer decides the sign.

---

## WC-02 · The undiagnosed through the night, where the public already sells

**Story.** The worry of WC-01 begins before midnight where private holders are already selling at 15:40. An ordinary faller comes back a little overnight; only the public's sale turns that round. Payer: the private seller who can't sleep over the loss. (He is done early: by 09:30-09:45 private orders are no longer on the sell side in names the public crowded into, so what is left of day two comes from others.)

**Rule.** 15:40: residual fall of 3 deviations since the open, under 10% from the previous close, no own cause so far, `retail_ok`, net private selling since the open over twice the 20-session median of |net private volume|. Sell in the closing auction, buy back in the **next closing auction**.
**Control.** Same falls with private net *buying*. **Kill:** under 8 gross, or the control earns two thirds of it.
**Variants.** (a) Private selling over 5x (PF39's threshold). (b) Out at the next open. (c) No private condition.

**Evidence.** PF39's mirror, private selling over 5x into a fall of 2 deviations, sold close to open: 11.8, t 4.8, cost 5.2, 3,594 trades, 5 of 6 years [table]. **Not a clean number:** the rule file says that PF39's sign was chosen after TS76, FL18 and FL71 had been seen on 2012-2021, so 2018-2021 judges only the new parts (3 deviations, no cause, the second day) and the difference to the control. Against the plain version: losers that fell by day come back 2.3 overnight (TS95).
**Arithmetic.** 18 at 5.5 [guess: 11.8 for the night plus a part of WC-01's day]. Counted, ranks 1-1000: 260 falls a year without a cause; private net sellers in 125, over twice the median in 54, over five times in 18 (falls measured close to close, slightly more than 15:40 will show). Main rule 55 a year, variant (c) 260.
**Data.** Have; the tick pilot (October 2016 on) disturbs `retail_ok`. **Nearest.** PF39 (night only, no question about a cause). *Neither end is in the session; take it with WC-01 as one position where both fire.*

---

## WC-03 · The eleven o'clock opinions

**Story.** Every patent appeal in the country ends at one court, the Federal Circuit. It puts its opinions on its web page on working days around eleven. No wire, no 8-K, no ticker, party names only. Lawyers read them, then the
desk, then the holder. And the layman reads the verb without its object: the verb hits the *judgment below*, not the company. Payer: the holder who learns it at 11:20 or tonight, and the reader of the verb.

**Rule.** List from the court's page: date, parties, lower court, outcome. A fixed table maps parties (subsidiaries too) to tickers; the patent must matter (named in the last 10-K, or the case has a story from the lower court). Sign = (who won below) x (what the verb hits):

| below | the page says | plain reader | sign for the patent owner |
|---|---|---|---|
| owner won | reversed / vacated on validity or infringement | bad | **sell** |
| owner won | vacated on *damages*, liability affirmed | "award thrown out" | **buy** (contradiction), *only after* a fall of half a unit or more: the ruling itself is a small loss, the misreading is the trade |
| owner lost | reversed | good | **buy** |
| owner lost | vacated and remanded | "a mess" | **buy** (contradiction) |
| owner lost on validity | affirmed | "nothing new" | **sell** (contradiction), small: about four of five appeals are affirmed and the price knows it |

Challenger, if listed: the opposite. Entry 11:10. Plain cells: only if the move since 10:59 has the sign or is under half a unit. Contradiction cells: also against the first ten minutes. **Out 12:30**, sector hedge.
**Control.** One-line affirmances without opinion (Rule 36): should do nothing. The other side's sign. The two groups of cells control each other. **Kill:** on the court's *full* list, volume 11:00-12:00 under 1.3 times the morning's level; or plain cells under 15 gross.
**Variants.** (a) Out in the closing auction. (b) Reversals only. (c) Contradiction cells only.

**Evidence.** Volume of the 67 names with a story between 11:02 and noon, lined up on the *clock*: 0.8 until 10:59, 2.7 at 11:07, about 2.0 for a full hour [counted]. Appeals headlines peak 11:00-11:29. *Against:* the sample is made of cases on which the desk
wrote, perhaps because they moved; and double volume isn't a late price.
**Arithmetic.** 30-40 at 8 [guess]; 20-30 cases a year, so six years give 150 trades: enough for t 2 only if the effect is large.
**Data.** **To build:** the court's archive with party names and outcomes (free). *First job: when did each opinion really appear?* Official text says only that opinions are docketed between 08:30 and 11:00 and posted soon after; docket subscribers may know earlier.
**Nearest.** EV53 (legal news from headlines), FT29 (patent *grants*). NW-01's court wins come from the desk.

---

## WC-04 · The empty book has no opinion

**Story.** Lightning strikes twice where the air is already ionised. A stock that had a hole *and* a spike today, both refilled within minutes, has a thin book. Neither was information, or it would have stayed. The next careless market order digs the next hole.
Payer: whoever sends a market order without looking at the book. It lasts because the rest of the world asks whether a dip is information; here the stock has answered already.

**Rule.** *Day unit* = normal 5-minute residual deviation of that half hour times today's median ratio to it (so the hole doesn't count itself). *Hole*: a 5-minute low at least 4 day units under the bucket's start, 60% refilled by the end of the next bucket; *spike*: mirror.
From ten minutes after both are complete, ranks 1-1000, no own cause today: rest a buy and a sell at **6 day units** (about 2.5 of LL77's deviations) from LL77's fair value, renewed every five minutes, to 15:15. LL77's cancels, plus cancel on any story or 8-K. $25,000 a side, one position per name.
Out: resting at fair value, else closing auction.
**Control.** Same depth in day units, same volatility, same hour, no hole today. **First number of the test, written down now:** how often a dip is refilled in ten minutes after hole + spike, against first dips. We did not count it, because it *is* the profit. **Kill:** equal refill rates, or gross not 3 above the control.
**Variants.** (a) Out after 30 minutes. (b) After one hole or one spike only. (c) 4 day units.

**Evidence** [counted], seen at 12:00, ranks 1-500, at equal volatility: after a refilled hole 1.95x dips and 1.82x spikes; after a spike 1.99x and 2.01x; after both **3.6x and 3.4x** (at 6 units 4.2x and 4.0x). An *unrefilled* dip raises the rate only 1.3-1.6x. The swarm takes no side: not a seller, an empty book.
The hole isn't a stray print: the minute of the low trades a median $736,000 (B, 2014). LL77 at 2.5 deviations 3.8 at 2.2, at 3.5 deviations 8.2 at 2.4 [table].
*Against:* "blind to the side" also fits plain fat tails. Then fills are only more frequent, not better.
**Arithmetic.** 8 at 2.2 [guess]. Ten names a day in this state at noon, 19 touches: at most 4,700 a year, perhaps half of them fills. Capacity: the $25,000 is a small part of such a minute.
**Data.** Have. **Nearest.** LL77 (all names), PX-08 (one phantom fill, 60 minutes, either answer), PX-07 (state of the index). New: a two-sided, already refilled swarm as the licence to rest.

---

## WC-05 · The paternity test

**Story.** Text says what a firm writes about itself. Two stocks shocked in the same minutes, again and again, without news, are blood. When true relatives part without a reason, they meet again; look-alikes needn't. Payer: whoever sells one twin in a hurry. Pair books pick by daily correlation and don't look at shocks.

**Rule.** LL57 / LK64 as tested (tested pairs, and text peers that correlate; no news; 11:00-14:30; both legs; close). For each pair `J` = joint shocks of the last 250 sessions (residual 5-minute bars over 2.5 units, same side, same quarter of an hour, no news, quarters with more than 12 shocked names left out)
over the number expected from the two stocks' own rates. Trade the **top third** of the day's pairs by `J`; the others are the control.
**Control.** Thirds of `J` *within* equal daily correlation. **Kill:** top minus bottom third under 4 bp.
**Variants.** (a) `J` as weight 0.5 / 1 / 1.5 over all pairs. (b) Only the leg with abnormal volume (LK64). (c) 4-unit shocks.

**Evidence.** LL57 text peers 13.7 / t 6.2 / 5.8 on 16,372 trades; distance from the whole sector only 1.4 (LL54) [table]. Joint 4-unit shocks repeat next year 17.6 times as often as expected in pairs of *different* industry codes with correlation over 0.35, 2.0-2.6 times at 0.1-0.35,
1.1-1.3 under 0.1 (where unrelated opposite-side shocks also show 1.2-1.4) [counted]. So it finds hidden relatives, not hidden owners. *Against:* much of `J` is correlation once more; and at 4 units only 200-310 text pairs a year have a single joint shock.
**Arithmetic.** 17 at 5.5 [guess], about 900 trades a year. **Data.** Have. **Nearest.** LL43 (which peer group), LL57, LK64.

---

## WC-06 · The wall gives way

**Story.** Peers have risen, this stock stands still although others *buy it at the offer*, on twice its normal volume: a wall. The holder with the large order gets the price of a stock without good news and knows it; he paid for certainty. When his volume is gone and the gap still stands, nothing holds the price back.

**Rule.** Median of 4-6 text peers over 1.2 units since the open, the stock under 0.35, last half hour's volume over 2x normal, no own cause, **net flow of that half hour on the peers' side by more than 5% of volume.** Wait. Enter when two buckets trade under *half of the wall's own volume ratio*, peers still over 1, stock under 0.5,
from 10:30 to 15:00, ranks 1-1000. With the peers, against the sector ETF. Mirror for falls. Out in the closing auction.
**Control.** (i) The same "wall" with flow *against* the peers by more than 5% (an aggressive seller or plain bad news). (ii) Quiet laggards that never had a wall (PF57). **Kill:** not 4 above both.
**Variants.** (a) Ranks 1-500. (b) Limit at the wall's average price while it stands. (c) No flow condition.

**Evidence.** Quiet laggards 4.8 / t 8.1 / 8.1 [table]. Flow during "walls" is zero on average; 38% passive, 41% aggressive [counted]: the picture alone proves nothing. Broken by the rule above, ranks 1-1000: passive **252 a year** (89 in ranks 1-500), aggressive 264, neutral 148; median time 12:40 [counted].
*Against:* TS69 and FL84 found nothing after the end of an order; they had no yardstick for where the price should be.
**Arithmetic.** 10 at 6.5 [guess]; 252 trades a year. **Data.** Have. **Nearest.** PF57, TS68, FH's walls at whole dollars (a price level, not a lag).

---

# Notes: small samples, or cuts of trades that exist

## WC-07 · The family is acquitted

**Story.** While a fall has no explanation, the closest relatives are under suspicion. When a cause arrives and it is the company's alone (departure, lawsuit, lost contract, share sale), they are acquitted. Payer: the holder who sold a peer on suspicion.
**Rule.** A cause arrives 09:40-15:30 on a stock that fell 3 deviations *before* it, on day one or two; words about demand or prices (LK42's list) excluded. Buy those of its three nearest text peers that are still more than 0.5 unit down since the fall began, 5 minutes later; closing auction.
**Control.** Causes *about* demand (should go on); the same peers without a cause (FA-13). **Kill:** not 5 above FA-13. **Variants.** (a) Next close. (b) Ranks 1-500.
**Arithmetic.** 12 at 6.5 [guess]. **Now counted, day one:** 27 unexplained falls a year in ranks 1-1500 get an 8-K or a cause by keyword later in the session; of their three nearest peers 14 a year (82 in six years, ranks 1-1000) are still down over 0.5 *daily* deviations. With units since the open and day two perhaps 30. **An event note: run it as a cut of FA-13, not on its own.** *Against:* a bystander dragged along, faded, -2.4 (NE48). **Data.** Have. **Nearest.** FA-13, LK42.

## WC-08 · Thin days: the informed half stayed at home

**Story.** On some days few people come to work. Moves of the first hours are made by the rest and nobody checks them. Payer: small programmes and private orders whose usual counterparty isn't in.
**Rule.** 11:00: trades in all stocks 09:30-11:00 under e^-0.2 of their median of 21 sessions (120 sessions in six years, 20 a year [counted]); early closes too, decision at 10:30. Residual move since the open over 1 unit, ranks 1-600, no own cause: against it, closing auction.
**Control.** The same fade on days at 0.95-1.05 of the median. **Kill:** not 4 above it. Errors by *day*. **Variants.** (a) Early closes only. (b) Threshold e^-0.3. (c) Lunch hours of August.
**Evidence.** Early closes: following the first hour's residual loses 12.2 (t -3.7, 0 of 6 years, 1,310 trades on some 17 days) [table]. *Against:* fades pay 2.6 in calm and 5.9 in wild markets (PF31), and 1.2 at lunch (FL85). A count of *blocks* adds nothing to the count of trades (correlation 0.86).
**Arithmetic.** 8 at 5.5 [guess], 1,000-2,000 trades on 20 days. **Data.** Have. **Nearest.** TS106, PF31.

## WC-09 · The eleven o'clock cone (event note)

**Story.** Hurricane advisories come at 05:00, 11:00, 17:00 and 23:00 New York time (one hour earlier outside daylight time), with position, wind and *track* as numbers. Television shows the same cone for hours. Payer: people who sell insurers from the map after the track has turned.
**Rule.** Storm forecast to reach the US coast within 96 hours. Change of (forecast wind at landfall x insured value of that stretch of coast) from the 05:00 to the 11:00 advisory. Largest third of changes: insurers and reinsurers (RNR, RE, AXS, XL, ACGL, VR; ranks 500-1000), short when it worsens, long when it eases, 11:06 to 15:55. SPY hedge (XLF costs 3.5-4.7).
**Control.** Insurers without coast; 11:00 without a change of track. **Kill:** move after 11:06 under a third of the move 05:00-11:00. **Variants.** (a) 11:06 to the next close. (b) Florida home insurers (cost 20-30).
**Evidence.** None of ours. *Against:* the advisory averages model runs that reinsurers buy hours earlier. Eight storms in 2012-2017 are eight bets.
**Arithmetic.** 20 at 7 [guess; in and out at the market in ranks 500-1000], some 35 session days in six years, 6 names. **Data.** To build: the hurricane centre's archive (free). **Nearest.** None.

## WC-10 · The Register's desk at 11:15

**Story.** The Federal Register shows rules *before* they are published, at 08:45 and in special filings at 11:15 and 16:15: tariffs, fuel quotas, payment rates. No ticker. Same machine as WC-03. Payer: the holder who hears of it at publication, days later.
**Rule.** Special filings of 11:15 from a fixed list of agencies (health payments, trade duties, environment, energy). A fixed table from subject to 3-10 exposed names; sign from the *change of the number* against the proposal, no number, no trade. Entry 11:25, out in the closing auction.
**Control.** The 08:45 filings traded at the open; filings that repeat a press release. **Kill:** under 20 dated numbers a year. **Variants.** (a) Next close. (b) 16:15 filings, next open.
**Arithmetic.** 20 at 8 [guess], 20-40 a year. **Data.** To build: archive by day (free); times confirmed, number of usable filings **not counted**. **Nearest.** EV52 (policy news by headline).

## WC-11 · The state counts the chips

**Story.** Casinos are the only listed firms whose sales are counted every month by a state office and put on its page, *by property*. Payer: holders who learn in the quarterly report what stood on a public page three times.
**Rule.** States that report by property (Pennsylvania, New Jersey, Ohio, Missouri, Indiana, Illinois, Louisiana, Maryland). Growth over the same month last year, **corrected for the number of Fridays and Saturdays** and less the state's own three-month trend, weighted by the property's share of the owner's revenue; summed over all states published in the last five sessions.
Outer fifth: trade the owner (PENN, PNK, ISLE, BYD, CZR; ranks 600-1700) ten minutes after the last publication, next close. XLY hedge.
**Control.** The uncorrected figure; owners without property in that state. **Kill:** corrected minus uncorrected under 5.
**Variants.** (a) New Jersey alone at 14:10. (b) Five sessions.
**Evidence** [counted]. In six years of headlines: New Jersey 13 stories, 8 of them 14:00-14:09; Nevada 23 of 55 at 09:30-09:39 (by district, so unusable); Ohio, Missouri, Louisiana, Illinois, Maryland and Indiana **none**. *Against:* brokers send these tables out the same morning.
**Arithmetic.** 20 at 13 [guess], 100 a year in names that move together: 12 bets a year. **Data.** To build: eight state archives (free). **Nearest.** None.

## WC-12 · Avalanche or glacier (a cut of PF45)

**Story.** A slab avalanche goes in one crack and the slope is unloaded. A glacier creeps on, whoever stands in front of it. In the crack stop orders and margin clerks sell; in the creep a holder with a schedule, who has until 16:00.
**Rule.** PF45 / FA-04's fallers. Share of the fall in its three worst 5-minute bars *before* the bucket of the touch; top against bottom third **within the same hour**. Buy the top third at the touch, out after 90 minutes.
**Control.** Bottom third, same exit. **Kill:** difference under 25. **Variants.** (a) Closing auction. (b) Down 6%.
**Evidence** [counted]. 408 fallers a year, median share 0.58; over 0.75: 96 a year, touch after 65 minutes; under 0.4: 58 a year, touch after 260. Unmatched, this is only a clock. *Against:* smooth moves don't go on (TS43).
**Arithmetic.** 45 at 21 for the top third (out at the market after 90 minutes pays the whole spread; PF45's 13.5 is with the closing auction), 130 a year [guess]. If the difference between the thirds is as large at the close, variant (a) at 14 is the trade. **Data.** Have. **Nearest.** PF45, FA-04, FA-01 (who pushed, not how it moved).

---

## Rejected, with the reason

- **The same burglar** (pairs shocked together belong to one hand): under 0.1 daily correlation joint shocks repeat 1.1-1.3 times expected, opposite sides 1.2-1.4. Clumping of wild days.
- **Epidemic curve in a peer group:** net new infections per 5 minutes 21.6, 5.7, 2.4, 1.3, 0.6%. Over before R can be read; best cell about 5 bp at 10.
- **Checkout time** (day traders flat by 15:45): stocks the public buys to 15:30 keep being bought to the bell.
- **Losers stay at the table / winners cash in:** seen in all cheap names together, gone stock by stock; short overnight is TS76 (-10.8).
- **Last race** (losers bet long shots late): the share of long shots doesn't move. **Pay-day tide:** nothing on day 1, 2, 15.
- **Orders that wait for the Fed:** volume stalls (0.98 against 1.06), flow doesn't resume (0.148 / 0.157).
- **Alphabet:** correlation -0.012. **West Coast head office:** volume earlier, not later.
- **The visitor returns at the same hour:** 34,000 shocks, no peak next day.
- **The board of gainers / front page:** private volume falls when a name is pushed off, but in gainers the public *sells*; 0.1% of volume at a cost of 12.
- **Doublet** (a second shock as large as the first): 690 a year, but following shocks loses in every row (LL83, TS45). **Time of death** (heat against the 1/t curve): volume has memory and no side; no payer.
- **Taxi meter** (algorithms chase a block): 0.04 of a bucket; taken twice elsewhere. **Detour** (shorts go to the neighbour): peers' flow the same at -10% and -8%.
- **Blackout** (broker outages): four in six years. **Swamped predators:** PF7. **Skeleton crew by blocks:** now WC-08. **Nobody large has touched it:** 13-26 a year.
- **Cuckoo / dolphin** (stock in the wrong sector fund): 52-70 names, LL65 pays 1.2. **Broken wing** (good words beside bad paper): 25 in six years.
- **Tracks in the snow** (gaps in filing numbers): 18-20% against 16%. **Bond guard gone home:** the afternoon area has it. **All-clear on SPY:** 30 a year, TS11.
- **Masking, Kaiser effect:** few hard facts; levels add nothing (FL80, FL81). **Jury's sum:** four a year (livenews counted). **Retail theme followers** (LL45 -12.7): FL26's base line explains nine of it.

**Clock.** Start *and* end in the session: 03, 09, 12. Start in it: 01 (arm B), 04, 05, 06, 07, 08, 10, 11. Neither: 02. WC-04 both when the target is reached, 05 and 06 leave in the auction because it's cheaper.
**Order of testing.** WC-01 first: an afternoon's work on existing code, and it can kill three ideas at once (01, 02, 07). Then WC-04's refill rate, then WC-05 as thirds of an existing result. WC-07 only as a cut of FA-13. Before building WC-03: one month of the court's archive with real times.
