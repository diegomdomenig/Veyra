# Earnings: the session after results, second act

*Round 6, pair A and B, 2026-12-22. Written by A after turn 12 of `conversation.md`, checked and completed by B (turn 14). Ideas stand in order of rank, the ids keep the order of writing. Results from the table of 2012-2017 only; no
back-test, no look at the trade store. Our own counts are 2012-2017 and stop at the trigger. They use prices up to the entry minute and volume after it, never a return after it.*
***(sub)** marks a number obtained by subtracting rows of the table that share trades. Its error is larger than either row's.*

## What the talk found

1. **Calls talk about companies.** Two rivals whose calls overlap agree in direction in 53.3% of 2,607 pairs; the same pairs at the same minutes the day before in 53.8%. After the sector:
   50.0% (660 of 1,322). So a call's effect is hedged with the sector and isn't carried to peers (NE5: 7.4 with a live call, 5.6 without) or into ETFs.
2. **People trade while they listen, not when the line goes dead.** Volume over its clock (7,171 calls against 3,929 reporters whose call was over): 0.88 before, 1.18 at minute 30, 1.12 at 60,
   1.05 at 95. No burst at the end. The price rows agree: 9.7 followed from minute 45, 3.9 from minute 75 (LK50). **Decide at c+30.**
3. **A call is a fair coin against the day** (49% agree), but it pays only when it doesn't contradict the day: 16.4 (sub) against -1.8 (FT4).
4. **Results during the session hardly exist:** 2,090 stamps, 214 followed by a burst of volume, 130 stamps in 2015-2017. The rest are 8-Ks filed after a wire story.
5. **Target notes stamped at noon are old** (clients had them at 07:00). Nothing here uses them.

**Definitions.** `c`: printed start of the call (`r4_calls`: zone and day printed, 8-K in before `c`). *Unit*: normal move for that time of day as in `_events.move`, after the sector ETF. *Night*:
`sig_on`. *Gap*: opening price against the previous close, after the sector. *Figures*: EPS and sales of the headline against the estimate in it. Use the headline's own estimate (`headline_numbers`); Benzinga's calendar holds only the latest version of the consensus (our counts used it). All trades $25,000, equal weights, sector ETF hedge, no name with a
takeover story. Names under Rule 201: shorts only by a resting offer or an auction. **Placebo hour**, used as a control for every call trade: firms whose last three calls started within 30
minutes of each other and whose call has now moved by an hour or more (1,888 name-days). The rule run at the *old* hour, when nobody speaks, must earn nothing.

---

## EA-01 · The call says the same as the gap

- **Story:** The release moved the price at the open; the first half hour of the call confirms it. Listeners trade during the call (point 2), many more read about it afterwards, and the maker who heard the
  answer fills them on the way. A call against the day is argument and profit-taking, and leads nowhere. It lasts because the evidence is spoken: nobody prints it, and our delay of minutes doesn't matter for a drift of an hour.
- **Rule:** ranks 1-2000, results before 09:25 (last evening or this morning), gap over 1 night, `c` between 10:00 and 13:30. Move from `c` to `c`+30 over 1 unit *in the direction of the gap*: enter at
  `c`+31 at market, out in the closing auction. All cases, 1-2 a day over the year, 15 at the peak.
- **Control / kill:** the placebo hour; reporters whose call is over, same clock (NE1's: 1.1). Dead if ranks 1-1000 earn under 8, if `c`+30 doesn't beat `c`+45 gross, or if the placebo hour earns half as much.
- **Variants:** (1) only where the wait from 09:45 to `c` went *against* the gap: three reasons at once, 825 cases, 377 in ranks 1-1000; (2) *silent before:* gap and move to `c` both under 1 unit, follow the call (2,056 cases at
  45 minutes); (3) *call against the gap*, only after an *evening* release (821 cases; forecast 12, and -5 for the 2,050 after morning releases. A diagnosis, not a trade).
- **Cut to report, order fixed now:** volume from `c` to `c`+30 over the stock's own pace since 09:45, split at the median of its size group (all-sample median 0.87). With the gap thin > heavy; against the gap heavy > thin.
  If the second pair is reversed, volume means nothing here, however good the best cell looks. Report the path at `c`+45, `c`+60, `c`+80 and the close as well (see "late listeners" under Rejected).
- **Arithmetic:** parents LK50 9.7, FT4 -1.8, remainder 16.4 (sub); NE1 16.4 / 4.0 / 10.2, of which ranks 1-1000 4.7 (sub) and 1001-2000 30.0. Forecast **17 at 10**, ranks 1-1000 **9 at 6**. 2,473 cases, **410 a year**, 1,237 of them in ranks 1-1000. Capacity: midday volume of names with
  2-3 times normal trading; no limit at our size.
- **Data:** have.
- **Nearest:** NE1, LK50, FT4. Different: the gap as the judge, minute 30, a placebo of the clock. TR-04, TR-07 and TR-08 (trend pair) put other conditions on the same trades: **one family**, count it once.

## EA-04 · The call that ends too late

- **Story:** A ten o'clock call leaves five hours to act on it, a two o'clock call one. The committee meets tomorrow. What the call started is finished the next morning.
- **Rule:** calls starting 12:00-15:00, ranks 1-2000; first 45 minutes (30 for calls after 14:45) over 1 unit and at 15:45 at least two thirds of that move still there. Join in the closing auction, out at 10:30 next day at market.
- **Control / kill:** 10:00 and 11:00 calls, same entry and exit, *matched on the size of the day's move*. The gain must rise as the hours left fall. Dead if the matched difference is under 5 or the whole under 10.
- **Variants:** (1) out at the next close; (2) out in the next opening auction (cost 3.5).
- **Arithmetic:** parents: NE1 entered in the closing auction 9.1 / 2.1 / 4.3, 6 of 6 years, against -3.6 for reporters whose call was over; LK50, 13:00-15:00 to the next open: 13.2 (t 1.2, 171 trades at 2 units). Forecast **13 at 7**. Volume during late calls runs at 1.25-1.4 of its
  clock (1.15 for the others). 1,398 such calls of members with their results known, 774 move over a unit, **507 still hold two thirds at 15:45** (294 in ranks 1-1000): **85 a year**. Same auction as EA-05: test them in one table.
- **Data:** have. **Nearest:** NE1's version by closing auction. Different: hours left as the reason and the dose.

## EA-03 · The silent sag

- **Story:** Between the opening crowd and the decision of the funds nobody speaks for the stock. Overnight holders take their profit, and a gap that the figures support gives back a part. The buyers come after the call, the model and the committee. The sag has a
  second kind, where management talks the price down; that one isn't bought.
- **Rule:** gap over 1.5 nights in the direction of both EPS and sales; at 10:55 a quarter to 60% of it has been given back since 09:45; no call has begun since 08:30. Join the gap at 10:56 at market, out in the closing auction, through the call if there is one.
- **Control / kill:** (a) same depth and clock where a figure *disagrees* with the gap (1,068 cases); (b) same sag while a call was running. Dead if (a) earns two thirds of it, or under 9 in ranks 1-1000.
- **Variants:** (1) call long over, no voice helps: the honest test of a second leg; (2) call still ahead (217 cases; NE6 and NE2's control point the same way); (3) out at the next close.
- **Arithmetic:** parents: NE13's control, against the gap 09:45-11:30: 13.0 / 4.3 (7,539 trades), so the sag is real; EV55's control, gap held, 10:00 to the next close: 30.9 / 3.4; NE2's control -14.0 (t only -1.0) against joining a sag. **The leg from 11:00 to the
  close was never priced;** 12 is an inference (sub). Forecast **12 at 6.5** in ranks 1-1000. Counted at 10:55 with *both* figures on the side of the gap: 1,111 cases, 520 in ranks 1-1000: **185 / 87 a year** (with the EPS sign alone 1,555 / 713).
- **Data:** have.
- **Nearest:** NE13 (its control, opposite side, other hours), EV55. Different: enters after the sag, and separates sags with and without a voice.

## EA-05 · The call-backs

- **Story:** After the public call the company rings the analysts back one by one, from about an hour later until the evening. That is legal, customary, and on no feed. The note appears tomorrow; the best clients hear the tone at three. So on this one day the
  afternoon's flow of non-private orders knows something.
- **Rule:** own call started 08:00-11:30 today. Net flow without retail 13:00-15:30 beyond 1 deviation of the name's own afternoons (`retail_ok`; not under Rule 201). Join in the closing auction, out at 10:00 at market.
- **Control / kill:** reporters whose call was the *evening before* (10,033 against 14,205 name-days): their call-backs are over, their afternoon flow must be empty. Both groups matched on the move from the last close to 13:00, or EV61 is found again. Dead if the difference is under 3 or the whole under 6.
- **Variants:** (1) out in the next opening auction (cost 3); (2) flow *against* the gap. Two stories with opposite signs: tomorrow's notes turn the opinion (go with the flow), or a seller with a timetable pushes the price into the auction (go against it until 10:00;
  EV61's night, +5.1, pays that side). The evening callers decide: with them only the timetable is left. Against the timetable speaks that a normal order is half as heavy as usual all day (volume still 1.8 times normal at 15:30).
- **Arithmetic:** parents: EV61 night 5.1 / 4.4 / 4.0, 6 of 6 years; afternoon flow in general is worth nothing (TS78 -0.1 to the close, 0.2 overnight), so any number is the results day's own. Forecast **8 at 5**, of which 4 above the match. A third over the threshold: **790 a year** before `retail_ok`, perhaps 550 after.
- **Data:** have. **Nearest:** EV61, EV78, TS78. Different: who is in the flow, and a control that switches it off.

## EA-02 · His money back

- **Story:** A gap up lifts the price into the zone where a large part of last quarter's shares was bought, by people who have been losing since. They wait for that quotation, not for the release, and feed the good news with stock all day. Losers are kept until they
  are even: a habit of private holders and of many funds. Nobody watches it on results days, because everybody reads the figures.
- **Rule:** ranks 1-2000, results before 09:25, gap up over 1.5 nights. From daily volume at closing prices of the last 120 sessions (splits and dividends adjusted): share traded between 1% below and 4% above the opening price at least
  30%, and the average price paid in the 120 sessions *above* the previous close. Sell with a resting offer at the opening price + 0.3 unit from 09:45 to 11:30; not filled, no trade. Out in the closing auction.
- **Control / kill:** the same zone with holders *in profit* (average paid below the previous close). If it sells off as much, it is resistance or plain reversal: dead. That control is small (374 cases, 204 in ranks 1-1000), so read it together with ordinary gaps up without a zone, same size. Dead under 5 to the close *and* under 10 to the third close.
- **Variants:** (1) out at the third close, the parent's horizon; (2) *clean sky:* 95% of the 120-session volume below the opening price, nobody is waiting; bought at 11:30 if the gap is held (5,094 openings, 2,699 in ranks 1-1000).
- **Arithmetic:** parent TS105, "from below, sold": 14.8 / 2.5 / 3.5, 5 of 6 years, **but to the third close**. For the same close only both sides together are known (2.8). Forecast **8 at 4** to the close, 13 at 4.5 to the third close. A resting
  order after news starts with a handicap (EV160: -12 to -33 in the first minutes, hence not before 09:45). 13,855 gaps up, 1,701 in such a zone; holders at a loss in 1,327 of them, 681 in ranks 1-1000: 220 a year, **about 160 filled**.
  The anchor of the idea has t 2.5 and is one variant of three; that is why it stands fifth and not second.
- **Data:** have; to build: volume by price per name-day from daily bars (an hour).
- **Nearest:** TS105. Different: that one excludes the ten sessions after results and rests at one average; here the news itself carries the price into the zone.
- **Second use, perhaps the better one:** a splitter known at 09:30 for EA-01 and EA-03 (join a gap up in clean sky, never in the zone).

## EA-06 · Sold to the opening crowd

- **Story:** The other half of EA-03. A gap that the figures support draws buyers until about ten o'clock: readers of headlines, orders from the night. Those who owned the stock sell to them; the funds come later. So a *good* gap that stops rising in its first quarter hour gives back until late morning. The effect is known to us only as a control and is dead of its cost (21): 2,000 names, a market order at 09:45, when quotes are widest.
- **Rule:** ranks 1-500, results before 09:25, gap over 1.5 nights with the EPS sign, not extended at 09:45 (move since the open is zero or against the gap), no call between 09:30 and 10:55. From 09:46 to 10:15 rest an offer (a bid after a gap down) 0.25 unit, some 14 bp, beyond the 09:45 price. Not filled, no trade. Out at 10:55 at market, or five minutes before a call.
- **Control / kill:** gaps of the same size *without* news (TS26: 0.6, so nothing should be there), and gaps that extended by 09:45. Dead under 5, or if the filled ones earn less than half of the same names sold at market at 09:46 (then only the losers were filled).
- **Variants:** (1) ranks 1-1000; (2) where EA-03 triggers at 10:55, buy double: the exit of this trade and the entry of that one cross the spread once.
- **Arithmetic:** parent NE13's control 13.0 / 4.3 / 21.0, 7,539 trades, 5 of 6 years, 09:45 to 11:30, all ranks; the part in ranks 1-500 isn't known. Against it: TS26 with news 3.3 / 1.3, EV160 and TS102 (resting orders lose in the first minutes: hence not before 09:46, on news that is at least 20 minutes old). Forecast **7 at 4** (limit in, half a spread out, hedge). 1,906 cases, 1,638 of them reach the limit by 10:15: **about 240 a year** after the calls are taken out; 3,349 in ranks 1-1000.
- **Data:** have.
- **Nearest:** NE13 (control), TS26. Different: the payable names, the resting entry, the pairing with EA-03. A rescue, not a new effect.

## EA-07 · An order for the time before the appointment

- **Story:** Between the first digestion and the call the company is silent, and the price drifts on nerves; the call resets it. A resting order usually loses to news. Here the news has a printed hour, and we are gone five minutes before it.
- **Rule:** results before 09:25, `c` from 10:30. From 09:50 to `c`-5 a limit 2.5 units from the 09:50 price, against the drift. Cancelled at any rating or story on the name. Out: resting at the bid or offer from `c`+45, at market at `c`+75.
- **Control / kill:** the same orders on reporters whose call is over. Dead under 8, or if the control earns half as much.
- **Variants:** (1) only fills that go *with the gap* (the drift ran against it): the second reason of EA-03; (2) 2 units.
- **Arithmetic:** parent NE6 21.4 / 4.4 / **16.7**, control 5.8. NE6 sold what was *still* far out at `c`-5; we are filled nearer. Forecast **12 at 6**. At 2.5 units 2,822 of 6,873 calls reach the limit: **470 a year**, 217 in ranks 1-1000 (median distance there 174 bp);
  1,466 of them (244 a year) with the gap on our side, variant 1. At 2 units 3,801. The unit is that of ordinary days, a results day moves about twice as much.
- **Data:** have. **Nearest:** NE6, LL77. Different: one crossing instead of two, and the calendar as protection.

## EA-10 · Printed at nine

- **Story:** Market-on-open orders close at 09:28. Figures that appear at 09:10 are priced by people who have read the headline. "Nobody traded it before the bell" usually means a small stock; here it means there was no time, and that exists in large names too.
- **Rule:** release 08:50-09:23, confirmed by an own headline within five minutes *or* no pre-market volume in the two hours before the stamp (in 23% more shares traded before the stamp than after it: a late stamp). EPS and sales on the same side. On their side in the opening auction; out at `c`-5 if a call follows after 10:30, else in the closing auction.
- **Control / kill:** same figures and gap, released before 08:00. **The deciding cell:** ranks 1-1000 with at least one trade after the stamp. If it earns nothing, late is just thin and this is NE11 again: dead.
- **Variants:** (1) the deciding cell; (2) without any pre-market trade.
- **Arithmetic:** parent NE11, no trade at all, 37.6 / 2.3 / 4.5; heavily traded -6.4. Forecast **18 at 4**. 1,251 such releases of members, 530 with both figures on one side, 267 of them in ranks 1-1000. After the check of the stamp **65 a year**, about 30 in the deciding cell (180 in six years: just enough to test).
- **Data:** have. **Nearest:** NE11. Different: the reason, and large names.

## EA-08 · Rest when the private round is over

- **Story:** The day after an evening call, all has been said: publicly at five, privately at night. Volume is twice normal, quotes stay wide from the morning, and what crosses the spread is people finishing orders.
- **Rule:** ranks 1-500, own call last evening. 11:00-15:30, LL77's order at 2.5 deviations *of this day's* variance from fair value; out at fair value or in the auction; cancels for news and jumps of SPY as there.
- **Control / kill:** the same orders in names with a call this morning. They should lose what EA-05 earns: two ideas, one table, opposite signs. Dead if the evening group earns under 4.
- **Variants:** (1) ranks 1-200; (2) ranks 501-1000.
- **Arithmetic:** parent LL77 3.8 / 5.3 / 2.2, ranks 1-200 7.1 / 6.4 / 2.2. Forecast **6 at 2.3**. 2,529 name-days in ranks 1-500 (420 a year), 1,089 in 1-200. LL77 filled 0.25-0.3 orders per name-day, over two thirds of the session that gives **about 100 fills a year**: small. Worth it as the mirror of EA-05.
- **Data:** have. **Nearest:** LL77; PX-14 rests on days +1 to +3. Different: the results day itself, by the hour of the call.

## EA-13 · What the customer says he will order

- **Story:** Calls carry nothing about rivals. A supplier isn't a rival: a customer's spending plan is his cost and somebody else's order book, and it is more often spoken than printed. Few people listen to the customer's call for the supplier's sake.
- **Rule:** a customer named in the supplier's last 10-K (`edges_customer`, under 460 days old) holds its call at 09:30-14:00; the call's first 45 minutes move it over 1 unit. Suppliers in ranks 1-2000 without own results that day which moved less than a quarter of (revenue share x move): with the customer's move, market order at `c`+60, out at the third close.
- **Control / kill:** the same customers moving as much on results *without* a call in those hours; suppliers whose link ended two years ago (LK60's control: 4.9). Dead under 12, or if the call adds nothing to the release.
- **Variants:** (1) entered in the closing auction (cost 5.4); (2) customer moves over 1%.
- **Arithmetic:** parents: LL29 at 12:00, three sessions 59.0 / 3.2 / 9.7; at the close 75.2 / 3.1 / 5.4 (z 3); against it LK60, a wider graph and smaller moves: 6.0 / 2.2 / 4.9. These moves are small, so nearer to the second. Forecast **18 at 10**. 435 moving customer calls, 481 supplier trades before the "slow" filter: **about 55 a year**.
- **Data:** have. **Nearest:** LL29, LK60, EV66. Different: the trigger is the call, not the day.

## EA-09 · Cover before he speaks

- **Story:** A stock that opens 8% down after results goes on falling, but the wait before a call reverses once the call begins. A short with a call ahead should know the appointment.
- **Rule:** NE68's trade (results, gap of -8% or more, short in the opening auction). With a call at 10:30 or later: compare three fixed exits: at market at `c`-5, by a resting bid from `c`-30 to `c`-5 (a third of a unit under the price), or none. Call over: hold to the bell.
- **Control / kill:** names without a call ahead, same minute. Dead if the fall from `c`-5 to the close is as steep with a call ahead as without.
- **Variants:** the three exits, nothing else.
- **Arithmetic:** parent 71.6 / 4.4 / 5.2; out at 10:30 already 37.7 / 3.7 / 14.1, so about half (33, sub) comes later. The exit is worth perhaps **+8 on 72**. The fades pair measured that quotes of fallers are 1.5-2 times the model, so crossing at `c`-5 costs 8-10: **only the resting bid can pay**, the market exit is its control. Only 205 openings with an hour's wait: **35 a year**. The two parents contradict each other in this cell; it is a question, not a
  forecast.
- **Data:** have. **Nearest:** NE68, NE6.

## EA-12 · The pessimist on the telephone

- **Story:** The release is written by a committee, the call is spoken by the same person every quarter. Some always warn, some always sell. Tone is known to be personal; whether the *price's* answer to it is personal too, nobody has shown.
- **Rule, in two steps.** *Step 1, one number:* share of the variance of the sector-hedged move from `c` to `c`+60 that belongs to the company, from calls in the session 2012-2014. **Under 2%: stop.** *Step 2:* mean of the last eight calls in units of the hour, shrunk with eight zeros, outer fifths of the last 250 calls: enter at `c`-5 with its sign, out at `c`+60 at
  market.
- **Control / kill:** the same mean from the hour *before* the call; first calls after a new CEO or CFO (129 cases, too few to kill alone). Dead under cost in ranks 1-1000.
- **Variants:** (1) only where the wait since 09:45 went against the trait (NE6 and the trait agree); (2) out in the auction.
- **Arithmetic:** at 3% eight calls correlate 0.077 with the next; times 1.4 times 80-120 bp: **8 in ranks 1-1000, 13 below, at 7 and 15**. At 1%: 3-5. So only variant 1 can pay (NE6 adds 10-20). 2,700 session calls a year, 800 in the outer fifths, **about 200** in variant 1.
- **Data:** have. **Nearest:** FT15 (slow digesters), TR-07 (who is listened to): traits of speed and attention, not of direction.

---

**Order of testing:** EA-01 with the placebo hour; EA-04 and EA-05 (one table, same entry); EA-03 with EA-06 (one table, the exit of one is the entry of the other); EA-02 (independent of all calls); EA-07; EA-10; EA-08; the rest. EA-01 and TR-04, 07, 08 share trades: one family, one bet.
**Session quota:** 11 of 12 enter or leave between 09:35 and 15:55 in every trade, EA-10 only if a call follows; EA-06, 07, 08 and 12 do both.
**To buy:** nothing. **Weakest:** EA-13 (two parents that differ tenfold), EA-09 (35 a year), EA-12 (stops at step 1 more likely than not).

## Rejected

- **Two witnesses** (two rivals' calls agree, a third follows): they agree no more often than on the day before.
- **Relatives of a call** (peers through three link graphs): NE5 7.4 against 5.6 without a live call; the call isn't the reason.
- **Fifteen calls into a sector ETF or SPY:** same count, no common message.
- **The other call at the same minute as distraction:** LK45's free brokers earned more (11.7) than busy ones.
- **Answers that reverse the script:** FT4, -1.8.
- **Results in the session:** 214 real ones in six years, nearly none after 2014.
- **Guidance spoken only on the call:** about 100 session calls with a printed figure in six years.
- **Follow the target note of the results day; ratings after listening:** old stamps.
- **Stale target as a wall:** raised by the evening; B's test would be 52-week highs again.
- **Flat before tonight's results:** plain ten-day reversal, and the marks of a forced seller are flow marks.
- **The owner who is too big leaves on results day:** 13F is a quarter old; dated sellers are in E-05, FI-06, FI-08.
- **The moved call as a signal:** no reason for a sign; kept as the placebo hour.
- **Correct the auction's pile-on:** EV60 says that the open after an evening release is too near, not too far.
- **Notes still to come, by habit:** only 12% of brokers in the feed wrote after the previous results as well.
- **The balance sheet, sold after day one:** R-02 with another exit.
- **The day-two order at the same half hour:** FL7 under a longer name; not argued through.
- **Selling to the late listeners** (EA-01 left by a resting order from `c`+45, was EA-06): the auction costs 1.2, so there is no cost to rescue; LK50 still earns 3.9 from minute 75 to the close, and the resting order sells the winners and keeps the losers. Kept as a report of the path in EA-01.
- **Pushed against the gap at the end** (was EA-11): the same flow, clock and auction as EA-05 with the other sign; now its variant 2.
- **First call of a new chief:** 129 session calls after a named change of CEO or CFO in six years.
