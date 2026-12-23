# Theses: shocks, halts and forced trades (SH)

*Pair "shocks", 2026-12-22. From the talk in `conversation.md`. "/" means gross / cost in bp, round trip, hedge included. Numbers marked T come from the table 2012-2017, C are our counts of events, flow
and volume on 2012-2017. Nothing here was back-tested. Forecasts are judgement.*

## Read this before ranking

- **Run one table first (SH-00).** PF45's fallers (down 8% since the last close, opened above -4%, no news) in four cells: *lone or herd* (touch number 1-10 of the session, or later) x *hedge* (sector fund as
  tested, or the industry's own fund: XBI for SIC 2833-2836 and 8731, XOP for 1311, 138x and 2911, at the stock's own 60-session beta). T: all 39.1 / 13.5 (2,546), first ten 30.0 (1,992); by subtraction the later
  554 earned about 72 (weights ignored). C: 47% of the fallers on crowd days are drug or oil names whose industry fund was down 4.0-4.3% at the touch, while the sector fund we hedged with was down 1.3-2.7%.
  LD-05 (the lone faller must earn more) and SH-02 (the herd earns more) contradict each other. This table decides, and it says how much of PF45 was a long position in XBI and XOP.
- **What we learned about the questions of the area** (C, flow and volume only):
  1. *When is the bottom?* There is no unfinished seller to wait for, and no clock (stream of fallers dries up, fund half back, quiet) is likely to beat entering at the touch: T, TS60 made 41.5 of its 72.7 in the first hour.
  2. *Falls and jumps aren't mirrors, but not in the way the talk says.* **Correction (B, last check):** turns 10 to 12 claim that a fall finds buyers for two hours. That was Rule 201's marking. Split by the lock,
     net flow by quarter hour after a no-news touch of -8% is +3.6, +4.3, +2.9, +4.6% where the lock is on, and **-6.7, -1.4, -1.1, -1.7, 0.0** where it isn't (se 0.3-0.7). So a free faller is still sold for about an hour, gently.
     After +8%, where no lock exists, the tape is balanced from minute 15 (-0.1, +0.1, +0.7, +0.4). A jump loses its buyers, a fall keeps its sellers.
  3. *Rule 201 can be seen, in one thing only.* Names that touched -10 to -11% have a day-two net flow of +3.2% of volume, those that stopped at -9 to -10% have -0.5 (se 0.15): barred shorts sit on the offer and are lifted. On day
     three the locked names are sold more in the first hour (-2.0 against -1.0, se 0.3). No queue that can be read name by name, no substitute short in the twin, no race before the trigger. **Retail marks
     also jump at the threshold (-0.75 against -0.04): don't use them, or trade signs, on locked days.**
  4. *Whoever picks laggards picks coincidences.* Fake neighbours "stayed behind" in 10.1% of cases, true ones in 12.7%. Pick by a link, a text or the tape, and always count fakes.
  5. *Inside the session "no news" is a clean label:* after 30 minutes 96% of fallers are still without an item.
- **Costs of fallers are higher than the engine's.** The fades pair measured 1-3 bp more than the model for stocks five minutes after a big fall. It is included below.
- **Overlaps written elsewhere this round:** SH-04 with RG-09 and MX-03 (build one event table with three sorts), SH-02 with FA-04 and LD-05, SH-03 with LD-12, SH-06 with FA-13, SH-09 with OF-02. The greedy reopening (NW-04) and "goes on once
  explained" (NW-05, TR-02) are theirs, we dropped ours.

| Id | Idea | Enters / leaves | Gross / cost | Trades a year | Confidence |
|---|---|---|---|---|---|
| SH-01 | The reason belongs to somebody else | 2 min after the item / close | 12 / 6.5 | 46 | medium, few |
| SH-02 | The industry breaks: buy the broken against their own fund | touch + 5 min / close | 40 / 17 | 142 (32 days a year) | medium |
| SH-03 | Sell the jump by an offer, then at the market | touch + 15 min / close | 15 / 9 | 370 | medium |
| SH-04 | The scar: the index came back, the tape says who had to sell | in session / close | 10 / 6.5 | 315-470 | medium |
| SH-05 | The two broken ones | later touch / close | 38 / 29 | 33 | low, few |
| SH-06 | The echo with a balanced tape | in session / 90 min | 7 / 5.5 | 730 | low, sign open |
| SH-07 | Own the industry fund after the fourth broken name | in session / 15:50 | 12 / 5.5 | 43 | low |
| SH-08 | Broken against its nearest unbroken | touch + 5 min / close | 40 / 22 | 140+ | low, a test |
| SH-09 | Day two at ten | 10:00 / 15:50 | 20 / 11 | 170 | low to medium |
| SH-10 | The second morning of a jump | 10:00 / close | 30 / 13 | 78 | low to medium |
| SH-11 | Holes with addresses | resting bid / 30 min | 20 / 5 | 100-300 | low |
| SH-12 | The shock that left the bonds asleep | in session / 60 min | 3 / 0.8 | 114 | low, any desk has it |
| SH-13 | The first free hour (exit rule for M-01) | open / 10:45 | rule | 600 | low |

All enter or leave inside the session, five do both (SH-06, 07, 09, 11, 12). **Power:** SH-01, 05 and 07 have 33-46 trades a year; with a residual of 120-200 bp a trade their standard error over six years is 7-12, so even if
true they reach t 1-2. Read them as experiments with a control, not as trades to be passed or failed by their own t.

**Order of testing.** SH-00, then SH-02 (same events). SH-06 next: 4,377 trades, one run, and it decides together with FA-01 whether a marked move returns or stays. Then SH-03 (one order type against another on known trades), SH-04 in the shared
event table, SH-01. SH-05, 07 and 08 only if SH-00 says that the hedge or the herd matters. SH-02, 05, 07 and 08 use the same crowd days: their gains don't add up, and 2015-16 holds three quarters of them.

Definitions. *No news*: no story and no 8-K since the last close, known at the decision. *Unit*: a name's own daily sigma x sqrt(0.6 x share of the session). *Net flow*: tick-rule buys less sells over volume. *Broken*: low at or under -8%
against the last close (`ref`), opened above -4%. *Industry*: the two SIC groups above; for the others the two-digit SIC.

## SH-01 The reason belongs to somebody else

**Story.** S moves 2% in an hour and nobody knows why. Makers in its neighbour P mark P along, because it could be the industry. Then an item on S appears and the reason is S's alone: a share sale, a trial, a resignation. From that
minute the ignorance that moved P is over, and the text says so, not a price. The loser is whoever sold P in the dark. It lasts because news filters look at the name in the headline, and P has no headline.

**Rule.** S: ranks 1-1500, residual (beta x SPY) move of 2% or more within 60 minutes, no news. First own item within two hours after. P: up to three partners, ranks 1-1000, residual correlation over 0.3 (previous year), no news;
moved the same way by at least one own unit, *at least half of it in S's steepest ten minutes or the ten after*, and half of that still there. Class of the item by the fixed list below, first hit wins. *S alone* and *unread* are
traded: fade P's move two minutes after the item, marketable, 09:50-15:00, out in the closing auction, sector ETF hedge, equal size, one trade per P and day.

*List.* **Travels:** channels m&a, earnings, guidance, rumors; words quarter, results, sales, revenue, guidance, outlook, sees, preliminary, acquire, merger, buyout, takeover, bid, strategic; 8-K 2.01, 2.02. **S alone:** channels fda, offerings,
management, legal; words offering, placement, convertible, contract, award, order, partner, licence, stake, activist, spin, buyback, dividend, chief officers, resigns, trial, phase, approval, patent, lawsuit, court, verdict, settle, probe,
recall, upgrade, downgrade, initiate, target, short report, fire, bankrupt, delist; 8-K 1.02, 2.04-2.06, 3.01, 3.02, 4.01, 4.02, 5.01, 5.02; ratings, 13D. **Says nothing:** shares are higher, movers, halted, unusual options, volume, hearing. **Unread:** the rest.

**Control.** *Travels* (198 pairs): P must not come back. Fakes: names of the same size and volatility without correlation, same rule. **Kill:** traded less *travels* under 10, or gross under cost.

**Variants.** *S alone* only (131 pairs). P long or short plus S held in the direction of its move, ten minutes after the item. Partners by expected echo over 25% (SH-06) instead of correlation.

**Arithmetic.** 12 / 6.5 (half a midday spread 2-3, auction 1.2, hedge 1, and the surcharge for a spread that is wide just after an item nearby). C: 505 timed pairs on 259 days, true partners pass 3.9 times as often as fakes; 277 are
traded (131 on 77 days and 146 on 83), 46 a year; 303 of the 505 are in ranks 1-500. A quarter are coincidences. P's displacement is 1.8% at the median, so 12 is a fifteenth of it. The class *unread* is mostly 8-K 7.01, 8.01 and 1.01: a reader
(language model, 396 texts, a few dollars) should replace it; the word list is only the first pass. Capacity $50,000. One seat, not a business: its use is the
difference it measures. **Data.** Have (item classes to be coded). **Nearest:** NE48 (bystander dragged along, faded, -2.4): there P moves *after* the news, here before it. LL2, LL14.

## SH-02 The industry breaks: buy the broken against their own fund

**Story.** When four drug developers are down 8% in one session, somebody is being redeemed and sells what he holds. The names fall together, dealers are long all of them, and the individual reader sees "a stock without a reason". The loser is
the fund that must sell by the bell. The trade was there already (PF45), hedged with the wrong fund.

**Rule.** Count broken names (ranks 1-2000, news allowed) per industry from 09:45. At the *fourth* one, five minutes later, buy every broken name of that industry in ranks 1-1000 over $10 without news that is still 6% down or more; after
that, each new one five minutes after its own touch, until 15:00. Marketable, $12,500 a name, at most ten per industry. Out in the closing auction. Hedge: XBI or XOP at the names' own 60-session beta (to be built: the engine only holds betas to SPY and the sector fund), one net order.

**Control.** (a) The first three of a session in any industry, same hedge (lone). (b) Same trades with the sector fund. (c) The same rule bought at the touch without counting (is *herd* only *deep*?). **Kill:** under 25 gross with the industry fund, or not better than lone.

**Variants.** Entry when arrivals per 15 minutes have dropped to a third of their peak (B's clock). All industries with four broken names, sector fund.

**Arithmetic.** 40 / 17 (PF45 13.5, +2 for the wider spread of fallers, +1.5 for XBI/XOP). C: 853 names on 191 days, 431 of the 655 later ones drugs, 224 oil; by year of the later ones 9, 10, 95, 241, 270, 30: **a 2014-2016 trade.** Judge by day.
**Data.** Have. **Nearest:** PF45, FT32 (sector down over 3%: 53.3 / 11.2, 202 trades), LD-05 (opposite forecast), FA-04.

## SH-03 Sell the jump by an offer, then at the market

**Story.** A stock rises 8% without news. The tape says what happens next: buyers stop, sellers don't come (net flow -0.1% in minutes 15-30, +0.1 to +0.7% after). The price sinks because nobody holds it up any more. In a balanced tape a resting
offer is filled by ordinary people, not only by the ones who know, so half a spread can be saved without paying it back in selection. *The talk's second half, "behind a fall buyers stream in", is withdrawn (see lesson 2): it was the lock.*

**Rule.** Ranks 1-1000 over $10, first touch of +8% on the last close between 09:45 and 14:30, opened below +4%, no news, borrow under 1%. Skip if the range of the last 15 minutes is under 0.8% (pinned by a bid). 15 minutes after the touch: sell limit
at the last price, one cent above the bid at least. Unfilled after 15 minutes: sell at the market. Out in the closing auction, sector ETF hedge (XBI, XOP as above). Any own story: out at the next minute.

**Control.** The same trade at the market at touch + 15 (what does the offer save?), and the mirror: falls bought by a bid at touch + 15 while the name isn't locked; there the tape still sells, so the bid should be filled too well. **Kill:** gross under 12, or unfilled names earn over 6 more than filled ones.

**Variants.** Only drug and oil names against their funds. Closest partner didn't move.

**Arithmetic.** 15 / 9: PF45's mirror 19.8 / 13.9 (T, t 3.1, 2,120), a later entry and selection cost 3-5. Borrow: our field is empty before 2018 (0 of 2,477 jumps over 1%), so on 2012-2017 the borrow filter does nothing: state gross with that
warning, a quarter are drug developers. C: 2,242 jumps, 374 a year (309, 220, 341, 512, 643, 217). Fat tail: a takeover leak; own items arrive at 50% an hour in the first five minutes after a jump and at 2% after
thirty, which is one more reason to wait fifteen. **Data.** Have. **Nearest:** PF45's mirror (at the market), LD-12 (the lone riser), F-02 (where retail chases, 22.0), LL51 (limit at the last price loses 2).

## SH-04 The scar: the index came back, the tape says who had to sell

**Story.** SPY falls and returns to where it was. Whatever a stock still lacks isn't the market, and no beta is needed to see it. Most of what lags is chance (we counted 71% at a tape of 5%, 59% at 20%). What isn't chance was *sold* while the index
fell: somebody took the market's fall as his exit. He is out, the market's reason is withdrawn.

**Rule.** 10:10-15:00, five-minute marks. SPY fell 0.4% or more from a high within the last 150 minutes and is back to within 15% of that fall. Names in ranks 1-1000, no news, not under Rule 201 (their tape is biased), at least 1.5 units below their price at SPY's high, over 70% of it made
between SPY's high and low (beta taken off in the legs only); own fund (XBI, XOP or sector) back to within a third of its fall. **Weight:** zero at net selling of 5% of the falling leg's volume, one at 20%. Buy one minute after the mark, out in
the closing auction, SPY hedge on the net. First round trip of a day.

**Control.** Same names, same minutes, five sessions earlier, index quiet. Compare *slopes* (bp per point of tape). Second: names behind only because they didn't climb (1,686). **Kill:** slope on round trips not steeper than on quiet days.

**Variants.** Out after 60 minutes. Fast names only (own median lag to SPY in the lower half): if fast laggards pay the same, it is a verdict, not a scar.

**Arithmetic.** 10 / 6.5: coincidences earn what a two-hour reversal earns (about 4), scars perhaps 20. C: 202 round trips; 2,888 names with the tape, 1,891 with the fund back, 315 a year, 34 days a year. Rises that collapse (121 days) can be shown,
not traded. Capacity $50,000. **Data.** Have. **Nearest:** LL64 (3.9 / 15.6), PF57 (4.8 / 8.1), RG-09, MX-03. New: tape as weight, the quiet-day slope.

## SH-05 The two broken ones

**Story.** On one day one name of an industry is down 8% and another is up 8%, both without news. Two people in a hurry, one selling, one buying. Whoever hedges the first with a fund pays 5 bp to throw the second away. Both legs are wild stocks of the
same kind, so neither the industry nor "quality" is left in the pair.

**Rule.** Same industry, ranks 1-1500 over $5, both touches without news between 09:45 and 14:30, *not more than 120 minutes apart*, still beyond 6% both. Five minutes after the later touch: long the faller, short the jumper, equal dollars. Closest
pair first, two a day at most. Out in the closing auction. No fund hedge.

**Control.** The faller against a random member of the industry with the same size and volatility inside 4%. **Kill:** the short leg adds under 5, or the pair's daily variance isn't below that of the two legs against their funds.

**Variants.** 60 minutes (127 pairs). Any distance (285).

**Arithmetic.** 38 / 29: 39.1 and 19.8 (T) are for ranks 1-1000 over $10; ranks 1001-2000 made 23.7 on the long side at 21.1, so about 32 + 16 for ranks 1-1500, less 10 for what the earlier leg has already made. Cost: two wild stocks at 14-15 each,
fund hedge saved. C: 200 pairs within 120 minutes, 33 a year, 183 of all 285 industry-days are drugs. **Data.** Have. **Nearest:** PF27 (opposite sides 6.8, *same* side 7.3 at
three units: pairing adds nothing there, the 8% does).

## SH-06 The echo with a balanced tape

**Story.** Makers price P off S's tape. When S moves they move P, whether S's move means anything or not. If nobody traded P in that direction, P was marked, not sold. Echoing is a trait of the pair: over 60% echoes in one year, 43% in the next; unrelated
names 5% (C, 13,895 pairs).

**Rule.** Pairs with an expected echo over 35% (0.39 x residual correlation + 0.27 x last year's echo share; without six shocks last year 0.66 x correlation). S, ranks 1-1500, moves 2% net of SPY within 60 minutes, no news on either. P, ranks 1-1000,
moved with it by one unit, half of it in S's steepest ten minutes or the ten after; *P's net flow over that hour within 3%*; neither under Rule 201. Fade P at the market against its sector ETF. Out after 90 minutes. 10:40-14:30, one trade per P and day.

**Control.** Same echo, P's tape one-sided with the move (12,669). Pairs with a low expected echo. **Kill:** balanced less one-sided under 4. If the sign is the other way, FA-01 is right (marked moves stay) and the *one-sided* echo is the fade.

**Variants.** S against P at P's usual ratio instead of the ETF (about 10 of cost, two midday stocks in and out: it must earn 5 more). Out in the closing auction (cost 4.5).

**Arithmetic.** 7 / 5.5: a full midday spread at median rank 389 (3.9), hedge 1, half a point for exits in a hurry. C: 20,400 echoes, **4,377 balanced on 1,104 days, 730 a year** (437, 309, 405, 1,242, 1,297, 687), 63% in ranks 1-500, median move of P 1.6%,
as many up as down. 7 is a twentieth of that move, LL77's proportion. Standard error over six years about 2: the only idea here that settles its question by its own number. Capacity $100,000. **Data.** Echoes per pair and year, from our bars
(`echo_b.py`, `echo2_b.py`). **Nearest:** FA-13 (daily correlation, pushed source), PF26 (peers moved too: 2.6), LL57.

## SH-07 Own the industry fund after the fourth broken name

**Story.** If redemptions broke the single names, the fund's own fall contains the same forced sales, and it costs a third to trade. If only the single names come back, the fear was about companies.

**Rule.** At the fourth broken name of an industry (as SH-02), 09:50-14:30: buy XBI or XOP five minutes later, short SPY at its beta. Out at 15:50 at the market (leveraged funds trade with the day's move in the last minutes). One trade per industry and day.

**Control.** The fund down as much with fewer than two broken names. **Kill:** gross under 8, or no better than the control.

**Variants.** The sixth name (167 days). XBI against IBB, XOP against XLE.

**Arithmetic.** 12 / 5.5 (XBI 3-7, XOP about 3, SPY 0.5). C: 260 industry-days, 155 drugs, 105 oil; by year 8, 10, 35, 87, 90, 30. T argues against it: sector funds *followed* their morning (LL67 1.5), FA-15 expects nothing. **Data.** Have.
**Nearest:** LL67, FA-15. New: the broken names as the condition.

## SH-08 Broken against its nearest unbroken

**Story.** The fund that must sell parts with its small wild names and keeps the good ones. Take the other side of the choice, not of the industry. Works where no fund exists: banks, chips, miners, retailers.

**Rule.** SH-02's entries in every industry with four broken names. Short, for each, the member nearest in size and daily sigma that stands between -1 and -4%, no news, equal beta. Out in the closing auction.

**Control.** XBI against IBB and XOP against XLE over the same hours: if they earn 70% of the pair, trade the funds. SH-02 with its fund. **Kill:** no better than SH-02, or variance per day not a third lower.

**Variants.** The three nearest instead of one.

**Arithmetic.** 40 / 22, short leg expected to earn nothing. 142 a year in drugs and oil, more elsewhere. **Data.** Have. **Nearest:** LL13, LL64, PF27. A hedge test for SH-02, not a second edge.

## SH-09 Day two at ten

**Story.** A stock opened 8% down on news and went on falling. On day two shorts may not hit the bid; whoever sells at the bell owns it (margin, the night's fright). Net flow is +1.2% in the first half hour, +2.4 to +3.3 until 11:30, +4.6
in the last half hour (C, names that opened 8% down). That isn't demand: it is barred shorts who wait on the offer and are lifted. A seller who waits doesn't push. The loser is the owner who sold at the open.

**Rule.** Yesterday: opened at -8% or lower with news, closed below its open. Today, ranks 1-1000 over $5, not a new -10% yet: buy at 10:00 at the market, stop at the low so far. Out at 15:50, never overnight: on day three
the shorts are free (M-01: 51.2 the other way). Sector ETF hedge.

**Control.** Yesterday the same with a low between -7 and -9.5%, never locked. **Kill:** gross under 15, or the control pays as much *and* costs less (then it isn't the lock, but still a trade).

**Variants.** 10:30. After results only (T: 33.7, t 2.4). Out in the closing auction.

**Arithmetic.** 20 / 11 (half of a 7.4-7.8 spread in ranks 501-1000 at 10:00 plus faller's surcharge and hedge; TS96's 18.2 included ranks to 2000). T: TS96 22.8, t 3.6, 1,505, another population (3 sigmas down on 3x volume), with the same stop at the low. **Against it (T):** NE68's shorts earn 70.0 to the first close and 89.6 to the second, so night plus day two still cost these names about 20; ten o'clock must be the turn, or there is no trade. C: 1,026 events, 171 a year, 707 opened under
-10%. **Data.** Have. **Nearest:** TS96, OF-02 (chooses by flow), FL67 (never run).

## SH-10 The second morning of a jump

**Story.** A stock rose 8% in yesterday's session; last night it was on every list of winners; this morning it opens higher again without a new word. The evening reader pays. After half an hour one sees whether anybody sells to him.

**Rule.** Yesterday close over open by 8% on 3x volume. Today gap over 2%, no item since the last close, ranks 1-1500 over $5, borrow under 1%. Short at 10:00 at the market, out in the closing auction, sector ETF hedge.

**Control.** Same gap, no news, no jump yesterday (EV21's kind). Same with a fresh item. **Kill:** no better than the gap without the jump, or under 20.

**Variants.** Sold in the opening auction, limit at yesterday's close plus 1% (cost 5). Gap over 3% (the tested cell).

**Arithmetic.** 30 / 13: half of the row we found it in (T: FL71's uncrowded control 65.0 / 18.9, t 2.5, 414, *a short*, one cell of ten). C: 468 without an item, before the volume condition, 78 a year. **Data.** Have. **Nearest:** FL71, EV21 (23.6 / 4.8), TS40.

## SH-11 Holes with addresses

**Story.** In some books the price falls through for a minute and is back: a market order meets nobody. That's a trait: the 40 names of a size group with the most holes in one half year (8% of the group) have 21-28% of the next half year's (C).

**Rule.** Each morning the 40 names in ranks 1-1000 with the most minutes (at least three) whose low was 1.5% under both neighbours, 60 sessions. 09:45-15:25: a bid 1.5% under the price of five minutes ago, moved with beta x sector, renewed each minute. Cancelled at
own news and while SPY moves over 3 units in five minutes. One fill per name and day. Out 30 minutes later at the market.

**Control.** The same bid in 40 names of equal volatility without holes. **Kill:** gross under 12, or no better than the control.

**Variants.** 2.5% down. Out after 10 minutes.

**Arithmetic.** 20 / 5 (half a spread out, 1 for impact). C: 40-110 holes per half year in ranks 1-1000 for 40 names per group; false fills not counted. Buying power for 40 bids is about $1M at $25,000: half the ticket. **Data.** Have. **Nearest:** W-10 (27.1 / 4.1), LL77 (8.2 / 2.4 at 3.5
sigma), TS12.

## SH-12 The shock that left the bonds asleep

**Story.** News that moves the whole market moves Treasuries. When SPY jumps and TLT doesn't, it was an order.

**Rule.** SPY's five-minute return over 4 units (median absolute move of that bucket, 20 sessions, over 0.6745), 09:45-15:00, no release scheduled within ten minutes; TLT under 1 unit in the same bucket. Fade SPY one minute later, out after 60 minutes.

**Control.** TLT over 2 units the other way (571 cases): must not come back. **Kill:** asleep less awake under 3.

**Variants.** GLD asleep too (377). Falls only.

**Arithmetic.** 3 / 0.8. C: 682 of 1,898 shocks, 114 a year. T: TS11 3.3 on falls (t 1.4) with both kinds mixed. **Data.** Have. **Nearest:** TS11, MX-09, MX-06. Any desk has this; it costs half a point to know.

## SH-13 The first free hour (an exit rule for M-01)

**Story.** On day three shorts may hit the bid again. They do it at once: net flow of locked names -2.0% in the first hour against -1.0% for names that weren't locked, half that difference over the whole day (C, se 0.3).

**Rule.** M-01's short, sold in the opening auction, covered at 10:45 at the market instead of the close.

**Control.** Names that stopped at -8 to -10%, same hours. **Kill:** less than half of M-01's gain is made by 10:45.

**Variants.** The turn: buy at 10:45 what is then 1% or more under its open, day two between -3 and +3%, out in the closing auction. By our own rule (a finite order that everybody can date pays nothing) we expect zero.

**Arithmetic.** An extra 1% of flow isn't a price. No new gross; leaving costs 4-7 more than the auction in ranks 500-1500, so it only pays by its variance and the freed capital. 600 a year. **Data.** Have. **Nearest:** M-01 (51.2 / 5.6).

## Rejected, one line each

- **The refuted neighbour** (S comes back, P doesn't): 80% of the 722 events are coincidences; true followers return together with S.
- **Scars left by sector funds:** 2,566 round trips leave fewer names behind than quiet days do.
- **The shorts' queue** (day-two flow as a meter for day three): high fifths are sold *least* on day three (-0.3 against -1.9).
- **The substitute short** (barred in S, sells its twin): twin's flow -0.02 and -0.05, se 0.15.
- **The magnet** (FL66): 12 minutes from -9 to -10%, 11 from -8 to -9%, same volume. No race.
- **Next in line** (short the industry's unbroken): parent LL13 earns 1.6-2.8; the limit at -8% caps the gain and leaves the loss.
- **Join or fade the quant unwind** (LL71 turned round): seven mornings in six years.
- **Heavy jumps go on:** misread row; the 65.0 is a short on the second morning (SH-10). The same row is misread in the fades talk (B5).
- **Every clock for the bottom:** an hour's wait leaves 43% of the gain and the whole cost.
- **The innocent of another industry's crash:** flow excess against names equally down that day 0.036, se 0.018.
- **Broken names sold by leveraged funds at the end:** no trace (+0.8% and +3.8% net flow in the last half hour, though half of these names are locked and marked too high; unbroken members of the same industries -0.8% and 0.0%).
- **The lock pushes shorts into the fund:** XBI's flow unchanged. **The exchange would have called:** silence doesn't sort. **The bill is smaller than the fall:** 29 events.
- **Companies sell shares into the jump:** 2.0% against 0.8% on any day, worth 10 bp at most. **The lone follower:** chance alone yields more.
- **Limit-up/limit-down proper:** about 20 true pauses without an item in six years; **greedy reopening after news:** NW-04. **Goes on once explained:** NW-05, TR-02.
- **Late falls bought at the close, the depth ladder, the second fall in a week, the heavy member:** on any desk's list or tested (LL14 1.8).

*Disclosure.* One of A's scripts (the magnet) also printed how often names went on from -10% to -11%, a price after the trigger, 2012-2017. It was removed and is used nowhere. One of B's (`crowd_b.py`) counted
how many names still broke after a crowd trigger, which is also a price after a trigger; it carries no trade. No number from 2018 on was seen.
