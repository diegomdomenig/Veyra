# Flow: order flow, blocks and retail (prefix OF)

*2026-12-22, pair "flow". The talk is in `conversation.md`; the counts were made with the scripts in `data/research/intraday/r6/pairs/flow/`.*

**State of this area in three lines.** (1) Everything we counted is *flow against later flow*; no return of our own was seen. Each idea therefore has a line "flow counted" and a line
"price lacking". (2) Signed flow knows only its own past: sweeps forecast sweeps (rank correlation about 0.18 from one half hour to the next and from one day to the next), nothing else forecasts them, and they never
tell who trades, how much is left or at what price. (3) Following predictable flow has been measured at nothing (TS70, whole day, next close: -0.2). So flow is used here as a
**witness** that sorts trades with a known gain, not as a forecast.

**What the hurdle asks.** Eleven of the 12 ideas enter or leave between 09:35 and 15:55 (OF-08 only chooses the auction); OF-04, -05, -06 and -11 can do both, through an exit at fair value or after 15 minutes.
**First test:** OF-01, -02 and -03 in one job (falls and locks), then OF-04 with -11 and the flat cell as one table of nine cells. OF-08 needs only the older trades of PF23.

**Definitions for all ideas**
- *Net sweeps* S(a,b): intermarket sweep buys less sells over the window's volume (`iso_b`, `iso_s` through `rules/_flow_more.window`; our counts divide by the bucket's whole `volume`), less the name's mean of
  the same window over its last 40 sessions (at least 20). Without this subtraction one ranks habits of listings and tick sizes, not orders (five-day runs shrink from +1.3% to +0.5%).
- *Locked*: under Rule 201 (`D.locked(t)`: today's low at or below 90% of `ref`, or `ssr_prev`). Then short sellers can't sweep the bid and S is about +2% by law. **Locked names never share a table with free ones.**
- *Unit*: move since the open less the sector's, over its usual size for that window (`D.resid`, `D.vol(..., resid=True)`). *No news*: no story or 8-K since the previous close.
- Impact slope, the ceiling of any flow forecast: 1% of volume in net sweeps comes with 3.6-5.6 bp from 10:30 to the close on ordinary days, 1.2-1.3 in a midday hour, 18-22 on the second locked day. Halve it: others see flow too.
- Entry "at the market" is the usual 3-minute VWAP, one minute after the deciding bucket. Hedge: sector ETF at the name's beta, netted over the book. Size: equal dollars, at most 20 a day and side.

---

## OF-01 The seller has left
- **Story:** a stock that loses 6% *during* the session without news is pushed by somebody in a hurry (falls that start in the session come back: PF45, TS60). The buyer of the bounce is paid by him, but only once he has finished. Whoever buys at a fixed clock buys a quarter of these falls while he is still selling. Dip buyers look at the price, not at who is still sweeping.
- **Rule:** ranks 1-1000, price over $10, no news, free. First 5-minute bucket (10:00-14:40) whose low is 6% under the open, known at its end. **One** decision, 15 minutes later: S of these 15 minutes over **+4%** = *turned*: buy at the market, out in the closing auction. Otherwise no trade.
- **Do not wait for a turn.** Counted: 90% of all falls show 15 minutes over +4% at some time before 14:45, and after such a *later* turn the rest of the day is -0.3% (5,707 cases, news included), against +0.5% after a turn at once (2,279). Waiting for the first good reading selects noise, like every first-touch trigger.
- **Control:** S under -4%, *still selling*, bought at the same minute. **Dead** if turned less selling is under 8 bp; undecided under two standard errors.
- **Variants:** (a) main; (b) turned *and* price no more than 0.4% above the touch: the flow has turned, the price hasn't (112 a year without news: a tendency, no verdict); (c) decided once after 30 minutes instead of 15.
- **Flow counted (2012-2017, free names):** 8,251 falls, 5,367 without news: turned at once 1,437, still selling 1,735, price condition also met 668. Rest-of-day net sweeps (news included): turned +0.8%, quiet -0.2%, selling -1.3%.
- **Price lacking:** the return after each state. In the turned group the median price is already 49 bp up at the decision: that part is gone.
- **Arithmetic:** 28 against 13 (PF45 down 6%: 20.0 at 12.6, 6 of 6 years; it measures from the *previous close*, so price our own "all falls" row first). 240 a year. With 250 bp of noise a trade and clustered days the error of the difference is 10-13: only a large effect can be proven. Capacity $50,000 a trade.
- **Data:** have. **Nearest:** PF45, TS60, CF25 (retail sells, then calm; names already down). New: the seller's own flow decides *whether*.

## OF-02 The second day under the lock
- **Story:** the lock lasts through the whole next session. That day only owners (and exempt desks) may sweep the bid, while covering is free. So sweeps say more: first hour against rest of the day correlates 0.27, on free days 0.18-0.19. If owners aren't selling by 10:30, supply can only wait in the queue. The short side can't trade the forecast away; that is the difference from TS70.
- **Rule:** ranks 1-1000, over $5, `ssr_prev`, and yesterday the stock *fell in the session* (opened above -5%). At 10:30 take raw net sweeps since the open, not demeaned by the name but compared with locked days: over **+3%** (about the top third): buy, out in the closing auction. Long only.
- **Control:** same names and days with first-hour sweeps under 0: must earn nothing. Second control: names that fell *at the open* on news (NE68: they go on falling). **Dead** if top less bottom is under 15 bp, or if the top doesn't beat its cost.
- **Variants:** (a) main; (b) yesterday's fall without news; (c) decided at 11:00, out at 15:45 (entry and exit in the session).
- **Flow counted:** 6,431 name-days; main 1,124 (187 a year), without news 462. Rest of day by fifths of the first hour: -0.4, +0.8, +1.3, +2.4, +3.3%. Recounted for falls within the session: first hour over +3%: +2.8%; under 0: +0.1%; all: +1.4%, which everybody can expect. Price moves four times as much with 1% of sweeps as on free days (18-22 against 4.4-5.2 bp, same window).
- **Price lacking:** all of it, and there is a bad omen: TS60 is worth 72.7 at the close and 55.7 a day later, so the *average* second day is weak. Only the excess over the average locked day can be earned.
- **Arithmetic:** excess 1.4 points x 20 bp, halved: 14 against 9 (half a spread of 8-10 at 10:30 in fallen names, 1.2 auction, hedge). Capacity $25,000-50,000.
- **Data:** have. **Nearest:** FL67 and M-01 (the lift), M-03 (daily short-exempt column). New: trading within the day by who may sell.

## OF-03 Under the lock only owners sell
- **Story:** the touch of -10% removes the short sellers from the bid. Two points of volume more are bought for the rest of the day. The buyer is paid by the last panicking holders. If owners go on dumping in spite of the lock, it's too early.
- **Rule:** TS60's trade: first touch of 90% of `ref`, 09:45-14:30, opened above -4%, over $10, ranks 1-1000, no news. Fifteen minutes later raw net sweeps over **-2%**: buy, out MOC. Under -2% (a quarter): one second look 30 minutes later, buy if those 30 minutes are over +2% (the lock's own norm), otherwise no trade. No continuous waiting (see OF-01).
- **Control, decisive:** equal depth, lock decided by the gap: falls of 8% since the open that opened within 3% of the last close; locked against free. **The law is dead as a cause** if they differ by under 10 bp. Second control: names already locked since yesterday that touch -10% again. The sort is dead if dumping names bounce as much.
- **Variants:** (a) main; (b) out after 60 minutes (TS60: 41.5 of the 72.7); (c) no waiting: bought at 15 minutes whatever the owners do.
- **Flow counted:** 1,728 touches before the news filter. Rest of day: owners dumping +0.8%, normal +1.9%, over +6% +2.9%. Equal depth: 359 locked +2.1%, 2,125 free +0.1%.
- **Price lacking:** the equal-depth comparison. TS60's 72.7 against its placebo's 37.3 proves little: the placebo fell less, and two points of depth alone are worth about 19 (PF45).
- **Arithmetic:** 55-70 against 17-18, nearly all of it TS60's own gain; the sort may add 10. About 130 a year. Capacity $25,000. Clustered in 2015-16: judge by days.
- **Data:** have. **Nearest:** TS60, FL66; in this round FH-04 (first hour, siblings as witness) and PX-06 (resting bids). Same event: test once, with three sorts.

## OF-04 He paid and he's gone
- **Story:** impact is rent paid for haste. It is given back when the payer stops, not when the price looks stretched. Everybody who fades a stretch mixes three cases: he has left, he is still there, he was never there.
- **Rule:** 12:30, ranks 1-600 at $20 or more, no news, free. Residual over 1.8 units since the open. Net sweeps to 12:00 in the direction of the move over **4%** (*pushed*) and in 12:00-12:30 under -2% (*turned*): fade at the market. A resting order at the residual's fair value (zero move against the sector) takes profit; the rest leaves in the auction.
- **Control:** pushed and *still* (last half hour over +2%), faded alike. **Dead** if gone less still is under 4 bp.
- **Variants:** (a) main; (b) quiet instead of turned (-2 to +2%); (c) auction exit only. For the table, not for trading: bill paid (over 8%) but price *flat*. We don't know its sign: TS37 and PF48 followed such flow and earned 3.1 and 3.6 in 6 of 6 years.
- **Flow counted:** 8,600 stretched a year; pushed and turned 585, pushed and still 1,480. Afternoon sweeps with the move: turned +0.5 to +0.8%, still +2.4 to +2.9%.
- **Price lacking:** the nine cells. PF28 (moves made with much sweeping come back 3.6, others 1.3) speaks for "pushed", nothing yet for "gone".
- **Arithmetic:** 8 against 4.5 (half of about 3 at midday, 1.2, hedge 1, reserve). 585 a year. Capacity $100,000.
- **Precision:** about 3,500 trades in six years at 100 bp of noise: error of the difference 2-3 bp, so 4 is just readable.
- **Data:** have. **Nearest:** PF28, PF23, TS69 and FL84 "after it ends" (0.3 in 30 minutes, found by the clock); CO-06 of this round sorts by the *last three days*, this by the last half hour. Test them in one table.

## OF-05 The leg that was pushed
- **Story:** two tested partners part without news. If one was swept away and the sweeper has stopped, that leg comes back; if the gap opened without sweeps in either, it is a repricing. The pairs trader who trades both legs pays twice and holds the innocent one.
- **Rule:** pairs and dates of LK64 (11:00-14:30, no news on either). Pushed leg X: net sweeps since the open along its own departure over 4%, partner's under 2% in size. One look 15 minutes after LK64's trigger: enter X against its move if its sweeps of those 15 minutes are under +2% along the move, otherwise no trade. Hedge: the *partner* in ranks 1-300, otherwise the sector ETF. Out when the gap has shrunk to a quarter, else in the auction.
- **Control:** gaps without sweeps in either leg, same trade in the leg that moved more. Second: X still being swept. **Dead** if pushed less unpushed is under 5 bp.
- **Variants:** (a) main; (b) no waiting for the stop; (c) enter when the *partner's* sweeps turn towards X against its own sector ETF (somebody closes the gap).
- **Flow counted:** none for the pairs themselves; count first. "Turned" and "still" separate the afternoon by 2 points as in OF-04.
- **Price lacking:** LK64 by leg and state. Known: 10.5 at 5.3 for both legs, 13.4 at 7.8 for the leg with abnormal volume, 6 of 6 years.
- **Arithmetic:** 15 against 6.5; a guess of 300-400 a year out of 1,400. Capacity $50,000.
- **Data:** have. **Nearest:** LK64, LL57. New: signed flow names the leg and the moment.

## OF-06 Who filled me?
- **Story:** resting orders far from fair value earn in ranks 1-200 (LL77: 7.1 at 2.2, t 6.4). Their loss comes from fills by someone who goes on. A quarter of an hour later one can see whether he does.
- **Rule:** LL77 as tested: ranks 1-200, 2.5 sigma from the sector-implied value, 10:00-15:15, all cancels. Fifteen minutes after a fill: net sweeps of these 15 minutes against our position over **5%**: out at the market. Otherwise fair value or the auction.
- **Control:** the same number of positions closed after 15 minutes at random (same hour, same loss so far). **Dead** if the closed ones, had they been kept, earn over 2 bp more than their exit.
- **Variants:** (a) main; (b) line at 10%; (c) decided by the *price* 15 minutes later, to show that flow adds to it.
- **Flow counted:** 69,571 fast bars in ranks 1-200, by sweeps in the filling bar, next hour's sweeps with the move: over 15% +1.2, 5-15% +0.3, around zero -0.7, against -1.5%.
- **Price lacking:** the path of LL77's fills by state.
- **Arithmetic:** 8 against 2.4, of which the witness adds about 1: at our own slopes a payer who goes on is worth 2-4 bp from then to the close, on a fifth to a quarter of the fills (the early exit costs half a spread of 1.1-1.5 *instead of* the auction's 1.2). LL77 fills 15,000 a year in ranks 1-200. True fill quality is the open question of the parent.
- **Data:** have. **Nearest:** LL77, TS102. New: the option is used after the fill, when it is nearly free.

## OF-07 Stopped out at the level
- **Story:** heavy breaks of ten-session highs and lows end there (PF33, faded: 8.4 at 7.3, t 8.3), the same bar inside the range doesn't. At a visible level households' stop orders fire together, at any price and once. When they are filled nobody is left.
- **Rule:** PF33's trigger (bar over 3 units on 3 times its volume, new ten-session extreme, no news), ranks 1-600 at $20 or more, `retail_ok`, free. In that bar at least 15 retail trades, and retail trades with the break less against it over 1.5 times the root of their number, **after subtracting the name's mean of the same score in its fast bars inside the range** (60 sessions; the size group's mean if under 5). Fade 5 minutes later, out MOC.
- **Control:** same breaks with retail neutral or against. Second: fast bars *inside* the range with the same retail score; if they fade as well, it is noise buying, not stops. **Dead** if with less against is under 5 bp.
- **Variants:** (a) main; (b) falls only (sell stops are commoner than buy stops); (c) ranks 1-300.
- **Flow counted:** 5,854 breaks in ten months (ranks 1-1000, over $20, news included). In fast heavy bars of ranks 1-300, 33% have retail clearly with the move, 14% against; in 601-1000 only 22% of bars have 15 retail trades at all.
- **Price lacking:** PF33 by retail's side.
- **Arithmetic:** 12 against 6.5; 600-900 a year. Capacity $100,000. The tick pilot disturbs late 2016-2018.
- **Data:** have. **Nearest:** PF33, FL81 (a touch alone fails), PF28. New: the owner of the orders at the level.

## OF-08 One auction or the next
- **Story:** fades still open at the end of the day gain at night *on average* (PF23: 3.9 to the close, 6.8 to the open; PF6: 6.5 and 11.7), while large fallers don't (PF45: 39.1 and 35.4) and names still stretched at 15:40 run on (PF24: 6.9). Households decide part of the night: what they bought net opens higher, what they sold lower (PF49: 4.1, t 7.3). Whoever already holds a position can take that for nothing.
- **Rule:** positions of OF-04, -05, -06, -07 and -11 open at 15:40. Default: no closing order, out in the *opening* auction, hedge kept. **Leave at the close** if one of two holds: retail net orders of the session (buys less sells over their sum, against 40 sessions; `retail_ok`) are in the outer third *against* our side, or the residual since the open is still beyond 2.5 units. OF-01, -02 and -03 always leave at the close.
- **Control:** the retail choice replaced by all signed flow (PF49's control: -0.7) and by coin. **Dead** if the nights kept earn under 2 bp more than the nights avoided.
- **Variants:** (a) main; (b) on PF23's trades (56,000: this is where it can be *measured*, do it first); (c) not over weekends and results.
- **Flow counted:** nothing new. **Price lacking:** PF49's effect inside the names we happen to hold, and in outer *thirds*: its 4.1 belongs to 2% tails, so expect 1-2.
- **Arithmetic:** +2.9 from the night as such (PF23), +1 from the choice, on about 60% of the trades; extra cost about 0 (one auction instead of another); a night's risk. About 3,000 positions a year without OF-06, so 1,800 nights.
- **Data:** have. **Nearest:** PF49, PF24, PF39, PF23's "next open". New: an exit rule, not a position with its own cost.

## OF-09 Nobody at home
- **Story:** a company that buys back its own shares leans against weakness; outside its window it may not (or doesn't). Losers without that buyer fall on in the first half hour. Found in the controls of FL63: day losers bought at the close and sold at 10:30 earned -2.7 with an active issuer, -10.1 in the blackout, -10.0 without repurchases (t -4.6, -5.2; 0 of 6 years). TS90 shows when: -0.2 to the open, -6.1 to 10:00.
- **Rule:** ranks 1-500, down over 1.5 units against the sector over the *whole* last session, no news then or overnight. No repurchases in the last two quarterly reports, or inside the blackout (as in FL63). Short in the **opening** auction, cover at 10:15 at the market. Hedge: the losers *with* an active issuer.
- **Control:** difference in differences: repurchasers against others, inside against outside the window, matched by rank and volatility. **Dead** if the issuer explains under 4 bp. Mirror: winners must not show it.
- **Variants:** (a) main; (b) out at 10:00; (c) both groups pooled, sector hedge.
- **Flow counted:** the last hour's sweeps add at most 3 bp, alike for losers and winners: left out.
- **Price lacking:** the open-to-10:15 part by group. Warning: CF23, late losers from the open to 10:30, earned only 2.1 (ranks 1-500: 3.5 at 6.2); the issuer must bring the rest.
- **Arithmetic:** 8 against 6; about 1,500 a year, bunched in the weeks before results. Capacity $100,000.
- **Data:** have. **Nearest:** FL63, CF23, TS90. New: the control read as the trade, and the entry moved to where the loss happens.

## OF-10 The bank with a switch
- **Story:** in an accelerated buyback the bank must buy a known amount and gains by buying dips (CF12: down 1 sigma at 11:00, bought: 14.3 at 8.0, t 3.1; control -2.6). It isn't there every day.
- **Rule:** CF12's trade, only if net sweeps 10:00-11:00 are over +2% while the price is down.
- **Control:** same programme, sweeps under 0. **Dead** if the difference is negative; it can't be proven, there are too few.
- **Variants:** (a) main; (b) as a mere weight (1.5 and 0.5) on CF12.
- **Flow counted:** none. **Price lacking:** CF12's 513 trades by state.
- **Arithmetic:** 18 against 8, 35 a year. Not a stand-alone test: an added cut when CF12 is run again. Capacity $50,000.
- **Data:** have. **Nearest:** CF12, FL62.

## OF-11 Up while they sold
- **Story:** in one stretched name out of seven the aggressive orders went *against* the move all morning, and still do. The price was lifted by quotes, not by buyers. Two of us disagree about the end: if the quoters knew something it stays; if they only stepped back, it returns, helped by the flow.
- **Rule:** as OF-04, but net sweeps to 12:00 against the move (under 0) and in 12:00-12:30 under -2%: fade; resting exit at fair value, else the auction.
- **Control:** OF-04's "pushed and still". **Dead** under 5 bp gross, or if a move made *without* sweeps either way does as well.
- **Variants:** (a) main; (b) both windows under -2%; (c) ranks 1-300.
- **Flow counted:** 1,280 a year; afternoon sweeps against the move by 1.8 to 2.4%, same side as the move in only 29-36%.
- **Price lacking:** the cell. Bad omen: TS68, flow against the price, earned 0.3 (all signed trades, any move).
- **Arithmetic:** 6 against 4.5. Capacity $100,000. **Data:** have. **Nearest:** TS68, PF23. New: sweeps instead of all trades, and only stretched names.

## OF-12 He is back this morning (benchmark, expected to fail)
- **Story:** three days of one-sided sweeps and a first hour that agrees: the order is alive. It is the best forecast of flow we have. If even this earns nothing, following flow is closed for good.
- **Rule:** ranks 1-600, free, net sweeps over 2% on one side on each of three sessions; S(09:30-10:30) over 2% on that side; residual move since the open under 0.5 units with him. 10:30 with him, out MOC.
- **Control:** the same runs with a flat or opposite first hour. **Dead** under 4 gross or under 3 of difference.
- **Variants:** (a) main; (b) line at 4%; (c) runs of five days.
- **Flow counted:** rest of day +2.6 to +3.5%, same side 72-77%; control +0.5 to +1.1%.
- **Price lacking:** everything. At 4.5 bp per 1% the ceiling is 12; TS70 says that predictable flow earned zero.
- **Arithmetic:** 3 against 4. About 1,300 a year. **Data:** have. **Nearest:** PF12, FL16, TS70.

---

## A note for the whole library: the clock for losers
Losers stand still overnight and fall from the bell to about 10:00 (TS90: -0.2, then -6.1). Rules that *buy* losers in the opening auction pay for that; rules that sell them there are paid. Check, with older
trades, whether buying at 10:00-10:15 beats the auction after its half spread. A change of order type, not a trade.

## Rejected, with the reason
- **Block that swept the book** (dealer at a discount): next half hour's sweeps go on in 57-61%, after an equal sweep without a block in 55-62%. No footprint.
- **Algorithms chasing a big print:** ordinary volume after a block 1.7 instead of 1.5 times normal for five minutes, too short to pay.
- **A big cross ends the search:** flow goes on just the same (+2.3 to +3.0 against +2.9 to +3.3%).
- **Shorts locked out of A press its peer B:** 2,747 locks against 2,250 near misses; peers' sweeps 0.0 and +0.5% afterwards. Nothing moves next door.
- **The visible pair order** (opposite sweeps in the same bars): 10-13 pair-days a year against 1-2 by chance.
- **Leave when the payer comes back** (exit by flow after the entry): after a turned 6% fall 15 minutes of net selling over 6% appear again in 89% of cases, and then the rest of the day is only -0.4%, 55% negative. A trigger that nearly always fires chooses nothing; at 1.2 bp per 1% an hour it saves less than half a spread in ordinary names. Only OF-06's single look survives.
- **Let his last child orders fill you** (resting entry while forecast flow is still slightly with the move): saves 1.5 bp, but waiting has cost 1.9-2.1 (FL85, LL51 by limit), and forecast flow and adverse fill are the same thing.
- **Baskets ridden in the fund** (from PF5's wrong sign): with 30% more members swept one way than the other, members go on by 0.7-1.0% in the next half hour, the fund by nothing (0.02-0.03).
- **Patient buyer with a price limit:** flow doesn't depend on price in any lasting way (480,000 half hours).
- **Failed in the dark, now lit:** 1.1% at every level of dark volume.
- **Time slots of a parent order, icebergs, wholesalers hedging retail, retail before the bell:** correlations of 0.00-0.06, or no events.
- **Five days of runs at the open:** mostly a habit of the name; after demeaning, 2.7 at best against 2.4.
- **Month-end deadline orders:** next-day persistence 69%, like any day.
- **"The last half hour belongs to him" as a trade:** 2-3% of the window's volume at 0.8 bp per 1%: 1-2 bp against 2.5.
- **Runs in ETFs, members against fund, breadth of sweeps in SPY:** ETF runs go on in 62% (2.2%); fund and members don't forecast each other (0.02-0.07); LL80, TS21 and LL106 found nothing.
- **Named seller above 10%:** goes on in 54-71% of cases, but CF7 is this trade: 75 cases. **Vesting days:** no volume at all (and CF5, NE29).
- **Transition by one manager from 13F:** 5-9 live runs a day in the whole market; six in one list don't exist, chance matches do.
- **The wall** (same high to the cent): 120-140 a day, but TS57 has the story and nothing in our flow tells whether the seller is filled.
- **Longs sold it, or shorts did** (PF12 with FT21's short share): two known signals added; belongs to a model, not to this list.
- **Evening blocks away from the close:** under two a day, usually none. **Contingent trades:** marks empty before 2016, TS80 paid nothing.
