# Attention, clocks and calendars within the day: theses

*2026-12-22. Written by A from the talk; checked and completed by B. Numbers marked "counted" are counts of trades and flows on 2012-2017 from
`data/research/intraday/r6/pairs/attention/`; no return after an event was looked at. B's final check replaced A's estimates by counts and changed AT-02, 03, 06, 08, 09 and 11 where the counts asked for it. One look in the trade store by A (CF23 by side), one by B (CF38, FL7, CF23 from 23 December).*

## What the talk found

1. **Neglect doesn't pay by itself.** Busy analysts, weekends and crowded evenings make *following* worse (LK45 5.7 against 11.7), not better. One law fits: where the
   experts are missing, pushes aren't repaired and news isn't carried on. Fades should gain there and follows lose.
2. **The market never leaves the room for an hour, it leaves for days.** Of 25,000 half-hour windows only four lost over 38% of their non-retail trades against
   the hours before, and one of those is Nasdaq's outage of August 2013. No match, eclipse or hearing shows.
3. **Visitors follow the change from yesterday's close, not the fall itself.** Stocks down 1.75-2.5 sigmas since the open have 0.99 of their normal retail trades when the screen shows
   -0.75 to -1.5, 1.28 at -1.75 to -2.5, 1.51 at -2.75 to -3.6. Down 2.75-3.6 with little on the screen: 0.95. Others: the same order.
4. **An audience can be told from a customer.** Retail bursts with large mixed prints and some sells on the other side cluster at 12:58-13:00 (46 of 1,432 peak at 13:00 exactly, the median minute has 4; that a stock-picking show ends then is our reading, not a record); bursts of 100-share pieces with no
   other side are one ticket cut up by a wholesaler, and the exchanges are bought for five more minutes (sweeps +2.4% of volume, se 0.8; after an audience 0.1).
5. **Machines stay when people go.** Spreads aren't wider on quiet days (ten sample days with participation of 0.76-0.85: 0.90-1.04 of their neighbours; no day under 0.75 is in the sample).

## Shared definitions

- **Quiet:** no story or 8-K (`D.news_count`) since the previous close up to the decision. **Unit:** the name's residual sigma for the window (`D.rvr`). Retail marks only where `retail_ok`.
- **Burst:** a 5-minute bucket (09:45-15:20) with at least 40 retail buys, 15 times the name's 20-session median per bucket, and 1.8 times the retail sells; first per name and day. *Sell burst:* the mirror. Drop early closes: 12:59 is their last minute.
- **Audience:** mean retail print over 200 shares on the burst's side and the other side over 0.12 of it. **Ticket:** mean print 80-130 shares, other side under 0.05.
- **Peak:** minute with most trades in the bucket. Entries are at peak + 8 minutes, or one minute after the last bucket that is needed, whichever is later.
- **Roll call:** non-retail trades of all names from the open to t, over their 20-session median for the same window. **Empty:** under 0.80 while retail (same ratio) is at least 1.1 times the others'. *Deeply empty:* under 0.75.
  Counted sessions in six years, at 10:00 / 10:30 / 15:40: under 0.80 119 / 105 / 75, with the retail condition 70 / 65 / 58; under 0.75 63 / 51 / 39, with it 47 / 39 / 35. (1.17 was only the *median* ratio of the days under 0.75; as a cut it would leave 32.)
  **Warning:** about 30 of these sessions lie between 20 and 31 December. Every result on empty days is shown with and without them.
- **15:45 exit:** marketable. In ranks 201-1000 it costs 1.4-2.1 against 1.2 in the auction, so leaving before the auction is nearly free where the story wants it.
- $25,000 a trade, equal weights, at most 40 names a day, hedge with the sector ETF (single trades) or the net of the basket (over 20 names).

---

## AT-01 · The audience has bought

- **Story.** Someone recommends a stock to thousands of people at the same minute. They buy at the market within minutes (following buckets: 0.30, 0.14, 0.10 of the burst); nothing has been learned about the company. The viewers pay. It lasts because every
  show has new viewers, and it isn't arbitraged at our speed because in prices alone the burst looks like any other jump; most such jumps are tickets, where a fade is wrong.
- **Rule.** Quiet audience burst; move from the last price before the burst to the last price *five minutes after the peak* over +40 bp; ranks 201-1000, over $10. Short at market at peak + 8 minutes, out at 15:45 (frenzies are carried overnight, PF39, so leave before the close). Sector ETF hedge. 0-2 a day.
- **Control.** Tickets of the same size and move (must fade 6 bp less); then other bursts. **Check, not a trade:** bursts peaking at 12:58-13:01 (about 120 in six years) must have the right sign. **Kill:** audience minus ticket under 6 bp, or gross under 10.
- **Variants.** (a) Main. (b) Ranks 201-1500, move over 25 bp. (c) Out after 60 minutes.
- **Arithmetic.** Counted twice: over 40 bp in ranks 201-1000 and over $10 332-340, so **55 a year** (median move 95 bp in the burst); ranks 201-1500 over 25 bp 640, 107 a year. The extra guard on the move will cost some. If a quarter to a third of about 80 comes back: **22 at 6-7** (b: 14 at 9, 107 a year; with bursts from 30 buys 146). Capacity $100,000 a trade.
- **Data.** Have (trade buckets, minute bars). **Nearest.** EV43 (TV from article tags, evening shows), PF14 (retail rate falls after a peak: 0.5), S-02. New: the audience is recognised by its prints, with the ticket as its own control.

## AT-02 · They all sold, and nobody else went on

- **Story.** A stock falls without news until forty households press the sell button in five minutes. Exchange selling stops there (sweeps -7% of volume in the burst, 0.2 (0.5) in the next bucket for large mixed prints), while the households go on (0.8-1.2 times the burst over the next half hour, against 0.2 after a ticket). Professionals have no opinion at that price; only frightened holders do, and they pay.
- **Rule.** Quiet sell burst from **30** sells with buys over 0.12 of them (two opinions, so not a ticket; no condition on print size); the stock falls over 15 bp in it; net sweeps in the bucket after the burst **over -1% of volume**. Ranks 1-1500, over $5. Buy at market one minute after that bucket, out in the closing auction. **Leave at once** if a story or 8-K arrives. Sector hedge.
- **Control.** Same fall in the same time without a retail burst (PF45's population); the same with a ticket burst. **Kill:** under 6 bp better than the fall without a crowd.
- **Variants.** (a) Main. (b) Without the sweep condition. (c) Only where the screen shows -1 sigma or lower (AT-04's claim). New lows of the day reported apart (they overlap with OF-07).
- **Arithmetic.** A's estimate didn't hold: with print size, price over $10, sweeps *and* screen only 69 events are left in six years. As now written: from 40 sells 413 (counted), from 30 about 680, **110 a year**; (c) about 45. Median fall 92 bp in 35 minutes, median rank 826. **15 at 7.** Capacity $50,000.
- **Data.** Have. **Nearest.** PF45, TS60, FA-01, OF-07 (stops at levels). New: who sold last, and that the exchanges had stopped.

## AT-03 · The empty desk

- **Story.** On some days the people who say "this price is wrong" are away, not only on the three half days everybody has in the calendar. Machines quote as tightly as ever, so an impatient order pushes a stock and nobody repairs it until it runs out by itself. The impatient order pays. It lasts because reversal desks are the ones on holiday.
- **Rule.** At 10:30, roll call *empty*. Ranks 1-1000, quiet, residual since the open over 1 unit, own volume so far *under* normal, opening auction under 2 times normal: against the move at market, out at 15:45 (12:45 on early closes; closing auctions on such days are themselves dislocated, see AT-08). Basket hedge, at most 60 names.
- **Control.** Same rule on days with a roll call of 0.95-1.05. Second: days that are low in *both* retail and others. **Cross:** thin minus heavy own volume is negative on ordinary days (TS58 1.1 against 1.8, FL85 1.2 against 2.1) and must be positive on empty ones. **Kill:** the days outside 20-31 December that aren't early closes show under 5 bp. Look at follows (FL7, LL23) on the same days: the law wants them smaller.
- **Variants.** (a) Main. (b) Deeply empty only: the dose must show (more than main). (c) Ranks 1-300 (TS106's population).
- **Arithmetic.** Counted: 65 sessions in six years (39 deeply empty), 9 of them early closes and about 30 from 20 to 31 December: 11 a year, 400-600 trades, but only some **thirty days that no calendar shows**. TS106's control: 12.2 (t 3.7). Expected **9 at 5.5**. Few clusters: judge by day, not by trade.
- **Data.** Have. **Nearest.** PF47 (fixed dates), TS106, PF31. New: absence is counted, and counted by *who*. TS106's sign was seen.

## AT-04 · The screen counts from yesterday

- **Story.** Every list, colour and alert shows the change from yesterday's close. A stock that opened up and lost it all since looks unchanged, and nobody comes (finding 3). Falls that begin in the session come back *because* somebody comes and buys them: 53% of retail trades in visible fallers are buys.
- **Rule.** 11:00, 12:00, 13:00; first time per name. Ranks 1-1000, quiet, over $10, down at least 2.5 daily sigmas since the open **and** at least 2.5 against yesterday's close, not over 9.5% down (keeps Rule 201 out). Buy at market, out in the closing auction, sector hedge.
- **Control (the square).** *Same fall, less on the screen* (fell 2-3 sigmas, shows over -1) and *same screen, smaller fall*. If only the display counts, the first difference is positive and the second zero; if hidden fallers are merely failed gaps, the reverse. Mirror with risers. **Kill as attention:** visible minus hidden under 5 bp.
- **Variants.** (a) Main. (b) Visible long against hidden short, same clock and sigma (a test; two spreads). (c) From 2 sigmas.
- **Arithmetic.** Counted at 11:00 alone: 1,088 with 2.5 on both, 3,238 with 2.0, 538 hidden. All three clocks: **about 300 a year.** PF45 (from yesterday's close, 6%) 20.0, 8% 39.1. Expected **15 at 6**.
- **Data.** Have. **Nearest.** PF45, TS60, NE68, FA-04: all fix the fall from *one* of the two prices; TS60 opened *below* its level lost 43.7, so a display alone isn't enough. New: the two prices held apart, with visitors as proof.

## AT-05 · The worst of the day

- **Story.** The same fall is the day's first line on a quiet day and nothing on a wild one. Visitors come to the first line, and in losers they buy. The last impatient seller pays.
- **Rule.** 11:00, ranks 1-500, quiet: among the **three largest losers** of the 500 (change from yesterday's close), at least 1.5 daily sigmas, not over 9.5% down. Buy at market, out in the closing auction, sector hedge.
- **Control.** *Same day, same clock:* places 4 to 10 within 0.3 sigmas. Then places 11 and lower on other days, matched on sigma *and* percent. **Kill:** under 5 bp better than the same-day partner.
- **Variants.** (a) Main. (b) The three best, sold (PF45's mirror made 19.8 at 13.9). (c) Also at 13:00.
- **Arithmetic.** Counted: 745 losers, **124 a year** (691 gainers); 280 have a same-day partner. Relative retail visits at 2-2.5 sigmas: 1.65 in place 1, 1.33 in 2-3, 1.19 in 4-10, 1.08 below. Expected **10 at 4**. Capacity $250,000.
- **Doubt.** Places 11-13 against 10 show *no* edge in visitors, so it is standing out that counts and not a page. Part of it may be PF6 (a lone move on a quiet market).
- **Data.** Have. **Nearest.** EV45 (lists from articles), PF6, FT26. New: rank among the others as the source of attention, own move held equal.

## AT-06 · The encore

- **Story.** An audience comes back: in the first ten minutes of the next session it makes 3.6 times the name's usual retail buys (after a ticket 1.0). If the stock also opens higher, the latecomers pay the morning's top.
- **Rule.** AT-01's audience burst yesterday (from 30 buys, any move, ranks 1-1500), no news after it until 09:25, gap over 0.5 units at 09:25: short market-on-open, out at 10:30 at market. Sector hedge.
- **Control.** Yesterday's *tickets* with the same gap; must fade less than half as much. **Kill:** difference under 6 bp.
- **Variants.** (a) Main. (b) Out in the closing auction. (c) Any gap up (130 a year).
- **Arithmetic.** Counted: 1,416 quiet next mornings; gap over 0.5 337, **56 a year** (A had guessed 90; from 40 buys it is 39); over 1 unit 25 a year. EV21 16.5 by 10:30, 23.6 to the close. Expected **15 at 6-9** (b: 18 at 4.5).
- **Data.** Have. **Nearest.** EV21, FL26, S-01 (22.8, known). New: notice dated to the minute, and a control these lacked. Overlap with S-01 must be reported.

## AT-07 · The specialists are on the telephone

- **Story.** While companies of one coverage list hold results calls, the analysts and sector traders who know a *third* stock are listening. A push in it is answered only when the call ends.
- **Rule.** Calls at t0 (NE1's call times), 09:45-13:00. Stock X without results within five sessions, quiet, ranks 1-1000, sharing at least three brokers with **two or more** companies on calls in the same hour. Residual over 2 units made between t0 and t0 + 60 minutes: against it at t0 + 65, out at 15:45. Sector hedge. If the calling companies moved over 2 units themselves, no trade (then it is read-across).
- **Control.** Same push, same clock and earnings season, no covered company on a call. **Kill:** difference under 4 bp.
- **Variants.** (a) Main. (b) One company is enough. (c) Entry at t0 + 30 (must be worse). (b) carries the statistics, (a) the story.
- **Arithmetic.** Counted on 2014 with a rough unit: 2,591 calls start between 09:45 and 13:00; 1,963 quiet name-hours with two or more covered companies on a call, **about 100 pushes over 2 units a year**; with one company (b) 700. PF17 on mornings with over 40 reports 5.6 against 3.6 (not a significant difference). Expected **8 at 6**.
- **Data.** Have (call times, coverage lists). **Nearest.** PF17, LK45, LK51. New: the hour in which the correctors are busy, and its end as the entry.

## AT-08 · Limit-on-close on empty days

- **Story.** On empty days index money still trades at the close, and nobody leans against it. **Sign seen:** CF38's control makes 3.3 on all days and 8.4 (t 2.9) from 23 to 31 December.
- **Rule.** Roll call to 15:40 empty. Ranks 1-1000, no news since noon: limit-on-close on both sides, 1.5 normal auction gaps from the 15:45 price; out in the next opening auction. Orders that hit a day with an index event are left out.
- **Control.** Same orders on days with 0.95-1.05; then empty days *outside* 20-31 December, which nobody has seen. **Kill:** those under 5.
- **Variants.** (a) Main. (b) Out next day at 10:00. (c) 2.5 gaps.
- **Arithmetic.** Counted: 58 sessions in six years, 27 of them at most from 20 to 31 December; CF38's control had 67 fills a day (all ranks, 23-31 December). 10 days a year, 40-60 fills: **about 500 a year**, **6 at 3.8**.
- **Data.** Have. **Nearest.** CF38, FL12, TS88. New: the state.

## AT-09 · Rest where nobody rests

- **Story.** The patient bids of ordinary days are withdrawn with their owners. Whoever stays sets the price.
- **Rule.** Roll call at 10:00 empty. LL77 as tested (limit 3.5 units from the sector's fair value, cancelled on news), ranks 1-200, 10:05-15:00, at double size; also cancelled when the sector ETF moves 1.5 units in five minutes. Out at fair value, else 15:45.
- **Control.** The same orders on normal days (LL77: 3.5 sigma 8.2, ranks 1-200 7.1, at 2.2-2.4). **Kill:** not 3 bp better than those.
- **Variants.** (a) Main. (b) Ranks 201-500. (c) 2.5 units.
- **Arithmetic.** 70 empty sessions at 10:00, 12 a year. LL77 filled 58 orders a day at 3.5 units in *all* ranks, so 10-15 in ranks 1-200: **about 150 a year. 11 at 2.5.** Danger: on such a day a *real* move meets no other bid.
- **Data.** Have. **Nearest.** LL77, FL85. New: the day.

## AT-10 · The empty industry

- **Story.** AT-03 with many more dates: the people of *one* industry are away or busy.
- **Rule.** Two-digit SIC with at least 12 names in ranks 1-1000, without shops (53, 56, 59). First hour's non-retail trades, median over names against their norm, under 0.85 of the market's, retail at least 1.2 times that, no results in the industry within three sessions. At 10:30: AT-03's fade in its names, residual against the industry, out in the closing auction.
- **Control.** Industries low in *both* retail and others at the same volume; visited industries the same day. The difference to the first is the law, freed of low volume. **Kill:** no gradient (then distrust AT-03 as well).
- **Variants.** (a) Main. (b) Under 0.80.
- **Arithmetic.** Counted: 1,113 industry-days on 751 sessions before the results filter; 3-5 names each, **about 500 a year. 6 at 6**: a proof more than a trade.
- **Data.** Have. **Nearest.** TS58, FL85 (thin alone is worth nothing), PF17.

## AT-11 · Seen too late

- **Story.** The display is wiped every night. A move made after 15:00 had no time on the board; its visitors come next morning (retail 1.47 of normal after late losers, 1.22 after losers shown since 11:00), and on both sides they *buy* (54% and 56%). They delay a fall that isn't over.
  **B's correction:** the buying holds only for the strict cut (over 1.5 sigmas, two thirds after 15:00; 319 losers, 232 gainers). At the rule's cut visitors still come (1.38 and 1.29), but the losers' buy share is 0.496, the same as in other losers. The mechanism is half gone; what remains is TS90.
- **Rule.** Over 1.2 daily sigmas *down*, two thirds of it after 14:30, no news until 09:25, ranks 1-1000: short market-on-open, out at 10:30 at market. Basket hedge.
- **Control.** Same loss on the board since 11:00. **The attention test:** late *gainers* must fall too. **Warning, seen in the store:** CF23's late gainers *rose* 4.8 from open to close (t 3.5, 52,000 trades of any size); late losers fell on 2.4 (t 1.7). So gainers are only a variant, and attention is probably wrong if they rise here as well.
- **Variants.** (a) Main. (b) Losers to the close. (c) Late gainers short.
- **Arithmetic.** Counted at the rule's cut: 1,669 losers, **280 a year**, but on 307 days, up to 189 names in one session: use the move against the sector and at most 20 names a day, which leaves about 150. TS90: day losers fall on to 10:00 (6.1, t 3.3). Expected **7 at 7** (b: 7 at 4.5). Test last.
- **Data.** Have. **Nearest.** CF23, TS90, TS91. New: time on the board.

## AT-12 · The desks come back, industry by industry

- **Story.** When the people of an industry return, they undo what was pushed and act on what was filed meanwhile.
- **Rule.** Industry (as AT-10) under 0.85 for two or more sessions, then a first half hour at 0.95 or more, and *no* name of it with results or a large 8-K that morning. Residual over the run beyond 1.5 units: against it without news in the run, with it after an 8-K or story. In at 10:05, out at 15:45. Basket hedge.
- **Control.** Runs of the same length and size in industries that never emptied (else it is PF23 or PF32). **Kill:** the two signs aren't both there.
- **Variants.** (a) Main. (b) Two sessions. (c) Whole market (16 dates, five of them in early January; report only).
- **Arithmetic.** Counted: 264 returns on 247 sessions before the news guard, 23 names each; 4-6 beyond 1.5 units: **about 150 a year. 7 at 7.** Rank low.
- **Data.** Have. **Nearest.** PF32, FL86, LK52.

## AT-13 · Never sell to one customer (veto)

- **Rule.** Every no-news *fade* of a rise in the library: no entry within 60 minutes of a ticket burst. The wholesaler is short and still buying (finding 4). Mirror for falls. No new trade.
- **Test.** Tickets removed from PF23, PF26, PF45's mirror, LL83 and AT-01 (b): the removed trades must earn 4 bp less than the rest. **Kill:** they don't.
- **Arithmetic.** Counted: 844 quiet buy tickets in six years. 0 cost, 2-4 bp on perhaps 2-5% of fades. **Data.** Have. **Nearest.** PF28 (who made the move), S-11.

## AT-14 · Sell to the crowd, buy back from nobody

- **Rule.** EV21's short from the opening auction (16.5 of 23.6 is made by 10:30, when covering costs 10): from 10:00 rest a buy limit at the bid, renewed each minute, forced at market at 12:00. Same for AT-06.
- **Control.** The same trades covered at market at 10:30 and at 12:00. **Kill:** saves under 2 bp after counting unfilled covers.
- **Arithmetic.** About 700 a year; **16.5 gross, cost 6-7 instead of 10.4.** Our fill model needs a trade *through* the limit.
- **Data.** Have. **Nearest.** EV21, B8 in the talk; order rules PX-09. New only as a repair.

---

## Entering or leaving inside the session

Inside at both ends: AT-01, 03, 07, 09, 12. Inside at one end: AT-02, 04, 05, 06, 10, 11, 14. Auctions only: AT-08. AT-13 is a filter. Of the thirteen trades twelve qualify, 5 at both ends (38%).

## Summary

| Id | In / out | Gross / cost | Trades a year | Confidence |
|---|---|---|---|---|
| AT-01 | peak + 8 min / 15:45 | 22 / 6.5 | 55 | medium |
| AT-02 | burst + 6-10 min / auction | 15 / 7 | 110 | medium |
| AT-03 | 10:30 / 15:45 | 9 / 5.5 | 500 on 11 days | medium, sign seen on half days |
| AT-04 | 11:00-13:00 / auction | 15 / 6 | 300 | medium: parent strong, reason new |
| AT-05 | 11:00 / auction | 10 / 4 | 124 | low to medium |
| AT-06 | opening auction / 10:30 | 15 / 7.5 | 56 | medium |
| AT-07 | call + 65 min / 15:45 | 8 / 6 | 100 | low |
| AT-08 | closing auction / next open | 6 / 3.8 | 500 on 10 days | low, sign seen |
| AT-09 | resting / fair value or 15:45 | 11 / 2.5 | 150 | low |
| AT-10 | 10:30 / auction | 6 / 6 | 500 | a proof |
| AT-11 | opening auction / 10:30 | 7 / 7 | 150 | low |
| AT-12 | 10:05 / 15:45 | 7 / 7 | 150 | low |
| AT-13 | filter | +2-4 on 2-5% of fades | - | medium |
| AT-14 | auction / resting cover from 10:00 | 16.5 / 6.5 | 700 | medium |

## Order of testing

1. AT-01 with AT-13 (one table of bursts, opposite groups), then AT-02 and AT-06 from the same table.
2. AT-04 and AT-05 together: one table of three clocks.
3. AT-03, then AT-10. If both fail, AT-08, 09 and 12 go too.
4. AT-07, AT-11, AT-14.

Overlaps to report: AT-02, 04 and 05 with PF45 and FA-04; AT-06 with S-01.

## Rejected, with the count that did it

| Idea | Why |
|---|---|
| Phone alerts at 5% or 10% | retail trades rise smoothly through 3, 4, 4.5, 5, 5.5, 6: no step (1.14x after 5%, 1.12x after 4.5%) |
| Sliding into a top-10 or top-20 list without moving | 1.02-1.03 times the retail trades, the same as for those that stay outside |
| Paydays, the 15th, savings plans | retail buy share within 0.4 points on every day of the month; 3-5% more trades on sessions 1-4 |
| Weekend orders waiting for Monday | first ten minutes 3.9% of Monday's retail trades, other days 3.8-3.9% |
| Weekend readers (page views) | 685 cases over 4 times normal in six years; 1.22 times the retail trades, but 1.16 times the others |
| Summer Friday afternoons | non-retail trades only 4% below normal |
| The star takes the audience | on 97 days with one name over 8% of retail trades, other favourites lose 5% |
| Absence by the hour (matches, eclipse, hearings, before the Fed) | finding 2 |
| Notes before the bell as roll call | 112 days, only 37 with little trading; about 40 are holes in the news feed |
| One year and a day (tax) | sell share 0.495 to 0.504 on day 366; CF17 11.6, t 1.1 |
| The loser that isn't (unadjusted close) | CF2 owns it, with the opposite sign |
| The 52-week high that aged out | the page alone brings nobody (179 cases); buy share 4 points lower on 4% of trades moves no auction |
| Evening television, faded next morning | a third television at best; EV60 loses 47.8 fading evening moves |
| One-minute shape as sign of an audience | it finds tickets: 24 of 120 bursts at 12:58-13:00 pass |
| Newsletter days (weekday, week of month) | no-news bursts are flat over weekdays and weeks |
| Buying before the audience | an effect of bucket borders |
| Households' sell limits run over by a rise | not marked in the data; exchanges don't go on buying |
| Retail alone in the shop on empty days | 1.5 names a day with net retail over 8% of trades |
| Reporters left off the morning's calendar article | a follow in a neglected name: LK45's wrong sign |
| The explanation is the end (index bounce after a burst of market items) | first-touch trigger; not pursued |
| Monthly numbers as little seasons | not attacked, not counted; belongs to lead-lag |
| Similar tickers | 32 by name and 13 by swapped letters in five years; chance gives 18 and 13 |
| Clock-change weeks | 5% less of the day's trades in the first half hour: a test of FL7's cause, not a trade |
