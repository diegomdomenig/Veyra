# Regimes: when to trade, and which kind of order (prefix RG)

*Round 6, pair A and B, 2026-12-22. 2012-2017 only; no back-test. Looks at the trade store are listed at the end. Counts are ours and stop at the decision, except where a line says otherwise.*

## What the talk found

1. **A state changes the size of a reversal, never its sign.** Following a stock's own move loses on every kind of day (LL78: -2.4 on all days, -3.6 on the "stock-picker" days that should have favoured it).
2. **The state costs nothing.** The same stock's quoted spread at midday with VIX over 18 is 1.00-1.05 times that with VIX under 14 (72 sample sessions). PF31: gain 5.9 against 2.6, cost 5.3 against 5.4.
3. **After an index move the fade is paid double for the same goods.** At 13:00 the tails are 3% deeper than usual (241 bp against 233), no more often pushed by flow (65% against 66%), beta doesn't explain them (correlation 0.00), and only 8% are laggards that stood still.
4. **But resting orders are paid *less*.** Limit-on-close fills earn 6.3 when SPY is where it opened and 1.4-1.9 when it is a day's deviation away, up or down.
   **The law of this file: in a moved market, choose; in a calm market, wait.** A book that chooses by rank carries only relative risk. A resting order is picked by the market: when the index travels, it collects the index.
   *Caution:* the two halves were seen in different books (13:00, ranks 1-600; closing auction, ranks 1-2000). Within ranks 1-500 the resting half is weaker: about 4.1 calm, 1.7 moved.
5. **States that renew themselves can be tested, VIX levels can't.** VIX over 20: 144 sessions, 18 episodes, 3 sessions in 2013. SPY beyond 1.5 units at 13:00: 190 sessions, 80 episodes, 27-38 every year.
6. **Votes count by cause.** Four rulers of one gap are one reason (LK65: 5.0 against 4.6). Retail's side at 13:00, the stock's night habit and "is it healing" have correlations of 0.00-0.05.
7. **Ask for the footprint before the return.** It killed four of our favourites in the talk (see *Rejected*).

## Definitions used by every idea

- **Unit** of a move from minute a to b: `D.vol(a, b)`, for residuals `resid=True`. Minutes count from 09:30 (13:00 = 210). **Residual** `r`: move since the open less beta x sector fund (PF23's parts as in `f200_reversal_score.py`).
- **S13** = |SPY from 10:00 to 13:00| over `D.vol(30, 210)`. **Moved:** S13 > 1.5 (PF6's "market" state). **Quiet tape:** no 5-minute move of SPY over 3 units in the 30 minutes before the decision.
- **M** = SPY since the open over its *daily* deviation `D.pre["sigma"]` (the store's `mkt`). Bands: *still* |M| <= 0.3, *middle*, *away* |M| > 1. Before 15:00 divide by `D.vol(0, t)` instead and call it **M(t)**, same bands.
- **Cheap list:** ranks 1-600, previous close $20-300 (`_r4score.cheap`). **No news:** no story or 8-K since the previous close. No early closes. $25,000 a ticket.
- **At the market:** two-minute VWAP from the minute after the decision. All results also by year, by side, with sessions as the unit of error, and without the ten best sessions.
- **[seen]** marks a number that was known before the rule was written. It is no evidence for the rule; 2018-2021 must repeat it.

---

### RG-01 · Rest only when the index stands still
- **Story:** A limit fixed at 15:40 is reached for one of two reasons: somebody must sell this stock, or the whole market travels through it. The first seller pays us overnight, the second doesn't. The state of the index tells who sent the fill. It lasts because auction liquidity is supplied by machines that quote every day, and because the gain per fill is a few bp.
- **Rule:** CF38's everyday arm (`f218_expected.loc`, expected auction under 1.1 of normal): at 15:40, ranks 1-2000, no news since 15:00, a buy 1.5 normal print gaps under the 15:40 price and a sell above it, limit-on-close. **Only if |M| <= 0.3 at 15:40.** Out market-on-open. Hedge: SPY in ranks 1-1000, IWM beyond, on the net of fills, from the close.
- **Control:** (1) the same orders in the two other bands; (2) a book that *chooses* at the same clock for the same nights (CF34, market-on-close) by the same bands. If (2) shows the same hill, calm nights are simply kinder and the story is wrong, though the filter stays useful.
- **Kill:** on 2018-2021 the three bands are not in order, or *still* under 4.5 gross.
- **Variants:** main; |M| <= 1; without hedge, sides apart (FL20: funds rise by 10.1 after weak, sold last hours, so on falling days the hedge itself may be what lost money).
- **Evidence:** by M, average of both sides: 1.9 / 3.4 / **6.3** / 3.5 / 1.4 [seen]. Every calm year positive (|M| <= 1: 3.3 to 6.9), moved years -12.4 to 3.0 [seen]. The balanced average falls too, so lopsided fills alone don't explain it. By side at M under -1: buys -6.2, sells 9.9 [seen]; that difference is hedge and index, **not** an idea.
- **Arithmetic:** 5 gross (6.4 seen, shrunk) against 3.65. 64,000 fills in six years, 10,700 a year. Capacity: auctions, wide. **Data:** have.
- **Nearest:** CF38, TS88, FL12: none asks what the index did.

### RG-02 · Moved, but not jumping: fades chosen by rank, held to the next open
- **Story:** When the index has travelled, those who carry inventories in single stocks have used up their risk limits on the market; the same stretch, with the same flow, pays about twice. The losers are the impatient sellers and buyers of single stocks on such a day. While the index still *jumps* the taker is run over (LL77: fills added by dropping its cancels earn 0.9 against 3.8), so the tape must have calmed.
- **Rule:** 13:00, moved and quiet tape: PF23 (five parts, cheap list, no news, top and bottom 5%), against the score, at the market. As many buys as sells, **no hedge.** Out market-on-open.
- **Control:** (1) moved with a jump in the last 30 minutes (52 of the 190 sessions): must pay under 4 to the close; (2) ordinary days matched by weekday (57 of the 190 are Thursdays); (3) gain per bp of depth. **Kill:** (1) pays as much as the main rule to the close, or main under 7 to the next open.
- **Variants:** main; out in the closing auction; the state read at 11:30 and entered then (more sessions, less stable: only 61 of 170 states that are on at 10:30 are still on at 13:00).
- **Arithmetic:** 8-9 to the next open (11.7 [seen], 6.5 to the close [seen], best of about twelve states, so shrunk) against 4.4. 138 sessions, about 870 trades a year on 23 days. **Honest:** few independent days. Error near 2.2 to the next open and 1.2 to the close; for the jump split about 2.3 to the close, so judge that split *to the close*, where a gap of 4 is predicted, and expect no better than two errors. **Data:** have.
- **Nearest:** PF6 (its control). PX-07 rests in this state: by our law it loses, and that comparison is worth more than either trade. New: the jump split, and the finding that depth, flow and spread are unchanged.

### RG-03 · The door at one o'clock
- **Story:** The night book buys and sells some 130 names in every closing auction. At 13:00 two of its reasons are nearly known. If such a name stands far on the wrong side of its peers at that hour, somebody impatient is selling us what we would buy at 16:00 anyway. A reversal of 2-4 bp, useless at 5 of cost, is bought at the *difference* between half a spread and an auction.
- **Rule:** 13:00, ranks 1-500, no news. Night side known if (a) net retail buying since the open is in the session's top or bottom tenth (with it; `retail_ok`, not `locked`), or (b) the 63-session overnight mean is in the top or bottom 5% (with it). If PF23's score is over 1.5 units against that side: enter now at the market. Out market-on-open. At 15:40 names no longer in PF36's 10% tails leave in the closing auction. Hedge SPY on the net.
- **Measure:** only the *difference* to the same names bought in the closing auction.
- **Control:** names with the same night side whose score is within 0.5; same stretch without a night side. **Kill:** difference under 1.3 bp, its marginal cost.
- **Variants:** main; at 14:30; retail alone and habit alone.
- **Evidence:** counted, 592 sessions: names in retail's outer tenth at 13:00 are in the outer fifth at 15:40 in 86% of cases, in 87.5% if also stretched against. 6.3 such names a day from retail alone (ranks 1-600), 3.1 from the habit's 5% tails (ranks 1-500, stretch in PF23's kind of unit since the open; counted by B on 2012-2017).
- **Arithmetic:** +3 gross against +1.3 of extra cost (half a spread 1.2-2.0, less an auction 1.2, plus the longer hedge 0.5). About 2,000-2,300 a year; error of the difference about 0.7, so this one can be decided on 2012-2017. **Data:** have.
- **Nearest:** CO-01 (doors chosen by habit, 15:30 at the earliest), CF37 (daily orders between four fixed clocks by one net score). New: chosen by today's stretch, hours before the auction.

### RG-04 · Couples nobody writes about
- **Story:** A gap between two well-known rivals is on every pairs screen; five desks share the reward. A gap between two companies that only their annual reports show to be alike is on few. The impatient seller pays the same, fewer compete to serve him.
- **Rule:** LL57 with text peers, 10:00-15:00, no news on either. Couple is **unnamed** if neither is among the other's ten closest in the news graph (`edges_news_bz`, `rank` <= 10, last version `known` before the session). Trade unnamed couples only, both legs at the market. Out when the gap is back within half a deviation, else at 15:50-15:55.
- **Control:** named couples matched on the smaller leg's rank, the spread's deviation *and* its depth in bp. **Kill:** unnamed under 12, or not above named after matching (error of the difference about 5, so the gap itself needs 2012-2021).
- **Variants:** main; three sessions; unnamed and neither shares an analyst (LK1's coverage graph).
- **Evidence:** three closest text twins inside the cheap list: 490-580 links a year, 69-80% also paired by the press. Precision of the ruler is *not* what pays: names correlated over 0.9 make 3.8 (LL46), the most correlated group 2.4 (LL43), looser text pairs 13.7.
- **Arithmetic:** 16 against 6 (13.7 is the mixture). LL57 has 16,372 text events in six years; a quarter of them gives about 700 a year. LL57 trades ranks 1-1000 only; beyond rank 500 the exit at the market costs about 0.9 a leg more than the auction, included here. $25,000 a leg. **Data:** have.
- **Nearest:** LL57, PF27, LK2 (links no industry list shows, for news at the open). New: visibility as the reason for the reward.

### RG-05 · Bands in the largest names while the index is still, with a second step
- **Story:** As RG-01, during the day. A bid under fair value is hit by the stock's own seller only if the index isn't moving. When it is, we are the slowest quote in the market.
- **Rule:** LL77, ranks 1-200, 2.5 units, its cancels, every five minutes 10:00-15:15. **An order may rest only while |M(t)| <= 0.3.** After a first fill, a second order of the same size one unit deeper, only while SPY stays within 0.5 of its own 5-minute units of its price at the first fill. Out at fair value (limit), else at the market 15:50-15:55.
- **Control:** first fills in the other two bands; second fills without the still-index condition. **Kill:** *still* under 1.5 times the rest (prediction fixed before anybody looked).
- **Variants:** main without the second step; ranks 1-1000; |M(t)| <= 0.6.
- **Arithmetic:** 9 against 2.2 (LL77 in ranks 1-200: 7.1, 89,897 fills). Counted: SPY is still in 27% of the five-minute readings from 10:00 to 15:00, within 0.6 in 50%. A calm index also fills less often: some 3,000 a year. Fills: trade-through, as LL77. **Data:** have.
- **Nearest:** LL77, FA-05 (did the stock come to us or the sector?), PX-08 (did the *price* come back?). New: the index's position as permission.

### RG-06 · Twins in a moved market
- **Story:** The law's sharpest case. A pair carries no index and needs no fund as hedge; on days when risk limits are used up it should be paid most. Whoever sold one twin in a hurry pays.
- **Rule:** LL57 with text peers (`f63_stat_pairs.diverge`, graph "text", ranks 1-1000; no news on either). Main: every first signal between 11:30 and 14:30 at whose minute t the state is on: |SPY from 10:00 to t| over 1.5 x `D.vol(30, t)`, quiet tape. Both legs at the market. Out at the market 15:50-15:55.
- **Control:** the same pairs and hours with that distance under 0.3 units. The law says these pay *less*, while RG-01 and RG-05 say resting orders pay *more* there: two opposite predictions on one state.
- **Kill:** moved under 8 on 2012-2017; moved not 4 above calm on 2012-2021 together.
- **Variants:** main; signals from 13:00 with S13 as the state; three sessions.
- **Arithmetic:** 18 against 6 (all days: 13.7 to the close at 5.8, 24.1 in three sessions). Perhaps 200 pairs a year (the state is on at about one reading in eight). **Honest:** LL57's own error is 2.2 with 16,372 trades; here it is 6-8. Six years can't settle the comparison; it is worth its place as part of one joint test with RG-02 and RG-07. **Data:** have.
- **Nearest:** LL57, LK64 (no state), PF6 (state, no pairs).

### RG-07 · The permit list
- **Story:** Some books are true and miss their cost by less than half. On moved, quiet-tape days what they sell has a higher price at the same cost. They need a permit for those days, not a better signal.
- **Rule:** moved sessions with a quiet tape at 13:00 only. Trade as one netted book (a name wanted twice is held once, opposite wishes cancel): LK65 three of four (5.0 at 6.8); PF23 beyond 2.5 (5.6 at 6.3); PF23 in ranks 601-1000 (6.0 at 8.4); PF33's fades of breakouts made after 13:00 (8.4 at 7.3). At the market, out in the closing auction. **The list is closed.** All four choose, trade both sides and use market orders.
- **Control:** information books on the same days, which must *not* gain: LL23 at 10:30, PF57's quiet laggards. **Kill:** the four together under 1.4 times their ordinary gross, or the information books gain as much (then it is volatility).
- **Variants:** main; to the next open.
- **Arithmetic:** 5.6 x 1.5 = 8.5 against 7. PF23 beyond 2.5 is RG-02's own tail and must be counted there. The rest: about 1,000 a year beyond RG-02's names. **Data:** have.
- **Nearest:** PF31 (scales one book by VIX and variance). New: which *kind* of book gets the permit, and a control that can refute the reason.

### RG-08 · Three questions at 15:40, and a second unit
- **Story:** Three unrelated things decide the night of a fade: is the seller finished, do households buy it, what does this stock usually do at night. The position exists, so asking is free.
- **Rule:** PF23's 13:00 names. At 15:40 votes for the fade's side: retail (net buying to 15:30 on our side) 1.5; habit (63-session overnight mean on our side) 1.2; healed (a quarter of the 13:00 residual is back) counted but weighted 0 until FA-10 is known. Retail and habit both against: leave in the closing auction. One of the two: keep to the next open. Both, *and* healed: keep and buy a second unit market-on-close. All out market-on-open.
- **Control:** the same three answers taken from the previous session. **Kill:** the night isn't monotone in the number of votes, or the second unit makes under 4.
- **Variants:** second unit without the healing condition; healed on lighter volume (FA-10).
- **Arithmetic:** second unit 5.5 (2.9 for the average fade's night, 1.5 and 1.2 for the signs) against 2.6. All three votes: 5.6% of names, some 2 a day, 530 a year. Dropping the names without a vote saves risk, hardly any bp. **Data:** have.
- **Nearest:** FA-10 (one of the three questions), PF36, PX-11 (carries what has *not* healed: opposite sign).

### RG-09 · Left on the beach
- **Story:** The index goes out and comes back. Some stocks went out with it and stayed. After a round trip the market has withdrawn the reason; if nobody is still selling, a holder is stuck with what the tide left him.
- **Rule:** first reading between 12:00 and 14:30 (every 5 minutes) at which SPY's largest distance from its 10:00 price was over 1.5 units and it is back to a third of it. Names: ranks 1-600 over $20, no news; took at least 70% of beta x the outward leg, gave back under 30% of beta x the return leg, residual since 10:00 over one unit on the outward side. **Leave out names whose signed flow in the return leg is over 5% of volume on that side** (35%: their seller used the tide). The ten deepest in bp. At the market, against the residual; hedge SPY on the net; out in the *next* closing auction.
- **Control:** same residual, flow and clock on sessions without a round trip. (A control within the day has too few names: 167 in six years.) **Kill:** not 4 above it.
- **Variants:** main; same close; only names in which flow has turned and the price hasn't (23%).
- **Evidence:** 185 sessions, 20-39 every year, 129 after falls; 37 names a day at a median distance of 113 bp; volume 1.16-1.21 of normal in all three flow groups.
- **Arithmetic:** 9 against 5.0, about 300 a year. The usual 2-3% of depth on 200 bp gives 4-6 to the close, the rest must come later. Error about 5 in six years, as large as the effect against its control; rank B. **Data:** have.
- **Nearest:** LL79 (2.0 to the close, 31.8 to the next, t 1.7), TS59, PX-07 (while the move holds).

### RG-10 · The peer trade that has already arrived
- **Story:** We buy a name at the open because linked companies moved. If by 13:00 it stands far *beyond* what the link justified, an impatient buyer is paying us more than the news was worth. Waiting for the auction gives the excess back.
- **Rule:** open positions of NE60, NE65 and LK48 at 13:00, ranks 1-500, no new story since the open. If the residual since the open on our side is over 2 units *and* over 1.5 times the move the source implied (LK48's implied move; for NE65 the score in bp): leave at the market at 13:00 instead of in the closing auction.
- **Measure:** the difference to the auction in the same position. **Control:** positions over 2 units ahead but still short of the implied move: these should *not* be sold. **Kill:** difference under 1.5 bp, or equal in the control.
- **Variants:** main; at 14:30; half the position.
- **Arithmetic:** +3 against +1.0 (half a spread less an auction). About 250-300 positions a year, not more: only 2.3% of all names in ranks 1-500 stand over 2 units on a given side at 13:00 (counted), perhaps 3-4% of names with a peer signal. Worth coding only as a line in the day book's exit. **Data:** have.
- **Nearest:** PF52 (score as a clock for entries), CF37, PF55 (limit-on-close). New: the implied move as the limit that separates arrived from still going.

### RG-11 · Basket day with a still index
- **Story:** RG-02's rival. If it is *who trades* (baskets pushed into stocks without news) and not *how far the index went*, fades must also pay on days when funds trade heavily and the index stands still.
- **Rule:** 13:00: dollar volume of SPY, QQQ, IWM, DIA and MDY since the open over that of funds plus all stocks, over its own 60-session median at 13:00, above 1.25; and S13 under 1. Then PF23 as in RG-02, to the next open, no hedge.
- **Control:** RG-02 with the share *under* 1.25. **Kill:** no higher than ordinary days (6.8) to the next open. The error on 100 sessions is about 2.6, so it can refute only a large effect. If RG-11 fails and RG-02 holds, the limit story stands; if both hold, one state replaces two.
- **Variants:** main; to the closing auction.
- **Evidence:** share over 1.25: 233 sessions, 39 episodes, 19-51 every year; 100 of them with SPY under one unit. Rank correlation with SPY's variance 0.67, with the stocks' dispersion 0.22.
- **Arithmetic:** 7.5 against 4.5 (ordinary days 6.8 [seen]), about 640 a year on 17 days. Main use: it decides what RG-02 means. **Data:** have.
- **Nearest:** LL78 (dispersion and correlation, results of who trades), PF57.

### RG-12 · Our own ruler is too long for a month after a jump
- **Story:** LL77's orders stand at multiples of a 21-session mean of squared 5-minute residuals. A jump stays in that mean until it leaves the window, while the stock itself is back to its usual size after a week. For a month our orders stand too far out and miss honest fills in the cheapest book we have.
- **Rule:** LL77 with its unit replaced by a median-based twin (median absolute 5-minute residual over 45 sessions per half hour / 0.6745). Look only at names 6-20 sessions after a clean jump (daily residual over four median-based units, none in the 45 sessions before). Orders otherwise unchanged. RG-01 needs no repair: its print gaps are measured over 60 sessions and at 15:40, where results don't fall.
- **Control:** the *extra* fills (those the old unit would have missed) against fills at the same distance in names without a jump. **Kill:** extra fills under 3 gross.
- **Variants:** main; all names, all days; fills with and against the direction of the jump apart (drift after results).
- **Evidence:** 6,788 clean jumps. Size of the daily residual over that before the jump: sessions 1-2 1.55, 6-10 1.07, 16-20 1.03, 21-25 1.00. **Corrected in the check:** the error of half a unit belongs to the *daily* 20-day deviation. LL77's intraday norm is only 13-15% too long (sessions 3-20), and is right again from session 22: most jumps happen overnight and never enter it. Known in advance: *no* sign that others make the same mistake (healing 37.8% before, 37.1% after the window), so expect ordinary pay on more fills, not better pay.
- **Arithmetic:** 3.5 against 2.2. An order at 2.85 instead of 2.5 units loses nearly half of its fills (LL77: 889,000 at 2, 353,000 at 2.5, 88,000 at 3.5); clean jumps cover some 10% of the name-days: 2,000-2,500 extra fills a year. Small. **Data:** have; norms to be rebuilt once.
- **Nearest:** LL77. An order rule rather than a new effect.

---

## Order of testing, overlaps, quota

- **First:** RG-01 with CF34 by bands, and LL77 by bands (RG-05): one split each of stored trades. They decide the law. Then RG-02 with its 52 jump sessions, RG-06, RG-04. RG-07 only if RG-02 holds.
- **One bet, not several:** RG-02, RG-06, RG-07 share the same 23-30 sessions a year: price them as one joint test of the law, since none has the power alone. RG-01, RG-05 share the calm ones. RG-03, RG-08 and RG-10 are decisions on positions other books hold: add their *difference*, never their gross.
- **Inside the session:** eleven of twelve enter or leave between 09:35 and 15:55 (not RG-01); RG-06, RG-04, RG-05 and RG-12 do both.
- **To buy:** nothing. **To build:** median-based norms (RG-12), last.
- **Against a neighbour:** PX-07 (rest after the storm) and RG-01/RG-05 can't both be right.

## Looks at the store by this pair (2012-2017)

FL7 (last half hour, 20 sessions) by market move, VIX and side: no hill, 2.5 / 2.0 / 2.1. FL7 also by side and size. CF38 everyday arm: by year moved and calm, by side moved up and down, by side and band, by rank and band. Ten looks in all. One count reads an outcome before the decision minute of the idea it was made for: healing between 11:30 and 13:00 (RG-12, *Rejected*). RG-01's cell was seen before the rule was written; the shape (a monotone hill) is the claim.

## Rejected

- *VIX level as a switch:* 18 episodes in six years. *Sum of scores, netting, noon vote, relay 13:00 to next open:* PF30, FT39 with other words.
- *Price tag* (expected gain from published ratios): repackages PF31, PF28, PF29. *Late index with today's variance, hedge clock:* TS2, TR-11, TR-12.
- *Three doors, exit clock:* CO-01 has them, with an honest +0.7.
- *One multiplier for all inventory trades:* refuted by CF38 (moved -12.4 to 3.0 by year, calm 3.3 to 6.9).
- *Against the quant unwind at 11:00* (LL71 turned round): at most 13 sessions.
- *The faders go home at 15:30:* after lost mornings fades from 14:00 make 6.1; nobody is seen selling.
- *One name steals the floor:* 69 sessions, no loser named. *Last night's bill:* P5-02 owns the turn at the open.
- *Own success as a sign:* by the week FT34 (3.7 against 4.1), by the morning PF6 (losing is better), by the trade FA-10. *Marks of recent fills:* PX-08.
- *Dear nights known in advance* (eves of payrolls, FOMC): 270 sessions, error 1.6 for a gain of 2.2.
- *Fades hidden by the public 20-day ruler:* no footprint; stretches are as frequent (17.4%, 17.3%) and heal as fast before as after the jump leaves the window.
- *False 52-week highs* (an old high leaves the window): 470 in five years, volume 1.17 against 1.09 for a placebo, households sell into them.
- *Breakouts that only look heavy:* 4% of heavy ones. *The habit that stops:* two misses in a row come as often as luck says (17.6-19% against 17.2%).
- *Stretches shared by a group of text peers:* 1.9 names a day; rulers that take the group out earn more (3.1, 3.5 against 2.6).
- *A market order on top of a resting fill:* LL83 is its taker's version, 1.2-2.1. *Stock signals summed into a sector fund:* no part survives that the fund doesn't show.
- *Pairs only when each leg is in the tail,* and *only when neither is:* replaced by RG-04's cell; the second selects tight pairs, which pay 3.8.
