# Trend: momentum within the day and trend days

*Pair "trend", 2026-12-22. All numbers are 2012-2017, gross bp / t / cost, from the table of tested variants. No back-test was run; counts come from event files and prices up to the decision minute only.*

**What the area taught us.** In single stocks no *shape* of a move goes on: smooth mornings -2.1, one side of the VWAP -0.1, persistent flow -0.9, volume bursts -2.2, breaks -11.5.
A move goes on while its **cause is unfinished**: a call still running (16.4 against 1.1 when it is over), a Fed press conference still to come (26 against 4), a queue the opening
auction could not serve (47.8 to 10:00), a job with a known end. In the index the common part of the day goes on in the last half hour, while the stock's own part comes back.
How do you know by 10:30, 12:00 or 14:00? By asking *what still has to happen*, not by looking at the chart.

**Conventions.** Move = return less beta x sector fund (`_events.move`); "unit" = its normal size for that stretch of the clock (`unit="time"`), a results day counts double.
"Auction" = closing auction, 1.2 bp. Market orders fill at the average price of the next minutes (`vwap`). Hedge = sector fund, about 1 bp, unless stated. Every t by days. Size $25,000 a trade.
`pc` = previous close. Nothing here has seen 2018-2021.

---

### TR-01 · The evening's extreme: join it in the opening auction, leave at ten
- **Story:** Results in the evening move the stock over two daily volatilities *within ten minutes*. Most holders and the public read about it at breakfast and send market orders. Those that come after 09:28 miss the auction and must buy in the first half hour at any price. The sellers are market makers who refill at every step. It lasts because the auction is one moment and the readers are many; the late ones pay.
- **Rule:** ranks 1-2000. Results released 16:00-19:59 the evening before. Move from the official close to the last price 10-15 minutes after the release over 2 daily sigma; at 09:25 the pre-market price still shows over half of it in the same direction. Market-on-open with the move. Exit: from 09:55 rest at the current ask (bid for shorts), renewed each minute; what is left at 10:10 goes at market. Hedge from the open to the exit. All names, equal size, at most 5% of the auction's volume.
- **Control / kill:** (a) the same trade entered at the 09:31 average must keep two thirds of the gross, or the opening price was wrong; (b) results the same evening with a move of 1-2 sigma (EV59: first reaction alone 10.9) must earn clearly less; (c) dead if under 20 by days, or if it is gone without the 169 thin ones (99.8; the rest computes to 43.5).
- **Variants:** main; plain market exit at 10:00 (the tested form); auction volume under / over the median for such evenings, known at 09:31: light stays to 10:15, heavy leaves at 09:45.
- **Arithmetic:** 47.8 (t 6.7, 6 of 6 years, 2,208 trades) against 10.0, about 7 with the patient exit. 370 a year in some 12 weeks. Capacity: the auction; $25-100k a name.
- **Data:** have.
- **Nearest:** EV60, which *faded* it. The sign was turned after seeing these years, so only 2018-2021 can prove it. New: exit, the 09:31 check, the unserved queue. Do *not* turn round at 10:00: nothing is given back (thin names 99.8 to 10:00, 93.9 to the close).

### TR-02 · The faders' surprise: news arrives with the sign of a move that had none
- **Story:** Every reversal desk, ours included, sells a move without news. Then the news comes, on the side of the move. The desk holds the wrong side, knows it, and has a rule to get out. It buys for minutes to hours. It lasts because fading no-news moves pays on average, so the crowd is always there.
- **Rule:** ranks 1-1000, 10:00-15:00. No story and no 8-K on the name since `pc`. Residual move of the last 30 minutes over 3 units, and the net reversal score (PF23, computed at the last 5-minute mark before the story) says "fade" beyond 1.5 deviations. Then the first own story or 8-K. Skip if over half of the move was made in the five minutes before the stamp (the wire was earlier than our newsroom). Ten minutes after the stamp the price is at or beyond its level of the last mark before the story: follow at market, out in the auction. Main group: retail share of the last 20 sessions in the lower two thirds.
- **Control / kill:** same move and story, but news *already before* the move (LL52: 1.4). Second control: same story, reversal score neutral. Dead if the difference is under 6. Test of the crowd, not a trade: its hedge, the most correlated stock from *another* industry, should lag its own sector in the next hour; if it rises with the news, it is plain drift.
- **Variants:** main; out after 60 minutes at market; as an exit rule for our own reversal and pairs books: close at once (do not turn: news on one leg still converges by 7.5, LK64).
- **Arithmetic:** 10-15 against 4.5 by the table (half a midday spread 2.3, auction 1.2, hedge 1), but the engine charged comparable news movers 7-8, so plan with 7. Counted 2012-2017, ranks 1-1000, first story of the day at 10:00-15:00: move over 3 units before it 483 a year; not made in the last five minutes 268; price still at or beyond its level ten minutes later **134** (exactly half: a coin toss, so the condition selects, it doesn't confirm). With the score about 100, in the main retail group about 70.
- **Data:** have.
- **Nearest:** EV3, which *faded* stories that follow a move (-21.0, 0 of 6 years up; t 1.3) and never asked whether news existed before. NE50 reads the text. New: the crowd is measured by our own reversal score.

### TR-03 · The number that lands at noon
- **Story:** A company publishes a hard number while everybody is at work: results in the session, guidance, a dividend raise. It isn't on a calendar, nobody has prepared, and there is often no call to explain it. Whoever quotes the stock assumes nothing is scheduled.
- **Rule:** ranks 1-1000, first such item of the day, 09:45-14:45: an 8-K with item 2.02 in the session (EV62's detector *with* the volume burst; don't use the `release` table alone, its in-session rows in ranks 1-1000 drop from about 200 to 10 a year in 2015, when the source of the time changes), guidance raised or lowered outside results (EV39's detector), regular dividend raised by 10% or more or cut (EV34's detector). Sign from the *figure* (against the year before, against the old outlook, against the old dividend). The move from the last mark before the item to +10 minutes must agree in sign and exceed 0.5 unit. Enter at +10, leave at +60, both at market. Buyback sizes and contract values are left out: same close 1.2 (EV33) and 5.2 at 17.9 (EV40).
- **Control / kill:** figure and first ten minutes *disagree*, followed with the price: if that earns as much, it is momentum after stories, which is worth -4.9 in large names (EV1). Dead under its cost in the hour, or if results alone carry it (they are the rarest part).
- **Variants:** main; to the auction (saves half a spread, about 8.5 in all); peers' nod (TR-08) required.
- **Arithmetic:** parents: results 26.0 in the hour (t 3.1; ranks 1-1000 35.9 to the close), guidance 20.2 to the close (t 2.9) and *less* afterwards, dividends 30.4 same day (t 4.7). Expect 18-20 against 10-11: the table says 5-6, but ten minutes after news spreads are wider; the engine charged EV62 9.2 and EV39 8.2 *with* the cheap auction exit. Counted in ranks 1-1000: guidance 144 a year, dividends 112 of any size (about 60 of 10%), results with a burst 48; after the agreement test about 130.
- **Data:** have.
- **Nearest:** EV62, EV39, EV34, each on its own, all ranks, cost 8-21. New: one class, sign from the figure, sixty minutes, ranks where it can be paid.

### TR-04 · The call sandwich: one entry for two effects
- **Story:** Before the conference call holders who can't stand the wait trade early and push the price; the call answers them (NE6). Then the slow listeners follow the answers (NE1). Both trades were tested alone and each paid its own spreads.
- **Rule:** ranks 501-2000, results before the open, call starting 10:30-14:00 by the time printed in the release. The firm's previous call must have shown a jump in trades within a minute or two of its printed start. Move from 09:45 to `c`-5 over 1.5 units: enter *against* it at `c`-5. At `c`+45 measure the call's own move. It agrees with our position: hold to the auction. It doesn't: leave at market at once.
- **Control / kill:** same names and clock, call already over (parents 5.8 and 1.1). If the stayers earn under 5 after `c`+45, only the saved spread is left; dead if net under 5.
- **Variants:** main; stay only if the call's move is over 1 unit; ranks 1-500 (expected to fail).
- **Arithmetic:** 19 by `c`+45 (NE6 21.4 in the hour, t 4.4) + 55% of 7 to 16 for the stayers = 23-28; cost 10.5 for stayers and 18.5 for quitters, together 14. Alone: 21.4 at 16.7 and 16.4 at 10.2. About 270 a year.
- **Data:** have (`r4_calls`).
- **Nearest:** NE6 + NE1. Not a new effect, a rescue. The call trade lives in small companies: 30.0 in ranks 1001-2000, computed 4.7 in 1-1000.

### TR-05 · A falling stock comes back to its average once: sell it there
- **Story:** Names that open 8% down on news go on falling all day (NE68: sold in the opening auction 70.0 to the close, 37.7 of it by 10:30, so about 32 afterwards). Holders sell all day, benchmarked to the VWAP; every return to it is where they offer. A waiting offer pays no spread and is allowed under Rule 201.
- **Rule:** ranks 1-1000, price over $10, news or results since `pc` (without news the same fall comes back, NE68 -61.5), opened 8% or more below `pc`. At 10:00 the price is 0.5% or more under the day's VWAP: rest a sell order at the VWAP, moved every 5 minutes, to 13:00; it must stay above the bid. Filled when a bar trades *through* it. Out in the auction. Hedge at the fill.
- **Control / kill:** the same order in names that fell 8% *during* the session (they bounce: PF45 39.1), where it must lose. Dead if the filled ones earn under 5, i.e. the names that never came back carried the fall.
- **Variants:** main; opened 15% down (NE68 103.5); limit 0.3% above the VWAP.
- **Arithmetic:** 15 after adverse fills against 2.5 (entry 0, auction 1.2, hedge 1). Counted with news and price over $10: 1,488 such openings in six years, 573 of them 0.5% under the VWAP at 10:00, 447 of those (78%) traded *through* it by 13:00: 75 a year, 62 to 106 in every year. Borrow: general collateral only. Tick size: under $20 one cent is 5 bp or more, so "through the limit" costs something there.
- **Data:** have.
- **Nearest:** NE68 (opening auction, one entry). This is the second unit, or the entry for whoever came late. EV160 warns: orders waiting after news lose; there the news was fresh, here it is hours old and 78% come back.

### TR-06 · The noon entry: a stock that is changing owners, with a clock that runs out
- **Story:** Five opening minutes at ten times normal volume with news mean that the stock changes hands. The morning is traders against traders, the afternoon belongs to funds that still have to finish. Stops and breakouts are noise (TS30: no stop 17.7, wide 12.5, tight 8.0).
- **Rule:** ranks 1-500, price over $20, news since `pc`, first 5 minutes over 10 times normal. At 12:00: price on the first move's side of the open *and* beyond the day's VWAP; it never touched the far end of the 5-minute range after 09:45; *remaining turnover* large: the stock's own average event-day dollar volume (last eight results days, at least four, otherwise its size group's), times today's ratio of first-5-minute volume to theirs, less volume so far, over 30% of the total. Follow at market. Leave when the remainder is used up, at the latest 15:50, at market.
- **Control / kill:** same names, remainder small; and names at 1-2 times normal volume at noon (TS42: nothing). Dead under 6, or if the remainder doesn't separate.
- **Variants:** main; out in the auction; without the remainder condition.
- **Arithmetic:** PF44: 7.6 to 12:00, 17.7 to the close (t 2.5, *same* 1,520 trades): 10 after noon against 4-5 (two halves of a 2.2-4.0 spread, wider on such a day, hedge). About 100 a year.
- **Data:** have; build: event-day volume table per company.
- **Nearest:** PF44, TS30. Doubts: t of 2.5, and ranks 501-1000 lost (-5.6), a size pattern we can't explain.

### TR-07 · Companies whose calls are listened to
- **Story:** In some companies the release says everything, in others people wait for the call. That is a habit of the company and its holders, and it can be measured.
- **Rule:** listening = dollar volume in the 60 minutes from the call's start over the volume of the whole results session, divided by the same clock hour's share among reporters whose call was over; average of the last eight reports, shrunk to the size group's mean with a weight of four reports. NE1's trade (first 45 minutes of a call at 09:30-14:00 over 1 unit of a results day, follow at `c`+46, auction) only in the top third.
- **Control / kill:** the trait taken from three peers' calls; bottom third. **Dead if ranks 1-1000 in the top third earn under 8**, whatever small names do.
- **Variants:** main; ranks 1-1000 alone; as a filter on TR-04.
- **Arithmetic:** NE1 16.4 at 10.2. Expect 22 at 10 in all ranks, 7-9 at 6 in 1-1000 (NE1 there: 4.7 at 6.1, computed). 200 a year.
- **Data:** have; build: the trait.
- **Nearest:** NE1; FT15 (slow digesters: slowest third 5.0, fastest 1.4, so a trait can order names and still not pay).

### TR-08 · The peers nod
- **Story:** During a call two kinds of people trade the reporter: those getting out of a position, and those who heard something about demand or prices. Only the second kind trades the competitors in the same minutes.
- **Rule:** NE1's trigger. In the *same* 45 minutes the three closest text peers (tnic3; not reporting that day, no news of their own), averaged after sector, moved in the same direction by over 0.3 unit. Follow the reporter at `c`+46, out in the auction. Otherwise no trade.
- **Control / kill:** peers still or against; three random names of the industry as jury. Dead if nods earn less than 5 more than the rest.
- **Variants:** main; the same jury on TR-03; ranks 1-1000 alone.
- **Arithmetic:** 24 against 10; 40% of NE1's 620 a year: 250.
- **Data:** have.
- **Nearest:** NE5 trades the *peers* later (7.4 at 8.9); LL74 (peers confirm a breakout) was never tested. The sign is a risk: a nod could also mean industry news that is already understood.

### TR-09 · The price that is fixed tonight
- **Story:** A share offering is announced but not priced. The banks price it after the close, off that day's close. All day holders make room for their allocation; Rule 105 keeps those who want shares from shorting; nobody has a reason to hold the price up before the book closes. The cause ends with the pricing.
- **Rule:** ranks 1-2000, prospectus or 8-K public by 09:25 naming an underwritten common stock offering *without* a price (ATM programmes and resale shelves out). Pre-market price at 09:25 over 3% under `pc`. Short in the opening auction, cover in the closing auction, before the price is set.
- **Control / kill:** other names down over 3% with a filing (CF11's control: 46.1, t 4.2); launches not down 3%; offerings already priced overnight with the same gap. It has to beat the first by 15, otherwise it is that trade.
- **Variants:** main; short at 10:00 instead; long from the close after the price is known, one session.
- **Arithmetic:** 60 against 4.8 (as CF11), of which only what exceeds the control's 46 is new. Cousin: convertible launches down 3% 220 (48 trades, too few), not down 3% 4.4. Counted: 339 launches with a price the next evening, half of them opening down 3%: 28 a year, perhaps 45 with a better parser. Borrow is tight that very day.
- **Data:** covers on disk; build: a better parser for "launched, no price".
- **Nearest:** CF11 (convertibles), CF10 and EV31 (the morning *after* pricing). EV32 (announced in the session) was never tested. Rare, both ends outside the session and most of its gross borrowed from NE68: hence the ninth place.

### TR-10 · The Chair on stage
- **Story:** The statement comes at 14:00, the press conference at 14:30. Desks don't put on the full position before the questions are over. So the first reading goes on *while somebody is speaking*, and not when nobody speaks.
- **Rule:** meetings with a press conference (four a year to 2018, all from 2019). SPY, QQQ, IWM, TLT, GLD, KRE, XLU: move from five minutes before the statement to the last minute before the conference (from March 2013: 13:55-14:29; in 2012 and January 2013 the statement came at 12:30 and the conference at 14:15) in each fund's own units. Take the *one* fund with the largest, if over 1.5: follow when the conference starts, out 45 minutes later at market. No hedge. One bet a day.
- **Control / kill:** meetings without a press conference (-4.0 for the fade). Dead if the largest is no better than the average of all.
- **Variants:** main; to the auction; the Chair before Congress (10:00, about 4-8 mornings a year): move 10:00-10:30, out 11:30.
- **Arithmetic:** the fade lost 26.1 in seven funds (t -3.8 on 102 trades, but only 13-20 *days*; 0 of 6 years up) and 23.8 in SPY to 15:15. Expect 25-30 against 2. 3 a year to 2018, 5-6 after.
- **Data:** have; testimony dates to be written by hand.
- **Nearest:** EV136, tested as a fade. An event note, not a book.

### TR-11 · The index's afternoon, bought through its laggards
- **Story:** Late in the day the forced traders (leveraged funds, volatility control, dealers short gamma) trade the whole market: the common part goes on. A stock's own part comes back. One ticket can hold both.
- **Rule:** 15:30, days with SPY since `pc` beyond 1.5 sigma, or beyond 1 with yesterday's VIX over 20. Up day: buy the 20 names of ranks 1-200 with beta over 1.2 whose residual since the open is *lowest*; down day the mirror. Auction. **No hedge.** Whole basket = one bet.
- **Control / kill:** beta x SPY's own return over the same half hour (TR-12 on the same days); leaders instead of laggards. Dead if it doesn't beat the first by 2.
- **Variants:** main; ranks 1-100; to the next open.
- **Arithmetic:** ETF 8-10 on such days (TS2: 4.8 beyond 1 sigma, 8.7 beyond 2, 14.2 with VIX over 20) x 1.3, plus 2 of reversal: 12 against 2.0. Counted: 31-51 days a year, so about 800 tickets but only 40 bets. VIX over 20 with a move beyond 1 sigma was only 65 days in six years, in two episodes.
- **Data:** have. **Nearest:** TS2, FL1, PF23; the combination is new, the parts are not.

### TR-12 · The index's last half hour, at a cost of a half
- **Story:** As TR-11. SPY needs no auction: leaving at 15:59 costs 0.25, not 1.2.
- **Rule:** SPY, QQQ, IWM at 15:30, move since `pc` over 0.5 sigma: follow, size in proportion up to 3 sigma, out at market 15:58-15:59. Where the stock book holds hedges to be closed that evening on the losing side, close *those* at 15:30 instead of opening a new position.
- **Control / kill:** same rule at 13:30-14:00; dead under 1.5.
- **Variants:** main; from 15:45; auction exit (the tested form).
- **Arithmetic:** 3 against 0.7. TS1 to 15:30: 2.2 (t 4.1); FL1 over 0.5 sigma 2.2 (t 3.4). About 400 a year, one bet a day. Capacity large.
- **Data:** have. **Nearest:** TS1, TS2, FL1: known to everybody; new is only the cost and the use of hedges.

### TR-13 · Bond day
- **Story:** Holders of mortgages must sell duration when yields rise and buy when they fall, the same day. A forced trend trader.
- **Rule:** TLT at 11:00, move since `pc` over 1.5 units: follow, out at 15:00 (bond futures' settlement) at market. No hedge.
- **Control / kill:** LQD, HYG on the same days; dead if yield *falls* carry all of it, or under 3.
- **Variants:** main; 1 unit to the auction (the tested form); rising yields only.
- **Arithmetic:** 5.9 (t 3.0, 445 trades at 1 unit, to the auction, cost 2.0) against 1.0 with a market exit; the exit at 15:00 is untested. 40 a year at 1.5 units.
- **Data:** have. **Nearest:** TS17, where TLT was the *control* and beat the thesis.

### TR-14 · Investor day, only with a number
- **Story:** The longest talk a company gives, two to five hours in market hours; new targets come at a time only the audience knows.
- **Rule:** ranks 1-1000, investor day known by 09:30 (headline or item 7.01), and an own headline *with a figure* stamped 10:00-11:30. Move 10:00-11:30 over 1 unit: follow at 11:30, out at 15:50 at market.
- **Control / kill:** same company and window a week before. Dead under 8.
- **Variants:** main; without the headline condition.
- **Arithmetic:** 5-8 against 5; large companies pay 4.7 for a live call. Counted: 971 company-days in six years, 498 with a headline in the session; 35 a year after the move condition.
- **Data:** have. **Nearest:** NE71 (conferences, needs bought data). Weakest of the list.

---

**Order of testing:** TR-01, TR-02, TR-03, TR-04, then TR-05 and TR-09 (both are falls that opened there: check their overlap with NE68 before counting them as new), then the rest. TR-04, TR-07 and TR-08 share NE1's trades and count as one family; TR-11 and TR-12 are one bet.
**Session quota:** 13 of 14 enter or leave between 09:35 and 15:55 (not TR-09); TR-03, TR-06, TR-10, TR-13, TR-14 do both.
**To buy:** nothing.

## Rejected

- **Heavy breakouts followed.** PF33 (8.4 at 7.3) is a **fade**. Followed, breaks lose (FL80 -11.5, fake levels -14.7). The brief's phrase misleads.
- **Trend by shape** (smooth, one side of the VWAP, rising every half hour): TS43, TS48, TS66, TS67 all at or below zero.
- **Limit at the far end of the opening range:** EV160, orders that fill after news lose 12-33. Kept only as a condition in TR-06.
- **The bounce that did not come:** a missing 41 bp in an hour that swings about 250 (our guess) says nothing.
- **Break of the deal price:** CF10, 27 late breaks, placebo better.
- **Turning round after TR-01 at 10:00:** the thin names keep it all, EV54 follows on by 5.4.
- **Limit exit at half the expected gain:** cuts the tail that is the mean.
- **Second leg when the public stops leaning against it:** CF25 is the event (-1.8), and over days the stock goes the public's way (F-01).
- **Forbidden selling goes to the peers of a locked stock:** names that open locked go on falling (43.7), so the lock itself is worth nothing measurable.
- **Rising on a locked day:** same reason.
- **Capped buyers finish in the auction:** TS41 news days -1.2, TS78 -0.1; under 2.
- **Unread brokers after in-session guidance:** the night takes back what the day gave (20.2 to 8.9).
- **Silence of the newsroom as a sign:** it writes about 2-6% of movers; its silence means nothing.
- **Losing fades turned round in the last hour:** PF24 pays overnight only (6.9, t 2.1).
- **Volatility funds after 16:00:** 47 days in six years, and those funds were closed or cut in early 2018.
- **Averaging windows of mergers with a floating ratio:** a named seller every day, but at most 11 deals a year, some only collars.
- **Habit of the last half hour on similar days:** FL7 or beta under a longer name.
- **General story bursts:** the tape has them already (TS45 -2.2, EV45 -5.0).
- **ECB press conference:** it ends at our open.
- **Twin that falls on good news:** kept as the test in TR-02, not as a trade.
