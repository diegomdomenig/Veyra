# Area "passive": waiting orders (prefix PX)

*Pair A and B, 2026-12-22. Numbers are gross bp per trade on 2012-2017 unless marked "expected". Nothing here has been
tested; counts were made without looking at returns after the event. The trade store was still empty, so no looks were spent.*

## What the talk settled

1. **Order type is no lever by itself.** The same trades at the market and by a limit at the last price: LL51 3.4 against 1.3
   (cost 8.0 / 5.5), TS44 1.0 / -0.2 (8.9 / 6.6), FL80 1.0 / -5.5 (13.2 / 8.1), FL85 1.2 / -0.6 (10.4 / 8.2). A limit gives back about
   what it saves, because the trades it misses are the winners (LL51: the unfilled 17% earned about 14).
2. **A toxic fill is one jump, not a drift.** TS102 -4.9 by 09:50 and -4.8 at the close; EV160 -17.3 / -16.5 / -15.1 after 5 / 15 / 30
   minutes. So leaving after a bad fill saves nothing, only a screen *before* the fill helps, and the aggressor has nothing left to collect.
3. **Slope in depth says who is on the other side.** LL77 2.0 / 3.8 / 8.2 at 2 / 2.5 / 3.5 deviations: pressure. EV160 -12.6 / -17.3 / -32.5
   at 1.5 / 2 / 3: information.
4. **Rest behind information the taker probably hasn't seen; never behind a headline.**
5. **The tax of our ruler** (a print *through* the limit) is one tick less half the spread: +3 bp at $10-20, about 0 at $50-100 in large
   names, -3 to -7 above $200 (quoted spreads; with effective ones the last figure is a third smaller). Rest where the tick is fine, cross where it is coarse.

## The standard order (S0), used by all ideas

- **Fair value**, each minute m: VWAP of the 30 minutes before m, times 1 + `beta_sec` x (sector ETF's last price / its own VWAP of the same
  30 minutes - 1). **Unit**: `D.vol(t-30, t, resid=True)`.
- **Order** decided at t, live in minute t+1 only, then replaced: buy at fair x (1 - k x unit), sell mirrored. It must rest: drop it when the
  last price has already passed it (never fill at the market; for a locked name such an offer would be illegal). Whole cents, rounded *away* from
  the market. The engine's own rule fills a passed limit at that minute's VWAP: these rows must be removed before they reach it.
- **Where:** no story or 8-K in the last 60 minutes unless the idea says otherwise; $25,000, at most 10% of the fill minute's dollars;
  first fill per name, side and session.
- **Exit:** a waiting order at the fair value *of the fill minute*, moved only by the sector; otherwise the closing auction (decided before the name's
  `cutoff`: NYSE 15:45 until 29 March 2019, then 15:50; Nasdaq by `calendar.moc_cutoff`). The engine knows only a *fixed* target, so main = the fair value at
  the fill, unmoved, as in LL77; the moving target needs a small change and is a variant of PX-15. Hedge: sector ETF, the minute after the fill, netted.
- **Cost:** fees, 1.2 for the auction, about 1 for the hedge: 2.2-2.5 in ranks 1-1000 (as in LL77), 3-4 in small names and over nights.

**Every result must show:** (a) strict fills (main), touch fills, and fills only if the minute's VWAP is through the limit; (b) the mark 1, 5 and 60 minutes
after the fill (jump and recovery apart); (c) **placebo**: the same depth, name and half hour on the nearest sessions without the reason; (d) the whole
list including unfilled orders, per dollar *wanted* and per dollar *filled*; (e) both sides apart. An idea counts only if it beats its placebo
under the strict rule. Dollars traded per minute at midday (median): 223,000 in ranks 1-500, 51,000 in 501-1000, 16,000 in 1001-1500,
5,200 in 1501-2000; so small names fill a third or a tenth of $25,000 per hit.

---

## PX-01 · The second unit on quiet paper
- **Story:** Some public papers are read slowly: an insider's purchase, stock and receivables that outgrow sales, a supplier whose customer was
  shocked. Whoever sells at our bid in the next days hasn't read them, so here a fill isn't bad news. Funds that did read them buy once and leave;
  spreads and thin minutes keep larger money out.
- **Evidence:** gains after the first close: NE17 31.5 to 89.6 (day 5), EV111 34.7 to 50.9 (day 3), EV110 25.0 to 63.3, LL29 23.4 to 63.5 (from the close
  55-75); EV117 14.1 in five sessions, dead of 10.1 of cost. (NE17's bottom tenth is left out: no number after day one.) EV110's names that were *down* 15 minutes after the filing did better than the rest under any plausible cost of waiting.
- **Rule:** Papers and sides: EV110 and EV111 (buy), NE17 parts "stock and receivables, top tenth" (sell), LL29 at 2 units (side
  of the customer's shock), EV117 main (sell). The parent's definition decides; the parent's own first position isn't part of this trade. From 10:00 of day one (EV110: 15
  minutes after the filing) to 15:15 of day 3: S0 on the paper's side, k = 2, all of ranks 1-2000. No target. Out in the closing auction of day 3
  (NE17: day 5). Withdraw for the rest of the day when a story on the name appears or volume of the last 15 minutes is over 3x normal.
- **Control:** (1) the wrong side of the same papers; (2) the same kind of paper and day number, *not* filled, entered at the market in the fill's minute
  (it compares different names, so also (2b): *every* paper-day, filled or not, bought at the market at 12:30, per dollar wanted); (3) the loud arm: NE65 and EV34, same rule,
  reported apart and never pooled: NE65 has more trades than all quiet papers together. **Dead** if filled minus (2) is under 3 bp, or if the wrong side earns as much.
- **Variants:** k = 1.5; day one only, out at its close; ranks 1-1000.
- **Arithmetic:** 2,400 papers a year (14,449 in six), some 7,200 paper-days, about 2,000 fills. Expected 14 at 3.5 (unspent drift from an average fill: NE17 30, EV110 and LL29 20, EV111 10, EV117 5). Capacity: often
  $2,000-10,000 per hit in small names. Report each kind of paper apart; EV111 alone brings 37%, and with EV117 60% of the fills carry the small half of the drift.
- **Data:** have.
- **Nearest:** PF56 (a pullback after *loud* news is a warning), EV110's "15 minutes later if not down". New: adding on weakness, and quiet against loud.

## PX-02 · The only legal short
- **Story:** A stock that opens 8% down on news goes on falling (NE68: 70.0 to the close, t 4.9; 37.7 of it by 10:30; 89.6 to the next close). Below
  -10% Rule 201 forbids to hit the bid that day and the next. The fast form of the arbitrage is forbidden, the slow form remains: an offer above the
  bid. Buyers are bargain hunters and shorts who take profit.
- **Rule:** Names whose opening print is at least 8% below `ref` with a story or 8-K since the last close, and that are `locked` at the decision. From 10:00
  to 15:15: S0's sell side, k = 1, unit scaled by *today's* residual variance since 09:45 over normal; ranks 1-2000, price over $5; no news filter.
  No target, out in the closing auction. The limit must lie above the last price and above the last minute's high. "Locked" = a minute's low at or under 90% of `ref`
  today before the decision, or `ssr_prev`. The engine applies its Rule 201 filter to every entry but `limit`, so the legality check is ours to code.
- **Control:** (1) the same offers when there was *no* news (NE68's control: -61.5, so they must lose); (2) bids in the treated names (must lose);
  (3) openings at -4 to -8% on news, not locked, same offers. **Dead** under 10 gross, or if (1) doesn't lose.
- **Variants:** next close; day two (still locked) from 10:00 to its close; results only (NE68: 71.6).
- **Arithmetic:** 435 openings a year at -10% or worse with news (188 in ranks 1-1000), about half fill: 215 trades, more on day two. Of the 70 bp some 25-30 are left at 10:00 and half of the
  rest is spent at an average fill, plus the depth: expected 20 at 4 (no borrow fee inside the day, but shares must be found); report `borrow` over 5% a year apart. Risk: a fill is the start of the bounce.
- **Data:** have.
- **Nearest:** NE68 (auction only; at 09:35 it keeps 128 of 2,979 trades because marketable shorts are dropped), FL67.

## PX-03 · The insider's price as the limit
- **Story:** A Form 4 tells what the best-informed buyer paid. Who sells to us below that price days later hasn't looked, or must sell.
- **Rule:** Purchases of EV110 and EV111 (at least $50,000, code P). Share-weighted price paid, adjusted for splits. For five sessions from
  the filing, 10:00-15:15: buy at the *lower* of that price and S0's k = 2 bid. One fill per filing. No target; out at the close of the fifth session.
- **Control:** (1) the same names, fills *above* the insider's price; (2) stocks without a filing, same fall since the purchase date, same rank group, same
  depth. (2) is the hard one: EV113 (after a 10% fall, 90.7, t 3.5) already owns part of this. **Dead** if below minus above is under 8, or if (2) comes within 5.
- **Variants:** limit at the insider's price alone; officers only; three sessions.
- **Arithmetic:** 1,240 filings a year, about 400 fills below the price. Expected 20 (15-25) at 4. Must also beat EV111 bought in the auction, per dollar.
- **Data:** have. **Overlap:** a cut of PX-01 whose limit has a meaning; never add the two up.
- **Nearest:** EV118 (compares the prices at the filing minute, at the market, untested).

## PX-04 · The gate that travels
- **Story:** After the cut-off nobody can add a market-on-close order on the side of the imbalance. Small late orders and algorithms behind schedule must
  cross the spread in the last minutes: urgency made by a rule, not by news. (Large tickets go to the floor as D-orders; what is left is small.)
- **Rule:** From the name's `cutoff` to 15:58, ranks 1-1000: S0 with k = 2, unit and fair value from the last 15 minutes; not in names that jumped over 3 units in the
  minutes after the imbalance publication (FL9: those go on), nor reporting tonight or tomorrow morning. No target; out in the next opening auction;
  hedge with the sector ETF before 16:00.
- **Control and proof:** in the five minutes in which NYSE is shut and Nasdaq isn't, NYSE fills minus Nasdaq fills, less the same difference five minutes earlier.
  The window moves by rule: 15:45-15:50 until 26 October 2018; 15:45-15:55 from 29 October 2018 to 29 March 2019; 15:50-15:55 from 1 April 2019. The effect must
  move with it. (From November 2019 `calendar.py` returns 15:50 for Nasdaq out of caution, its comment says entry stays open to 15:55: for this *control* use 15:55, for our own orders 15:50.) **Dead** if that
  difference is under 2 on 2012-2017, or stays at 15:45-15:50 after April 2019. NYSE and Nasdaq names matched on rank and volatility.
- **Variants:** k = 2.5; 15 minutes before the cut-off (level control); quarterly expiries and month ends apart.
- **Arithmetic:** about 8,000 fills a year (from LL77's rate, not counted). Expected 4-5 at 2.5; CF38's plain days pay 3.3 for the same service inside the auction. No direct number exists;
  the test is the best of the list, the prior isn't: FL9 finds a drift *with* the published imbalance (0.4, t 6.3).
- **Data:** have. **Nearest:** FL10 (fades the late drift at the market, untested), FL9, PF4.

## PX-05 · Rest in the busy leg at the quiet twin's price
- **Story:** Two look-alikes part because somebody trades one of them in size. The leg with abnormal volume comes back (LK64: 13.4, t 6.3, cost 7.8). The
  quiet twin is the best fair value we own, better than a sector ETF.
- **Rule:** Pairs of LK64 (tested and text peers), no news on either leg today. From 10:30 to 14:30, each minute, for the leg with volume since the open over 1.5x
  normal while the twin's is under 1.2x: rest an order where today's spread change would be 2.5 daily spread deviations and its level beyond 1.5, given the twin's *last
  minute* price (it must have traded in the last two minutes). Exit: waiting order at half the way back, else the closing auction. Hedge: sector ETF. One pair per stock.
- **Control:** the same distance measured from the sector instead of the twin (S0); random pairs of the industry; pairs with news on the busy leg. **Dead** if not 4 bp better than S0 at
  equal depth.
- **Variants:** 3 deviations (LK64: 17.5 at 5.4); hedge with the twin, crossed after the fill; no target.
- **Arithmetic:** LK64's loud leg had 690 a year from tested pairs; with text peers some 1,500. Expected 11-13 at 3.5.
- **Data:** have. **Nearest:** LK64, LL57 (both cross at a fixed time after the split), LL77 (sector as anchor).

## PX-06 · The locked bid, on the day of the trigger
- **Story:** Once a stock has touched -10%, nobody may sell short at the bid. Every sale into our bid is by an owner (exempt shorts apart): the law screens our
  counterparty. On day two the drift is down (TS60: 72.7 to the close, 55.7 to the next close), so only the first day counts.
- **Rule:** First minute after 09:35 whose low is at or below 90% of `ref` in a stock that opened above it, no news since the last close. From two minutes after to 15:15:
  S0's buy side at k = 1.5, unit scaled by today's variance. No target, closing auction.
- **Proof:** same name, same day: bids filled in the 60 minutes *before* the trigger against the 60 minutes after, less the same difference in names that
  turned between -9 and -10%. **The story is dead** if that is under 10 bp; the trade may live without it, since falls without a lock also come back (TS60's placebo 37.3).
- **Variants:** k = 2.5; with news; the most correlated names of the locked stock (the ban pushes hedgers next door), bids in the hour before against the hour after.
- **Arithmetic:** 690 triggers a year, some 280 fills. Expected 30-40 at 4 (TS60 pays 18). Clustered in bad weeks: judge by day.
- **Data:** have. **Nearest:** TS60, W-10, FL66.

## PX-07 · After the storm
- **Story:** When the index has moved far, market makers and faders pull back for a while. The first half hour is information in transit; the hours after are full of rebalancing
  with thin supply. PF6's control (SPY moved over 1.5 units between 10:00 and 13:00, either way) earned 7.6 (t 7.4) against PF23's 3.9; PF31 5.9 in high-variance hours, 2.6 in calm ones.
- **Rule:** On sessions with |SPY 10:00-13:00| over 1.5 normal units: S0 at k = 2.5 in units of *today's* residual variance (since 10:00), both sides, from 13:00 to 15:15, ranks 1-1000. No
  new orders in the 30 minutes after a 5-minute jump of SPY over 3 units.
- **Control:** same hours on days without such a move; the 30 minutes after a jump as phantoms; and gain **per bp of depth**, otherwise a wider ruler looks like an edge. **Dead** if gain
  over depth isn't 1.5x that of calm days.
- **Variants:** a clock instead of a state: minutes 30-120 after a 5-minute jump over 4 units; falls only; out at the next open (PF6: 11.7 against 6.5).
- **Arithmetic:** counted 2012-2017: the state holds on 32 sessions a year; a 5-minute jump over 3 / 4 / 5 units occurs on 104 / 45 / 20 (so LL77's "cancel at 3" switched it off on two days in five). Some 4,000
  fills a year. Expected 7 at 2.4. The honest sample is the 190 sessions of six years, not the fills.
- **Data:** have. **Nearest:** PF6 (its control, at the market, once at 13:00), LL77 (cancels and never asks what comes after), LL64, PF31.

## PX-08 · The first fill is a probe
- **Story:** On most days nobody informed trades a stock, on some days somebody does all day long. Written news shows only part of them. The day's first phantom fill shows the
  rest: did the price come back?
- **Rule:** From 10:00 a phantom S0 at k = 2 on both sides. Its fill at minute f is *recovered* if the price reaches the fair value of minute f, moved by the sector only,
  within 60 minutes. From then to 15:15 trade later S0 fills (k = 2, both sides) only if recovered.
- **Control:** later fills after an unrecovered phantom; *yesterday's* phantom for today's fills (if that sorts as well, it is PX-09). **Dead** if recovered minus unrecovered lies
  between -3 and +3. Below -3 trade the reverse: PF6 found fades better after a bad morning (5.7 against 3.9), so the sign is open.
- **Variants:** 30 minutes; ranks 501-1000, where "no news" means least; k = 2.5.
- **Arithmetic:** roughly 19,000 fills a year after recovered probes. Expected 5 at 2.2. **Data:** have.
- **Nearest:** PF6 (state of the whole book), TS23 (state of the index).

## PX-09 · The free ledger
- **Story:** Phantom orders cost nothing, so we can keep a record of what being filled brought in *each* stock. Its usual impatient seller (an index desk, a wholesaler's hedge, a slow fund) changes
  over quarters, not days.
- **Rule:** Phantom S0 at k = 1.5, 2, 2.5, 3, both sides, last 250 sessions, marked 10 minutes after the fill, hedged; one average per name and day. Shrink the name's mean to
  its cell (rank fifth x spread-in-ticks third x volatility third) with weight n / (n + 100). Rest real orders at k = 2.5 in the top third only. Update monthly.
- **Control:** the *cell mean alone* as the ledger: if it sorts as well, there is no clientele, only a table. **Dead** if the rank correlation between the two halves of
  the look-back is under 0.1, or top minus bottom third under 3 bp in the following month.
- **Variants:** by side; slope in depth (3 less 1.5) instead of the mean; mark at 30 minutes.
- **Arithmetic:** about 20,000 fills a year. Expected 6 at 2.2. **Data:** have; needs 2011 for the first year.
- **Nearest:** LK40 (some peers are always late).

## PX-10 · The peers' veto
- **Story:** A sector ETF can't see that four trucking companies fall together. Then the "fair value" is wrong and the fill is late information.
- **Rule:** S0 at k = 2.5. Withdrawn while the median residual (to the sector) of the 20 most correlated names over the last 15 minutes is over 0.7 of its own norm in the
  direction of the coming fill.
- **Control:** the vetoed fills as phantoms; a veto by 20 random names of the sector. **Dead** if kept minus vetoed is under 2.
- **Variants:** text peers; only the 5 closest; the peers as anchor instead of veto.
- **Arithmetic:** 70% of LL77's fills, about 40,000 a year. Expected 5 at 2.2 (LL77: 3.8; PF26 11.0 with flat peers, 2.6 when they moved too, t 0.5). **Data:** have.
- **Nearest:** PF26, LL43 (groups as fair value).

## PX-11 · Carry what has not come back
- **Story:** Reversals earn more by the next open than by the close: PF23 3.9 / 6.8 (t 12.9), LL63 1.9 / 3.3, PF6's control 6.5 / 11.7. LL77 was only ever closed at 16:00. Against it:
  what is still out may belong to an unfinished order (TS90: -0.2 overnight).
- **Rule:** S0 at k = 2.5. Fills that reach fair value leave there; the others skip the closing auction and leave in the next opening auction. Not before results.
- **Control:** the same names bought in the closing auction without a fill; if that earns the extra, the night belongs to PF36. **Dead** if the night adds under 1 bp.
- **Variants:** only fills after 13:00; always in the auction on Fridays; quarterly expiries and Russell day apart (never sell into the print there).
- **Arithmetic:** some 30,000 a year carried. Expected 5.5 for the whole trade at 2.6. **Data:** have; the engine must allow "target today, else next open".
- **Nearest:** PF24, PF23's next-open variant.

## PX-12 · Beside the bank
- **Story:** In an accelerated buyback the bank is paid against the average price and picks the end date. It is long an option and leans against moves away from the average. CF12: 14.3 to the
  close (t 3.1, cost 8.0) after a dip, -2.6 before the programme.
- **Rule:** CF12's programmes, sessions 2-40. 10:00-15:15: buy at 0.8 daily residual deviations below yesterday's close moved by the sector, sell at 0.8 above, no news.
  Exit half way back, else the closing auction.
- **Control:** sessions 45 to 2 before the filing; dips *above* against *below* the average price since the start (below must pay more). **Dead** under 6 more than before.
- **Variants:** 1.2 deviations; buys only; programmes over 1% of the company.
- **Arithmetic:** about 100 programmes in the sample, some 530 name-days and 350 fills a year (CF12's 513 dips are one side at one minute). Expected 8 at 2.5: too few to prove more than a sign. **Data:** have. **Nearest:** CF12, FL62.

## PX-13 · Rest where convertible funds hedge
- **Story:** Holders of convertibles are short the stock and sell every rise, buy every fall, without an opinion. That flow is our exit.
- **Rule:** Convertible debt in the last filed quarter over 5% of market value: S0 at k = 2.5, both sides.
- **Control:** names matched on rank, volatility and spread; the same names after the issue is repaid. **Dead** if under 2 more than the match.
- **Variants:** over 10%; share price within 30% of the conversion price; k = 3.
- **Arithmetic:** perhaps 100 names, 7,000 fills a year. Expected 6 at 2.5. **Data:** must be built from the raw company facts (convertible-debt tags), a day's work.
- **Nearest:** PF18 (at the market at 13:00, untested).

## PX-14 · The days after the report
- **Story:** Just after results nobody knows more than the filing, while many holders rebalance. Before results it is the reverse.
- **Rule:** S0 at k = 2.5, unit by today's variance, sessions +1 to +3 after results (day 0 = first session that trades them), no other news.
- **Control:** sessions -5 to -1; sessions +20 to +30; gain per bp of depth. **Dead** if after over before is under 1.5.
- **Variants:** +1 only; quiet reactions (day 0 under 1 unit); ranks 501-1000.
- **Arithmetic:** 3,500 fills a year. Expected 6-7 at 2.4. **Data:** have. **Nearest:** LL77; EV19 (day two, at the market).

## PX-15 · The standard order itself (base line, to be run first)
- **Story:** LL77 with the faults repaired that any good desk would repair. Not a discovery; eight ideas inherit it.
- **Rule:** S0 at k = 3, ranks 1-1000, only names where one tick is under the half spread of the cost model for that name and half hour.
- **Control:** names with a coarse tick, equal spread in bp (must be worse by about the tax); limits held for five minutes as in LL77.
- **Variants:** k = 2.5; no target; half unit only on the side of PF23's score.
- **Arithmetic:** 15,000 fills a year (one tick is under the quoted half spread in 32 / 42 / 52% of names in ranks 1-200 / 201-500 / 501-1000). Expected 6 at 2.3; LL77 has 3.8 at 2.5 and 8.2 at 3.5. **Dead** if not above LL77
  at equal depth. **Data:** have. **Nearest:** LL77, FL90, TS100.

---

## Order of testing, overlaps, clock

- **First PX-15**, because eight ideas inherit S0; then PX-02, PX-06 and PX-05, which have the largest gap between a tested number and a new, lower cost; then PX-01/03.
- **Don't add up:** PX-03 is a cut of PX-01. PX-07 to PX-11 and PX-14 are cuts of one stream of fills; the best two of them, not their sum, are what is left. PX-02 and PX-06 exclude each other by name and day
  (opened there against fell there).
- **Clock:** all fifteen enter during the session. PX-05, 07 to 10 and 12 to 15 also leave in it when the target is reached; PX-01, 02, 03 and 06 leave in an auction, PX-04 and part of PX-11 the next morning.
- **Most doubtful assumption:** PX-01 and PX-02 rest near the price on names with a drift of their own. If the instant jump there is as large as after headlines (EV160: 12 and more), both die, and with them
  the law in point 4. The one-minute mark after the fill shows it before any P&L does.

## Rejected, one line each
- **The other side of TS102 by stop order:** the loss is complete at the first mark, nothing is left for the one who enters after the jump.
- **Probe with a limit, then chase the unfilled:** "unfilled" means "already went up"; the 14 bp are hindsight.
- **Patience with a deadline** (rest 10 minutes, then cross): thin names fill a third to a tenth of the dollars; saves 1-2.
- **Resting exits for open-to-close trades:** 15% fill x 3.8 = 0.6 per trade; an execution note.
- **Patience before the last half hour (FL7):** nothing at one deviation; as a gate on S0 1,900 trades at 4.3, a cut.
- **Forced days all day long:** the exit would sell into the very print that is under pressure; a cut of PX-11.
- **Monthly expiry calendar of S0:** coincides with the reporting season; too little power.
- **Many fills at once:** PF7 finds 2.0 for clusters, 1.4 for lone jumps.
- **Dear borrow as a weaker ban:** ranks names by crowding, not by the ban.
- **Second unit on tonight's linked names:** LK3 keeps 3.7 after 10:00.
- **Bid on the price band (limit up, limit down):** at most 215-411 name-days a year fall 5% in minutes, mostly news; our fill model can't see such a fill.
- **The underwriter's wall:** about 50 cases a year; CF10 -9.2 at 13.
- **Cash takeover targets:** depth of 10 bp against a cost of 2.4, and one broken deal.
- **Two share classes:** LL56 -0.8.
- **Withdraw around the full and half hour:** news minutes are nearly flat over the clock.
- **The odd lot inside a $400 spread:** not a protected quote, the ruler lies; left as a line in PX-15.
