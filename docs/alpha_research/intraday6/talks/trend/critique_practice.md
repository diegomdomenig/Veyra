# Trend: critique, lens PRACTICE

*2026-12-22. 2012-2017 only; no returns computed. Counts from `r3/events`, `events_more`, `days`, `bars1`, `bars5`, `call_clock`, `headline_numbers`; parents from the table and the rule code. "Noise" = standard error of the mean, from the parent's own gross / t, scaled to the new number of trades.*

**Four faults that run through the file**
1. **2018-2021 is not clean for the turned signs.** The note on EV60's "followed" variant (`f118_resting_after_event.py`) says it was added "after its result on 2012-2021". TR-01 says "only 2018-2021 can prove it": wrong, that window was part of the choice. The older rules were all run on 2012-2021.
2. **Units.** The conventions count a results day double. NE1 does that (threshold 2.0 raw), NE6 doesn't (1.5 raw). TR-04 quotes NE6's trade count but, read literally, asks for 3.0 raw.
3. **News feeds thin out.** In-session events in ranks 1-1000, 2012 to 2017: guidance stories without results 457, 359, 340, 143, 113, 78; 8-Ks with item 2.02 365 to 176; dividend raises of 10% or more 36 to 19. Six-year averages overstate what comes next.
4. **Kill numbers below the noise.** Several ideas die "under 5" or must beat a control by 5-15 with noise of 8-40.

---

**TR-01 Evening's extreme, in at the auction, out at ten. KEEP, 8.**
Code read: trigger known at 09:25, order in by 09:28, no look-ahead. I count 2,315 events (242, 480, 495, 360, 343, 395), on 99-153 days a year. Median opening auction $5-11M in ranks 1-500, $1.7-2.5M in 501-1000, $0.5-1.0M in 1001-1500, $0.24-0.45M in 1501-2000. $25,000 stays under 5% of it in 84% of events. 52% are shorts; 20% are gaps below -10%, legal in the opening cross because the lock starts with the session's prices. Borrow on such mornings isn't in our data.
*Objection:* sign chosen after the result, see 1. The patient exit saves at most 3 bp and fills when the move turns.
*Changes:* plain exit at 10:00 is the main form, patient exit a variant. Require $25,000 to be under 5% of the 20-day opening auction. Report longs and shorts apart. Control (b) must use the same window (open to 10:00); EV59's 10.9 runs to the close. Sober: 30 at 9.

**TR-02 The faders' surprise. REPAIR, 6.**
*Objection:* "over 3 units of residual move" and "reversal score beyond 1.5 deviations" are almost the same variable, so the control "same story, score neutral" is nearly empty. The score exists at fixed clock times for the cheap list, not at every mark for ranks 1-1000. The ten-minute condition is a coin toss by the pair's own count and halves the sample. EV3's noise was 16 bp on 673 trades; 600 trades here leave about 12-15, against an expected 10-15.
*Rule:* ranks 1-1000, 10:00-15:00, residual 30-minute move over 3 units, no story or 8-K since `pc`, then the first one; under half of the move in the last five minutes. Follow at stamp +5 at market, auction. No score, no hold condition (both as cuts). About 268 a year. Control: same move, no story, same clock. Sober: 10 at 7.

**TR-03 The number at noon. REPAIR, 7.**
*Objection:* the sign can't be coded as written. "Against the old outlook" isn't stored; only about 100 of 415 in-session guidance stories a year have a parsed outlook figure, about 72 with the estimate beside it. Raises of 10% or more: 33 a year where the size is known (a fifth of all raises have none), not 60. The feed fades (fault 3): 130 a year is an average, 2017 would give perhaps 50. EV62 enters at burst +5, so +10 loses part of the 26.
*Rule:* three signs only: results = EPS against the year before from the release; guidance = outlook figure against the estimate printed in the same headline; dividend = raise or cut by tag, size known and 10% or more. No figure, no trade. Enter at +5 after the later of item and burst, out in the auction (main, saves half a wide spread); +60 as variant. Report by year and by class. Sober: 18 at 9, 70 a year.

**TR-04 The call sandwich. REPAIR, 7.**
Counted: 785 calls a year in ranks 501-2000 start 10:30-14:00 with a time public before the open (244 of them in 501-1000). At NE6's hit rate, 1.5 raw units give about 270, the file's number.
*Objection:* the clock check kills the trade without selecting. Volume doubles in the three minutes after the printed start in 14-16% of calls, and in 13% at a placebo 20 minutes earlier (2013, 2016). As a filter it keeps about 40 trades a year, nearly at random. Cost: midday spreads are 6 / 9.5 / 15.5 in the three size groups, wider on results days.
*Rule:* as written, without the clock check, threshold 1.5 raw units (NE6's), stay if the call's own 45-minute move has our sign. Report ranks 501-1000, 1001-1500, 1501-2000 apart. Noise about 5.5, so 20 is visible. Sober: 20 at 15.

**TR-05 Sell the return to the VWAP. REPAIR, 5.**
Count confirmed: 1,500 openings 8% down (ranks 1-1000, over $10, news). **68% opened 10% or more down**, so they are locked: a market short is illegal, only the resting offer works. The file misses this, its best argument.
*Objection:* 447 fills with noise of 12-20 bp can't tell 15 from 0, and "dead under 5" means nothing. Filled names are those that bounced.
*Rule:* same order, openings 5% or more down (269 a year more between 5 and 8%), from 09:45. Compare with *all* names of the trigger from 10:00 to the close, filled or not: the fill must keep at least half of their fall. Test as the add-on to NE68, not as a book. Sober: 10 at 3, about 150 a year.

**TR-06 The noon entry. REPAIR, 4.**
*Objection:* five conditions on a parent with t 2.5 that loses in the next size group. The "remaining turnover" table (own event days, four-report minimum, fallback, ratio) is a free parameter in disguise. 600 trades, noise about 8, expected 10. TS42 has no row in the results table, so its "nothing" can't be checked.
*Rule:* PF44's trigger, ranks 1-500; at 12:00 the price is on the first move's side of the open and of the VWAP; follow, auction. Remaining turnover as a sort in halves, nothing else. Control: 3-5 times volume. Sober: 6 at 5, 150 a year.

**TR-07 Companies whose calls are listened to. REPAIR, 4.**
*Objection:* eight earlier reports need five-minute volume and call times, both on disk from 2011, so 2012 is almost all group mean. The decisive cell (top third, ranks 1-1000) has about 110 trades a year; at NE1's 250 bp per trade the noise is 10, the kill line 8.
*Rule:* don't cut in thirds. Weight NE1's trades by the shrunken trait (0.5 to 1.5) and ask whether weighted beats unweighted; start 2013. Sober: 18 at 10.

**TR-08 The peers nod. KEEP, 7.**
All inputs known at `c`+45, the peer code exists, the mechanism is clear.
*Objection:* 24 is a wish. The difference nod against no nod has noise of about 8, so "5 more" can't kill it. In season close peers often report within days, which makes them noisy jurors.
*Changes:* at least two of three peers with a price and no results in three sessions, otherwise no jury (report how many). Kill: nod minus no-nod at or below zero, or random industry peers do as well. Report ranks 1-1000. Sober: 20 at 10, 200-250 a year.

**TR-09 The price fixed tonight. DROP, 3.**
*Objection:* the 339 launches were counted by knowing that a price came the next evening; at 09:25 nobody knows it. 28 a year means noise of about 40, while the test asks for +15 over a control of 46. Tight borrow, new parser, both ends in auctions.
Keep it as a label on NE68 / CF11's control ("launch without price"), no parser.

**TR-10 The Chair on stage. REPAIR, 7.**
*Objection:* "take the largest" throws away the only power there is: SPY had 13 trades, the seven funds 102 on 13-20 days.
*Rule:* 14:00 statement with a conference at 14:30. Each of the seven funds whose 14:00-14:30 move is over 1.5 units: follow at 14:30, out 15:15 at market, equal weights, **one bet a day**. The largest fund as variant. Without testimonies. 2018-2021 has about 27 scheduled days, more than the whole sample so far: cheap, decisive. The sign is turned here too, so fault 1 applies. Sober: 15 at 2.

**TR-11 The index's afternoon through laggards. REPAIR, 6.**
Days with SPY beyond 1.5 units at 15:30: 26, 29, 37, 41, 31, 29.
*Objection:* the market part is overstated. TS2's 4.8 / 8.7 comes from ten ETFs, sector funds included; in SPY, QQQ, IWM the same rule gives 3.5 beyond 1.5 sigma and 5.6 beyond 2 (FL1). Times beta 1.3 that is 5-7, not 10. Laggards on a big day are full of names with bad news, which don't come back. FL2's whole basket (5.1 at 6.7) is a nearer relative than the file says.
*Rule:* as written, plus no results or story since `pc`. Score two numbers: the whole ticket, and the ticket less beta x SPY over the same half hour. Only the second is new; dead if it is under 1.5. Sober: 7 at 2.1.

**TR-12 The index's last half hour at half the cost. KEEP, 6.**
137 days a year beyond 0.5 units in SPY; three funds, about 400 tickets, one bet. FL1 at 0.5 sigma: 2.2 (t 3.4); from 15:45 alone 2.4, so much of it falls in the last minutes and an exit at 15:58 gives some back.
*Changes:* cost 0.5 (SPY) to 1.0 (QQQ, IWM); test auction and 15:58 exits side by side and keep the better *net*. The hedge advice is book-keeping. Sober: 2.2 at 0.9.

**TR-13 Bond day. REPAIR, 6.**
TLT beyond 1 unit at 11:00: 69, 70, 74, 95, 73, 71 days; beyond 1.5: 26-41, on average 31, not 40.
*Objection:* a control that won among 3,238 variants. At 1.5 units six years give 185 trades and noise of 3 against an expected 5; the exit at 15:00 is a second untested choice.
*Rule:* 1 unit, exit 15:58 at market (cost about 1 instead of 2). Variants: exit 15:00; rising yields only. Fault 1 applies. Sober: 4 at 1, 75 a year.

**TR-14 Investor day with a number. DROP, 2.**
35 a year, 5-8 expected at 5, and the file itself says large companies pay 4.7 for a live call. Noise over six years is larger than the whole gain.

---

**Order I would test:** TR-01, TR-10, TR-08 with TR-07 as its weight, TR-04, TR-03, TR-12 with TR-11, TR-13, TR-02, TR-05, TR-06.