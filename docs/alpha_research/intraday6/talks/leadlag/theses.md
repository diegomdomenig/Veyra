# Lead-lag: companies that react to each other within the day

*Round 6, pair "leadlag" (A and B), 2026-12-22. The argument is in `conversation.md`. Nothing here has been back-tested.*

**How to read the numbers.** (M) = measured return of an older rule on 2012-2017 (`results_2012_2017.tsv`). (C) = a count made in this talk. (G) = a guess.
**Limit of the counts:** some of them do read prices after an *event*: finding 1 follows leaders and peers for an hour after the jump, the in-session reports are read at +15 and +30 minutes,
and the "verdict that fell through" runs from the open to noon. We called the end of that window the trigger. The brief allows counts without returns after the event, so this is at its edge, and the judges
should know that finding 1 is a look at 2013-2014 returns and not a pure count. No return after the entry of any rule LD-01 to LD-13 was computed. Every "expected gross" of a new rule is (G), even where it leans on an (M).

## What the talk found

1. **Shocks during the session have no average lag (C).** When a large stock jumps 5 deviations without news, its text peers have gone 16% as far at minute zero and
   16% an hour later (2013-2014, held jumps; with news 7% and 8%). That is why LL1 earns 0.0 (M). Every trade that looks for "the one that
   hasn't followed" after a nameless shock starts from zero: the last member to move, groups without a leader, chains solved backwards, the jury in session.
2. **After reports there may be a debt, and what is due differs by pair.** At 09:45 the source has moved 3.8 deviations and its peers 3.5% of that (C). LL32 with a response learned
   per pair makes 11.2; without its in-session shocks (4.9) the other 4,306 trades, reports at 09:45, made about 19 at a cost of 13.8 (subtraction of two M). A fixed response makes 7.8 (LL23, M).
3. **Some stocks are explained by their neighbours, others are not (C).** SPY, sector fund and five peers explain 0.61 of the half-hour variance in the top fifth and 0.13 in the bottom
   fifth of ranks 1-1200. It persists (rank correlation 0.85 half-year on half-year) and is not only size (-0.40 with rank). Departures of well-explained names carry about half as much
   visible news inside each size band: 7.9% against 20.1% (ranks 1-200), 3.8 / 8.9 (200-500), 2.2 / 4.5 (500-1200); about half of that gap is their lower news rate.

**One bet, not six.** LD-01, 02, 06, 07, 09 and variant (b) of LD-04 rest wholly or partly on finding 3: *a departure of a well-explained stock is a push*. **Against it (M):** LL51 earns 3.4 in ranks 1-1000 and
4.7 in all 2,000, although explained share falls with rank. So the first test is not a trade but one table: fraction of the departure given back, by fifth of explained share, inside ranks 1-300 and 301-1200.
Needed: top fifth at least 1.5 times the bottom fifth in both bands. If not, only "trade where the spread is small" remains, which is LD-08.

## Shared definitions

- **Neighbours:** of the 20 closest text peers (`tnic3`, as known), the five with the highest correlation of 30-minute returns over the last 60 sessions. Never two classes of one company, never a party to a pending deal.
- **Explained return:** contemporaneous betas of the stock's 30-minute returns (10:00-15:30) on SPY, its sector fund and the five neighbours, last 60 sessions, small fixed ridge, renewed on the first session of a month. *These are betas, not a forecast.*
- **Explained share:** 1 - variance of the residual / variance of the return, same window. Fifths among ranks 1-1200. "Well explained" = top fifth (200-280 names).
- **Own deviation:** standard deviation of that 30-minute residual, scaled by the square root of time.
- **Own daily deviation:** `sig_id`, the deviation of the open-to-close return. **Own overnight deviation:** the deviation of the unexplained gap on days without own news, last 60 sessions.
- **Own news:** a story or 8-K since the previous close (lists don't count).
- **Learned slope** of source i for peer j: over the last 1,250 sessions, days with source |z| of 3 or more, at least 6: mean of (peer's residual x sign of the source) / mean |source's residual|; shrunk to the source's mean slope over all peers with the weight of 6 events. Slopes under zero are set to zero (LL32: negative signs lost 10.6 to the next close, M).
- **Debt** = learned slope x source's residual move since the previous close - peer's own.
- Sector cap: at most a third of a book's open positions from one sector fund. 2012, 2013 and 2017 are always reported apart from 2014-2016 (oil, biotech).
- $25,000 a trade; hedge = the net of the book per sector fund, every 5 minutes.

---

## LD-01 · Resting orders in stocks that their neighbours explain

- **Story:** an impatient order pushes one stock away from everything that normally moves with it. Where neighbours explain 60% of the movement there is little left for private news, so the push is probably just a push. The impatient trader pays; we wait at a distance and he comes to us. It lasts because the prize per name is small and one must quote 250 names from seven others; fast market makers earn the first few basis points, not the third deviation.
- **Rule:** well-explained names, 10:30-15:00. Fair value = own volume-weighted price of the last 60 minutes x explained return since that average. Buy limit 3 own deviations (60 minutes) below, sell limit above, at least 45 bp away, repriced every 5 minutes. No order with own news since the last close; none for 30 minutes after a SPY bar over 4 deviations; none in a sector for 30 minutes once 3 of its names have filled the same way within 15 minutes. Exit by limit at fair value, else closing auction. Once a name a day; at most 40 open.
- **Control:** the same rule in the bottom fifth, matched by rank band. **Kill:** returned fraction of the top fifth under 1.5 times the bottom fifth in either band; or net under 4 bp; or no better than LL77's own anchor (sector fund) in the same names.
- **Variants:** (a) 2.5 deviations; (b) anchor = sector fund only (what do five neighbours add?); (c) no 45 bp floor.
- **Arithmetic:** LL77 at 3.5 deviations, ranks 201-1000: 8.2 at 2.4 (M, t 4.5); at 2.5 deviations 3.8, in ranks 1-200 7.1 at 2.2 (M). LL77 measures against the last 30 minutes' average, this rule against 60. Departures over 3 deviations: 11,244 in three half-years, median 68 bp (C). Expected 9 (G: 13% of 68) at 2.4; about 3,000 fills a year (G); capacity $25-50,000 a fill.
- **Data:** have.
- **Nearest:** LL77 (sector anchor, all names; "without the sector" earned the same, 3.5 against 3.8). New: the choice of stock by explained share, neighbours as the anchor.

## LD-02 · The unexplained gap of a well-explained stock

- **Story:** a market-on-open order hits a thin opening auction overnight without a headline. If fund and neighbours open elsewhere, the gap is the price of haste. LL58 found it in 134 cases a year; a better anchor finds eight times as many at half the cost.
- **Rule:** well-explained names, opening print within 3 minutes of the bell, the sector fund and at least four of the five neighbours have printed too (the missing one takes the fund's gap), no own news by 09:35, not ex-dividend, no split. Gap less explained gap beyond 2.5 own overnight deviations. Marketable at 09:36 against the gap, only if at least three quarters of it still stands. Exit when half has come back (limit), else 10:30. At most 15 a day by size of the gap in deviations.
- **Control:** the same gaps with own news (LL58: -15.0, t -5.4, M). **Kill:** under 7 gross; or all of it gone before 09:36; or gaps with a neighbour in the news carry the result.
- **Variants:** (a) no neighbour with news (64% have one, C); (b) opening auction at least 1.5 times normal; (c) held to the closing auction.
- **Arithmetic:** LL58 52.5 to 10:30 at 13.1 (M, 806 trades, gaps several times larger). Here 3,341 gaps in six half-years, median 105 bp, rank 380 (C). Expected 12 (G: a ninth of the gap) at 7 (half of 7-9 at 09:36, half of about 5 at 10:30, hedge 1; one unit less where the limit at half the gap fills); about 1,000 a year. LL58 had 44.5 of its 52.5 by 10:00, so a later entry is pointless.
- **Data:** have.
- **Nearest:** LL58, FL29, TS26. Different: anchor and choice of stock, therefore frequency and cost.

## LD-03 · The noon account: who still owes something for this morning's report

- **Story:** a report must be translated into what it means for another company. A person does that, then works an order through the day. How much is due differs by pair and can be read from the pair's past. The seller to us is whoever trades the peer today without having read the neighbour's report. Too small per name for a fund, too slow for a fast trader.
- **Rule:** sources: results since the last close with a residual move of 2 daily deviations at 12:00; ratings changes and guidance outside results known by 11:45 with a move of 1 deviation. Peers: ten closest text peers, ranks 1-1200, no own news, no report of their own since the last close. Sum the debts over sources. Trade when |debt| is at least 3 half-spreads and the peer is **flat** (own residual within a quarter deviation). Marketable at 12:00, closing auction. Rank by debt / half-spread, at most 20 a day.
- **Control:** peers that went the wrong way by over half a deviation; same rule with one fixed slope. **Kill:** learned slope not better than the fixed one by 4 bp; or net under 3.
- **Variants:** (a) at 10:30; (b) negative debt: peers that did over twice their due without news, faded; (c) only sources that opened quietly (under 0.5) and passed 1.5 deviations between 10:00 and 12:00.
- **Arithmetic:** parent about 19 at 13.8 at 09:45 (from M). What LL23's own numbers leave at noon is at most 62% (7.8, 5.9, 4.8, M; the sources are chosen anew at each hour, so this is an upper bound). Those 19 were earned at a cost that belongs to rank 1200 or so; ranks 1-1200 will show less than the parent. Expected 9 (G) at 6; about 700 a year (LL32's own frequency; before the slope condition 8,977 flat pairs of pre-bell reporters in six years, C). Report gain divided by debt in three classes of debt: if it doesn't rise with the debt, the slope measures nothing. Variant (c): its peers have already paid 7.7% (C), so expect 2-4.
- **Data:** have.
- **Nearest:** LL32, LL23, PF57. New: learned slope at a cheap hour, "flat, not behind", unit of the half-spread.

## LD-04 · The order that waits on the side of the debt

- **Story:** LD-01 and LD-03 are independent reasons. A peer that owes a rise and is pushed down by somebody's order is wrong twice. The seller has read neither the neighbour's report nor the neighbours' prices.
- **Rule:** names with a positive debt by LD-03 (10:30-15:00, renewed every 30 minutes, at least 2 half-spreads, any of ranks 1-1200): rest a buy at 1.5 own deviations below fair value, at least 20 bp; no sell order. Mirror for negative debt. Cancel when the source has given back half its move. Exit by limit at fair value plus half the debt, else closing auction.
- **Control:** orders on the wrong side of the debt. **Kill:** right side less than 6 bp better than wrong side.
- **Variants:** (a) 2.5 deviations; (b) well-explained names only.
- **Arithmetic:** LL77 at 2 deviations 2.0 (M) plus the debt of LD-03, about 10: expected 12 (G) at 2.6; 250-300 fills a year (G). The wrong-side result is also a **veto for LD-01**.
- **Data:** have.
- **Nearest:** LL77, LL23; no idea on the list combines a resting order with a neighbour's news.

## LD-05 · The lone faller, with the headline as the stop

- **Story:** falls that begin in the session without news come back (PF45 39.1, M). But 42% of them are the visible end of a group's fall (C). What should come back is the lonely one: a single holder who must sell. When a headline appears after all, the story is refuted and we leave.
- **Rule:** ranks 1-1000, 10:00-15:00: first time down (net of beta x SPY) at least 3 own daily deviations and 5% since the open, no own news, not opened beyond 3%; median of ten text peers down less than a quarter as far. Buy at once (marketable limit at the offer). Exit closing auction; at the market one minute after any story or 8-K of its own. At most 5 a day.
- **Control:** fallers whose peers fell with them. **Kill:** lone under 1.3 times herd; or 2012, 2013 and 2017 together under cost.
- **Variants:** (a) out after 60 minutes (TS60: 41.5 of 72.7 came in the first hour, M); (b) without the headline stop; (c) ranks 1-1500.
- **Arithmetic:** this trigger gives 1,349 lone falls in six years in ranks 1-1500, evenly spread (161 to 294 a year), 695 of them in ranks 1-1000 with a median rank of 625 (C). The fixed 8% of PF45 gave 1,284 with a median rank of 1297 and half of its falls in 2015-2016. After lone falls of 8% a story or 8-K follows within 20 minutes in 4.0%, by the bell in 14% (C). PF26, peers flat 11.0, peers moving 2.6 (M). PF45 at 6% 20.0 at 12.6; at 8% in ranks 1-500 40.2 at 11.0 (M). Expected 28 (G) at 11.5; about 115 a year, 225 with variant (c). A satellite.
- **Data:** have.
- **Nearest:** PF45, TS60, FT32, PF26 (only 5.5% of the 8% events are the same, C). New: lone against herd, and the headline as an exit.

## LD-06 · The loud leg, cut by level and by explained share

- **Story:** look-alikes part because one of them is traded in size. The best-behaved intraday effect we have. Two reasons compete for why it beats every residual fade: the gap has built over days, or only well-explained names have twins at all.
- **Rule:** LK64's pairs (tested and text pairs, ranks 1-1000), 11:00-14:30, change since yesterday's close beyond 2 daily deviations of the spread, no news on either, neither leg due to report tonight or before tomorrow's open. Only the leg with the higher relative volume, against its move. Exit by limit when half the gap has closed, else closing auction. Report four cells: level beyond / under 1.5 deviations x explained share above / below the median.
- **Control:** the quiet leg alone. **Kill:** no cell with 12 or more gross on at least 150 trades a year.
- **Variants:** (a) enter when the leg's volume has been normal for 15 minutes and its spread no longer widens; (b) entry at rest 1 deviation further out; (c) both legs held to the third close, flat before any report of either leg: LL57 10.3 at the same close, 20.7 after three sessions, at the same cost of 5.8 (M). The label "business pair" (repairs, below) is reported as a cut.
- **Arithmetic:** LK64 loud leg 13.4 at 7.8 (M, t 6.3, 4,119 trades); 3 deviations 17.5. Expected 15 (G) in the best cell at 7; about 350 a year.
- **Data:** have.
- **Nearest:** LK64, LL57, PF27 (without the level 6.8, M; the difference from 9.5 in liquid names isn't significant). A repair and a diagnosis.

## LD-07 · A heavy breakout is a push in one stock and news in another

- **Story:** a break of the ten-session range on heavy volume triggers stops and breakout buyers. In a well-explained stock nothing else is behind it. In a poorly explained one it is two to three times as often news. PF33 fades both alike.
- **Rule:** PF33's event: a 5-minute bar over 3 *median absolute* moves (2 standard deviations) on 3 times its volume makes a new ten-session high or low, no own news, 10:00-15:00, PF33's list (ranks 1-600, $20-300). **Fade** 5 minutes later in the top two fifths of explained share; no trade in the others (fifths of explained share are taken within this list). Closing auction.
- **Control:** the same fade in the bottom two fifths. **Kill:** difference under 5 bp.
- **Variants:** (a) *follow* in the bottom fifth; (b) entry at rest at the bar's extreme for 15 minutes; (c) neighbours stood still during the bar.
- **Arithmetic:** PF33 8.4 at 7.3 (M, t 8.3, 21,107). If it mixes 11 and 5: expected 11 (G) at 6.5; about 1,400 a year (two fifths of 3,500).
- **Data:** have.
- **Nearest:** PF33, LL53, PF46. New: a stock's nature chooses the trade.

## LD-08 · True but too small: old fades where the spread is half

- **Story:** PF23, LK65 and LL51 are among the surest effects we have and lose to the spread. In well-explained names of ranks 1-1200 the median half-spread is 1.7 bp against 2.5-3.3 in the others (C). Against PF23's own list (ranks 1-600, $20-300), which is cheap already, little is gained by the choice of names; there the saving is the limit at entry. The gain is in ranks 601-1200, where the score is worth more (6.0, t 10.2) and dies of 8.4 of cost (M). This needs no belief in explained share as a cause, only that the gross doesn't fall as much as the cost.
- **Rule:** PF23's five-part score at 13:00, well-explained names of ranks 1-1200 over $20, reported apart for 1-600 and 601-1200, no own news, beyond 2 deviations, against the score. Limit at the mid price for 10 minutes, then marketable. Exit by limit at fair value (LD-01's), else closing auction.
- **Control:** same rule and band, the names outside the top fifth. **Kill:** gross under 5, or net not positive in 5 of 6 years, or unfilled limits hold the gain (compare variant b).
- **Variants:** (a) LK65's four yardsticks; (b) marketable at once; (c) no hedge, to the next opening auction (PF23: 6.8 at 4.5, M).
- **Arithmetic:** PF23 beyond 2.5 deviations 5.6 at 6.3, no hedge 3.7 at 4.4 (M). Expected 5.5 (G) at 4.2; about 2,000 a year.
- **Data:** have.
- **Nearest:** PF23, LK65, LL51. A rescue by choice of stock and of order.

## LD-09 · The closing auction, priced by five neighbours

- **Story:** on index and expiry closes one stock has forced volume and its neighbours don't. The usual resting order hangs on the stock's own last price, so it also catches moves that are right. Hang it on the neighbours instead.
- **Rule:** closes with forced volume (quarterly expiry, Russell, MSCI, S&P quarterly review; or CF38's expected auction volume over 1.5 times normal). Well-explained names. Just before the cut-off: limit-on-close to buy 1.5 usual print gaps below fair value (own price at 15:15 x explained return since), and to sell above. Next opening auction.
- **Control:** the same names with the limit around their own last price; plain days. **Kill:** not 2 bp better than the own-price limit.
- **Variants:** (a) 2.5 gaps; (b) next close.
- **Arithmetic:** CF38 Russell and expiry 9.2 at 3.4 (M, t 8.6), FL12 event days 9.7 at 3.7. Expected 11 (G) at 3.5; about 500 fills a year (G) on some 25 days, so few independent observations.
- **Data:** have.
- **Nearest:** CF38, FL12, PF4, PF25.

## LD-10 · Pair slopes at the first print

- **Story:** as LD-03, but where evening reports are paid: 12.5 of 14.8 is over by 10:30 (LL25, M). Mainly **the control LD-03 needs**: if the auction pays 25 and noon 5, trade the auction.
- **Rule:** at 09:25: sources with results or guidance since the last close; move from pre-market prices; debt by LD-03 less the peer's own pre-market move; at least 3 half-spreads. Opening auction, out in the closing auction; 20 a day by debt / own deviation.
- **Control:** one slope per source (LK41 14.3, M); one fixed beta (LL25 14.8). **Kill:** not 5 bp better than LK41 on the same events.
- **Variants:** (a) out at 10:30; (b) only pairs with 10 or more past events.
- **Arithmetic:** expected 22 (G) at 4.5; about 1,500 a year (G). Overlaps LK48 (24.9, M).
- **Data:** have.
- **Nearest:** LK41, LK48, L-02 (clusters that pass news on). New: the slope of the pair.

## LD-11 · Guidance in the middle of the day, traded in the neighbours

- **Story:** guidance outside the results season arrives while everybody is busy with something else. The peers have the same small share as after morning reports (5.4% after 15 minutes, 5.8% after 30, C): news that needs a translator, in the cheap hours.
- **Rule:** guidance outside results, 10:00-15:00, source over 1 daily deviation within 5 minutes of our timestamp; ten text peers, ranks 1-1200, flat within 0.15 deviations, no own news, learned slope of at least 0.05. Marketable 5 minutes after the event, closing auction.
- **Control:** names of the same sector and size without a link. **Kill:** under 6 gross; or most sources had moved before our timestamp.
- **Variants:** (a) hold to the next close (LK20 in session from the closing auction 18.8, t 1.9, M); (b) with ratings changes and results in session.
- **Arithmetic:** 1,387 sources and 2,667 flat peers in six years, nearly all from 2014 on (C). Expected 8 (G) at 6.5; about 450 a year. Doubt: the share doesn't grow from +15 to +30 minutes.
- **Data:** have.
- **Nearest:** LL24, LL34 (never run), LK20 (overnight).

## LD-12 · The lone riser, sold

- **Story:** the mirror of LD-05. A stock that runs up without a headline while its neighbours stand still has met one impatient buyer or a crowd.
- **Rule:** as LD-05 for rises of 3 own daily deviations and 5%; short where shares can be borrowed; bought back in the closing auction; at the market on any own headline.
- **Control:** risers whose peers rose too. **Kill:** under 1.3 times the control, or net under 5.
- **Variants:** (a) retail share of the volume above its median; (b) out after 60 minutes.
- **Arithmetic:** PF45's mirror 19.8 at 13.9 (M, t 3.1, 2,120). The trigger gives 1,553 lone rises in six years, 761 in ranks 1-1000 (C). Expected 20 (G) at 12.5; about 125 a year in ranks 1-1000. Loss on one trade is unlimited: half size.
- **Data:** have; borrow is only approximated before 2018.
- **Nearest:** PF45 mirror, PF26, TS39.

## LD-13 · The leg that usually pays the correction

- **Story:** in many pairs one stock sets the price and the other comes back to it. Volume says who is loud today, history says who gives way.
- **Rule:** first line of the test, before any trade: over 120 sessions, for each pair gap of 1.5 deviations on 30-minute steps, the share closed by each leg within the day. It must persist quarter on quarter (rank correlation 0.3 or more) and correlate under 0.5 with the difference in rank. Then: LD-06's events, only the leg with a corrector share over 0.6, towards the other leg, whichever moved. Closing auction.
- **Control:** the other leg. **Kill:** either condition above; or no gain over "the louder leg".
- **Variants:** (a) only when corrector and loud leg are the same stock.
- **Arithmetic:** both legs 10.5, loud leg 13.4 (M). Expected 13 (G) at 7; about 500 a year.
- **Data:** have.
- **Nearest:** LL10 (graph of 5-minute returns, not conditional on a gap), LK64.

---

## Order of testing

1. The table of finding 3 (fraction given back by explained share, inside two rank bands). It decides LD-01, 02, 07, 09 and a cell of LD-06.
2. LD-03 against its fixed slope and LD-10 on the same events (is there a learned debt, and is it still open at noon?). It decides LD-04 and LD-11.
3. LD-05, LD-12, LD-08, LD-06, LD-13 depend on neither.

Enter **and** leave inside the session, at least when the limit fills: LD-01, 02, 04, 06, 08, and variants of 05 and 12. Enter inside, leave in the closing auction: LD-03, 05, 07, 11, 12, 13. Auction to auction: LD-09, 10.
Nobody has seen a return for any rule on this page. The counts of explained share use betas from one half-year and events from the next.

## Repairs and labels (free, for trades that already exist)

- **Flat, not opposite.** At noon 41% of the busiest "laggards" had gone more than half a deviation the wrong way (C). LL23, LL32 and PF57 count them as behind. Require an own move within a quarter deviation.
- **No pair through a report** of either leg.
- **Hedge with five neighbours** where the 30-minute correlation with the best one is over 0.7: residual spread 17.9 bp against 27.3 with the sector fund. Under 0.5 nothing is gained (C).
- **Business pairs:** did the twin follow the partner's last two reports? Known months ahead.
- **The headline as a stop** for every trade that was entered because there was no news.

## Rejected, with the reason

- *Opposite-phase flow of twins as the trace of a pair trade:* no more frequent than in random pairs (21.0 against 21.2 per 10,000 pair-days).
- *The shock that stood; the jury in session; groups without a leader; asking the graph why; finding the common neighbour; last member to move:* the peers' share is complete at minute zero.
- *The busy laggard:* busy laggards are stocks falling on their own account; no absorption in the flow.
- *The deadline (peers that report tonight):* 344 pairs in six years.
- *Two agreeing sources at noon:* 413 of 15,853 pairs.
- *The verdict that fell through:* linked peers keep such gaps less often than strangers (52.8% against 57.1%).
- *The stand-in while the source is shut:* the footprint was 24 August 2015 and 24 June 2016; net of the day it has the wrong sign. Halts: 269 in six years.
- *Pairs taken off before a report:* no extra volume in the twin when the gap is wide.
- *The calm end of a falling herd:* moves shared by the peers come back only 2.6 (PF26's control).
- *Joining a pair that has begun to close:* a stretched pair closes by 3.5 a day; three times that would be needed.
- *The odd one of three:* LL43 and LK65 in other words (3.8 and 5.0).
- *The night's half of the split:* replaced by LD-02 and the cells of LD-06.
- *Displaced shorts after Rule 201:* holders may still sell; no clean control.
- *Customer shocks starting in the session; rivals with the opposite sign:* too few links; negative signs lost 10.6.
- *The report that takes from its neighbours (LK49 reversed):* 24.8 in three sessions at t 2.2, but its fund-only control moved 10.7 the same way.
- *Still apart at 15:45, auction to the next open:* no-news residuals earn 0.9-1.3 that way (LL59, M), PF27 gained 1.0 overnight; the choice of stocks would have to multiply that by four. The part of the idea that is measured (hold longer than one close) is variant (c) of LD-06.
- *Late verdict as a trade of its own:* kept as variant (c) of LD-03.
- *The dollar clock at 14:30:* about 3 bp left against 4 of cost.
