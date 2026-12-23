# Critique "passive": practice

*2026-12-22. Counts only, no return after a fill. Fills: S0 replayed on the minute files of six months (May 2012, March 2013, October 2014, June 2015,
September 2016, April 2017), 320 random names a month plus all event names, scaled to a year. Events: all of 2012-2017. "My gross" is a guess.*

## Faults of the standard order (S0), all ideas

1. **It isn't LL77 repaired, it's another trade.** S0 removes every fill the price jumped through; LL77 kept them, at the market. At k = 2.5 in ranks 200-1000 I count 38,000 fills a year, LL77 had 59,000.
   A third of LL77's trades is gone, and nobody knows which third earned. Report the removed rows; don't quote LL77's 3.8 and 8.2 as a floor.
2. **The unit is stale in a storm.** An order fills on 23% of name-sides in October 2014, on 5-10% in the other months. Main results need one weight per *day*, and a line without the ten busiest days.
   S0 doesn't say whether LL77's cancel after a SPY jump stays: fix it as **on**, except in PX-07.
3. **Several kill lines are below the noise.** From the tables: EV111 +/-10 bp (5,416 trades), TS60 +/-17 (4,157), LL77 about +/-3 on 20,000 fills. Lines of 2-5 bp decide by coin toss in PX-01, 03, 06, 13, 14.
4. **Borrow can't be reported.** The stored rate is 0.5% for *every* name before 2018. Only the Reg SHO threshold list exists.
5. **Holding to "day 3" from a fill on day 1, 2 or 3** isn't one engine run (`days` is fixed per run): split by days left, pool per dollar.
6. Fills a year in ranks 1-1000: k = 2 / 2.5 / 3: 108,000 / 50,000 / 26,000. Median fill $25,000 in ranks 1-1000 at 2.5, $13,000 in 1001-1500, $5,000 in 1501-2000.

## Verdicts

**PX-01 · second unit on quiet paper: repair, 6.** Look-ahead clean. *Objection:* half the fills claimed. On insider papers a 2-unit bid fills on 13% of paper-days, not 28%; 30% of papers ever fill. For 2,400 papers that is about
730 first fills a year, not 2,000. EV111 earns 34.7 of its 50.9 on day one from the *open*, EV110 21 of 25 in the first hour; both are mostly spent when the bid stands. "Filled minus unfilled under 3 bp" can't
be seen with +/-10. *Repair:* one fill per paper; judged against its own placebo (same names, same depth, sessions -10 to -3 before the paper); alive only if that difference is over 10 and over 1.5 standard errors; second reading:
the mark at the fill day's close. Fill size is better than stated ($17,000 median). My 10 at 3.5.

**PX-02 · only legal short: repair, 7.** Legality is right, and 99% of fills pass the test "above last minute's high". *Counts:* 686 openings a year at -8% with news, 93% locked at some point to 15:15, 82% of those filled:
**about 520 trades, not 215.** Median depth 102 bp. *Objection:* two. The nearest tested number isn't cited: CF11b (gaps over 3% on news) earns 48.4 from the open but **4.8, t 0.7, from 10:00 to the close** (cost 12.2; it
excludes locked names). And 55% of the names rank beyond 1000, after a crash, with borrow unknown: a retail broker lends only easy names. *Also:* at 10:00 "today's variance since 09:45" is three returns.
*Repair:* start 10:15, scale = max(1, today / normal); no threshold-list names; ranks 1-1000 reported beside the whole. Primary control = locked against unlocked at the same distance (openings of -10 to -12 against -8 to -10, not locked), because without news there are only 104
openings a year. My 12 at 4.

**PX-03 · insider's price as the limit: repair, 5.5.** *Counts:* 1,290 name-days of filings a year; 36% *open* below the insider's price, 74% trade below it within five sessions. So "below his price" is the normal case, hardly a selection, and with
min(price, bid) the limit is nearly always just S0. As written it is PX-01 with +/-15 of noise. *Repair:* make the price the test. Only filings whose last price stands above it: rest exactly there for five sessions, at most one fill (some 490 a year). Control: phantom limits
one unit above and one unit below that price, same names (the design of FL80's moved levels). Dead unless the true level beats the mean of both by 10. My 12 at 4.

**PX-04 · gate that travels: repair, 6.** Best experiment of the list, wrong clock. *Objection:* an order decided at the cut-off minus one is live in the **publication minute** and is filled by the imbalance jump, which goes on (FL9, t 6.3). Same for the control: 15:49 decides,
15:50 fills on Nasdaq's jump. *First evidence, against it:* NYSE fill rates don't rise when the gate closes: 2.6% at 15:35-39, 2.1% at 15:45-49.
*Counts:* 18,000 fills a year (thesis: 8,000), inflated by October 2014. The double difference has an error of 1-1.5 bp: a line of 2 is just readable. *Repair:* orders live from cut-off + 2; comparison windows 15:47-15:49 and 15:37-15:39;
no order live in 15:45 or 15:50; mark at the closing print as well as the next open. My 3 at 2.5: worth pricing for what it teaches.

**PX-05 · busy leg at the twin's price: repair, 8.** Best ratio of tested number to new cost (LK64 loud leg 13.4, t 6.3, at 7.8). Inputs clean: the twin's print is a minute old, volume norms are from earlier sessions. *Objection:* count.
LK64 had 1,650 pairs a year with text peers at 2 deviations, about 750 at 2.5. "Loud over 1.5, quiet under 1.2" holds on 39% of pair-days past 2.5 (counted, April-June 2015): **about 300-450 fills, not 1,500.** *Repair:* main at **2** deviations (31% pass: 500 decisions,
some 750 with fills between the ticks); 2.5 and 3 are variants. A target in the busy leg must be fixed at the fill from the twin's price then. Control "S0 at equal depth" stands; dead under 3. My 10 at 3.

**PX-06 · locked bid: repair, 7.** *The proof looks ahead.* "Bids filled in the 60 minutes before the trigger" exist only in names that later touched -10%: they lose by construction. "Names that turned between -9 and -10%" are known only at the close: they win by construction.
The two biases pull opposite ways, so the difference means nothing. *Repair:* sort by the session's low **at the order minute**: -10.0 to -11.5% (locked) against -8.5 to -10.0% (not), same half hour, unit and age of the low.
*Counts:* 690 triggers, 31% fill: **215 a year**, not 280; 63% beyond rank 1000; median fill 16 minutes after the trigger, $20,000. TS60's first hour brings 41 of its 73, and the unfilled 69% are those that bounced without us. Error +/-17: judge
the story on the 60-minute mark, dead under 10 there. My 25 at 4.

**PX-07 · after the storm: keep, 7.** State known at 13:00, number behind it (7.6, t 7.4). *Objection:* PF6 traded a five-part score at the market, not S0's plain residual, and 32 clustered days a year leave S0 +/-3. Weight by day and show SPY's rises and falls apart. Run the same names by market order at 13:00 beside it, to learn whether the *order* adds anything. My 6 at 2.4.

**PX-08 · first fill is a probe: repair, 5.** *Objection:* the arms run on different clocks. A probe is *recovered* from the minute it returns, *unrecovered* only an hour after its fill. *Repair:* each side has its own probe; both arms trade only from fill + 60 minutes; compare within the same half hour. The sign is open: demand the same one in five of six years. My 3 at 2.2.

**PX-09 · free ledger: keep, 5.** Codable, and the rival (cell mean) is the right one. *Objection:* noise. A name gives perhaps 150 name-days a year; ten-minute residuals of 30 bp leave +/-2.5, against true differences of 1-2 inside a cell. Half-against-half
correlation can be computed *first*, without trading: stop there if under 0.1. Fills 17,000 a year. My 4 at 2.2.

**PX-10 · peers' veto: keep, 5.** Codable, 35,000 fills. *Objection:* LL43 priced the better anchor: most correlated peers 2.4, sector ETF 1.8, after 60 minutes. PF26's 11.0 against 2.6 is a difference of about 1.3 standard errors. Expect half a point to one. My 4.3 at 2.2.

**PX-11 · carry what hasn't come back: repair, 4.** *Objection:* the comparisons (PF23 6.8, PF6 11.7) carry *everything* bought at 13:00. The carried part here is exactly the losers that are still out, and TS90 tested those: **-0.2 overnight, 61,046 trades.** *Repair:* carry only when PF36's night
score, known before the cut-off, has the position's sign; otherwise the closing auction. My 4 at 2.7 for the whole trade, night share 0.5.

**PX-12 · beside the bank: keep, 6.** CF12: 14.3 in, -2.6 before the programme; the limit cuts 8.0 of cost to 2.5. The error with 2,100 fills in six years is near +/-2.5, so the line of 6 *can* be read. *Objection:* FL62's buyback companies earn 3.0, non-buyers 3.2; and the sell side has no number. Make buys the main variant (some 180 a year), sells a variant. The average price since the start needs a stated first day (session of the filing + 1). My 8 at 2.5.

**PX-13 · convertible hedgers: drop, 3.** I read the raw facts of 237 filers in ranks 1-1000 (mid-2015): 16 carry a convertible-debt tag, 11 are over 5% of market value. That's about **45 names, not 100**, some 3,200 fills a year, error +/-3 against a kill line of 2. A day of data work for an unreadable answer.

**PX-14 · days after the report: drop, 3.** No number supports it: news-day names fade worse (LL63 0.9 against 1.9), day two is nothing (EV19 0.3). About 2,400-3,500 fills a year, error +/-3.5, expected difference 3. A cut in PX-15's report answers it free.

**PX-15 · standard order: keep, 6.** Must run first. *Objection:* "tick under the half spread" is a price filter that cuts the big names LL77 liked best (only 32% of ranks 1-200 pass at midday, 18% after 15:45), while 7.1 came from there. So the filter may remove the edge with the tax: show ranks 1-200 with and without it.
I count about 11,000 fills. My 5 at 2.3.

## Order I would test

PX-15, PX-05, PX-02, PX-06, PX-12, PX-07, then PX-01 and PX-03 together, PX-04. PX-08 to PX-10 are cuts of PX-15: only if it clears 4 with equal day weights.

*Seen by accident:* a rule's docstring (`f216_gap_down.py`) quotes one result for 2012-2021. Not used; the CF11b numbers above are from the 2012-2017 table.
