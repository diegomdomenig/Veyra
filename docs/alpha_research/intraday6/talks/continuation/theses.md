# Continuation: rescue of small continuation effects (CO)

*Round 6, pair "continuation", 2026-12-22. 14 ideas, best first. "T5" is turn 5 of `conversation.md`, where a count or argument stands. All counts are of events, volume and signals on 2012-2017 (mostly 2013 and 2015); no return after an event was computed. Bp are per trade, on the money of one side.*

**What the pair learned, in four lines**
1. The tape's signed flow is very predictable (T2, T3) and worth nothing: its sign belongs to the impatient, not to the large. On days when a ten-percent owner bought 10-40% of the volume, signed flow was 0.03 deviations, volume +0.59 (T8). A large order makes the price deaf in *both* directions (T10). So the side must come from a name, a contract or a calendar, never from the tape.
2. FL7's habit has a half-life of 6 to 8 sessions (T2, T3) and is limited by noise: best weights lift its decile from 2.3 to 2.7 only. It is a component, not a trade.
3. The last-half-hour habit and the first-half-hour habit of the same stock are correlated -0.21 / -0.20; both are unrelated to the night's habit (T7).
4. A small effect is saved by sharing its spread with another effect, by timing a trade that is made anyway, or by an instrument that costs half a basis point.

**Units used below.** *Unit*: a move over its usual size for that window (`D.vol`). *Habit L / N / F*: a stock's average sector-relative return of the last half hour (15:30 to the official close; 40 sessions, half-life 8), of the night (63 sessions, equal weights), of the first half hour (opening print to 10:00; 40 sessions, half-life 15), all sessions before today, cross-sectional z-scores in ranks 1-1000. In bp: L x 1.45, N x 1.65, F x 1.88 (from the tested deciles of FL7 and FL23). *Sweep flow*: `iso_b` less `iso_s` over volume, z-score across ranks 1-1000. *Run*: in the outer third of sweep flow on the same side on each of the last three sessions. *Tape exit*: at the market, average of the last minutes given.

---

### CO-01 The night book through four doors
- **Story:** the overnight book is traded anyway, always by the closing and the opening auction. In ranks 1-500 the door at 15:30 costs the same (half a spread 0.8-1.3 against 1.2). A stock that is lifted into every close should be bought before the lift; one that is pressed should be bought after it. The payer is whoever supplies the repeated closing demand of others; he can't refuse, because it isn't known on the day who sends it. It lasts because 1-3 bp don't pay for a trade of their own.
- **Rule:** PF36's score (seven parts, 5% tails, ranks 1-500) computed at 15:25. Entry: if side x L > 0.5, buy or sell at 15:30 at the market; otherwise market-on-close. Exit next morning: if side x F > 1.0, leave at 10:00 at the market; otherwise market-on-open. The two decisions are separate. Hedge: SPY with overnight beta on the net of the book. $25,000 a name, about 45 names a day.
- **Measure:** the *difference* to the same names through the two auctions.
- **Control:** doors chosen by L and F of a random stock of the same sector. **Kill:** difference under 0.4 bp per trade.
- **Variants:** (a) main; (b) entry door only; (c) all ranks 1-1000, early door only where 1.45 x L exceeds half a spread less 1.2.
- **Arithmetic:** the early door is used in 31% of trades with 1.6 bp expected, the late exit in 16% with 2.9 less 1.5 of extra cost. Together +0.7 net per trade over the whole book. Gross 5.7 (PF36 in ranks 1-500: 4.7) against 3.4; 11,000 a year. Capacity: that of the night book.
- **Data:** have.
- **Nearest:** CF37, CF36(c). They chose by one net score between fixed times for daily orders; here each end has its own habit, and the two are known to be opposed (T7).

### CO-02 The Fed's clock
- **Story:** in its purchase programmes the New York Fed announced maturity range, size and time window of each operation in advance. It buys without regard to the day's price. Dealers must own the bonds before the window closes to sell them to it, and they compete for them in the hour before. Afterwards what they did not manage to sell (offered less accepted) is unwanted inventory. The payer is the Fed, by mandate. It isn't arbitraged away because the arbitrageur is the dealer himself, who wants to be paid for his balance sheet; the effect on yields on the day is documented, the path inside the day in TLT hardly.
- **Rule:** days with a purchase of maturities over 10 years. Leg 1: buy TLT at 09:45, sell in the last two minutes before the window closes (10:58 for an 11:00 close; same distance for afternoon windows: in 75 minutes before the close). Leg 2, only if the result is published: offered over accepted against the last 20 operations of that maturity range; highest third: short TLT from 5 minutes after publication for 120 minutes; lowest third: long. No hedge.
- **Control:** days whose operation is in maturities under 7 years; the same clock on days without an operation. **Kill:** leg 1 under 2 bp more than the short-maturity days.
- **Variants:** (a) leg 1; (b) leg 2; (c) leg 1 weighted by size of the operation over the last 20.
- **Arithmetic:** 1 bp of yield is about 17 bp of TLT; a third of that is 5-6. Cost 0.7-1.2. Roughly 200 leg-1 days in the whole sample (January 2012 to October 2014, so some 75 a year; the exact number comes with the table), then none until March 2020. Noise about 25 bp a trade: standard error 1.8 on 200 days, so 5 bp would show at t near 3 in sample. Capacity: millions.
- **Data:** must be built: the New York Fed's table of Treasury operations (dates, windows, ranges, offered, accepted), free, under 1 MB. The usual windows in T9 are from memory: take them from the table, and the *announced* time, not the actual one.
- **Nearest:** CF19 (Treasury auctions at 13:00, supply not demand), FL55 (month-end). No idea in the list uses the Fed's operations.
- **Weak spots:** the programme ends in October 2014; in 2020-21 there were several operations a day and hardly a quiet control day (T10).

### CO-03 The trend day, bought and left by the tape
- **Story:** funds with leverage must buy after a rise and sell after a fall, in proportion to the day's move, before 16:00; option dealers who are short gamma do the same. The amount is known by 15:30. The payer is the holder of the leveraged fund. The effect is known (TS2, FL1, TS1) and was thrown out because every trade was charged a closing auction (1.2) that costs more than SPY's whole spread (0.5).
- **Rule:** SPY, QQQ, IWM, XLE, SMH, KRE. At 15:30, move since the last close over 1 daily sigma: with it, at the market; out at the market 15:52-15:54. Weight by |move| up to 2 sigma; double weight if yesterday's VIX was over 20 (TS2: 14.2, t 4.3, 512 trades, 5 of 6 years), half if under 13. No hedge. 0-6 a day.
- **Control:** the same funds on days when only their *overnight* gap made the move and the session was flat (the leveraged fund still trades, trend followers don't): shows which of the two pays. **Kill:** under 2 bp at the tape exit.
- **Variants:** (a) main; (b) out in the closing auction (TS2 as tested); (c) half the position already at 12:00 where SPY's move since the last close is beyond 2 deviations of its last 60 sessions at that time (LL103's control row: 11.2, t 2.4, 105 days; its neighbours TS6, TS9, TS24 found nothing: T12).
- **Side test, same module:** TLT, and HYG less beta x SPY, and LQD less beta x TLT, own move at 11:00 over 1 unit, out 15:30 (does duration, credit or equity carry TS17's 2.9-5.9?).
- **Arithmetic:** 3.5-4 (TS2 4.8, FL1 3.7; leaving at 15:53 gives up part of it: FL1 from 15:45 still made 2.4 of its 3.7) against 1.4 (mean of the six whole spreads: SPY 0.5, QQQ and IWM about 0.9, XLE, SMH, KRE about 2); 400 a year, but the six funds move together, so about 150 bets. If the last six minutes hold more than 1 bp of it, (b) wins in the three sector funds: the auction costs them no more than the tape. Capacity: millions.
- **Data:** have.
- **Nearest:** TS2, FL1. Different: the cost, the choice of funds by spread, the exit.

### CO-04 The dip that meets a named owner
- **Story:** ten-percent owners report every trading day within two sessions. While an owner is part way through an order he is back the next day with 57-62%, against 19-23% after a single day (T8); once he has used 25-85% of what Rule 144 lets him sell in three months, 82-85% of name-days are followed by another sale within a week (T9). He is patient and price-sensitive: 74% present after a gap down, 43% after a gap up; sellers mirrored. A stray fall runs into him. The payer is the man in a hurry on the other side. It lasts because it takes a reading of forms, is rare, and sits in mid and small caps. Same kind: the bank in an accelerated buyback (CF12, 14.3).
- **Rule:** ranks 1-2000. State, known before the open: (i) a non-officer ten-percent owner with purchases (or sales) on at least 4 of the last 10 sessions, the last one 1-2 sessions ago; a seller also qualifies with 3 or more sale days in 91 days and 25-85% of his ration used (ration: the larger of 1% of the shares and one week's volume); or (ii) sessions 2-40 of an accelerated buyback (buy side only). Trigger: at 11:00 the stock is 0.5 daily sigma (residual to the sector) *against* the owner's side, no news since the last close. Enter with a limit at the last price for 15 minutes, then at the market; out by the tape 15:50 in ranks 1-500, else in the auction. Sector ETF. $25,000. 0-3 a day.
- **Control:** same dip, owner just as large, whose last trade is 5-10 sessions old. **Kill:** under 5 bp better than the control.
- **Variants:** (a) main; (b) trigger at 1 sigma; (c) as a permit: PF23, LL57 and LK64 trades doubled where the owner stands on their side, dropped where he stands against them.
- **Arithmetic:** 15 against 8.5 (55-58% of cases are outside ranks 1-1000); about 250 a year (45 buyer and 95 seller days more than 0.5 sigma from the last close at 11:00, not sector-adjusted, 2012-2017: T8; some 100 of buybacks: CF12 had 85 a year at one normal move by 11:00, about 0.6 daily sigma). By part: owners 12-15 without any return evidence yet, buybacks 14 (CF12), so the two must be reported apart. Capacity $25,000-50,000 a trade.
- **Data:** have (`insider_trades`, code `S`/`P`, `accepted`); the ration is computed in `data/research/intraday/r6/pairs/continuation/cnt7.py`. Joint filers must be merged by accession number.
- **Nearest:** CF12, CF7, EV116. New: the series as a state, the ration, and the use as a permit for dips rather than a drift.

### CO-05 One ticket from the last half hour to the next open
- **Story:** the lift into the close (2.3) and the night's habit (2.9) are two books with two round trips. They are uncorrelated (T7) and adjacent in time, so where both point the same way one ticket collects both. The payers are those who meet other people's repeated closing orders, and those who want to be flat overnight.
- **Rule:** at 15:30, ranks 1-500, score = 1.45 L + 1.65 N, each first shrunk by its own reliability (the correlation of the habit's odd and even sessions). Trade where the score exceeds 4 bp and both parts have the same sign; in at the market 15:30, out market-on-open. Hedge: SPY on the net. About 15 a day.
- **Control:** N alone in the same names, close to open; and pairs of habits drawn from different stocks. **Kill:** if it doesn't beat N alone by 1.5 bp.
- **Variants:** (a) main; (b) L read separately for 15:30-15:50 and 15:50 to the auction, each precision-weighted by the day's variance; (c) top 10 a day only.
- **Arithmetic:** 4.5-5 after shrinkage against 2.6; 3,500 a year. In ranks 501-1000 only the night alone survives (T7).
- **Data:** have.
- **Nearest:** FL7, FL23, TS92, CF34. New: windows built from adjacent habits that share a spread. If CO-01 works this is its stand-alone twin; don't count both.

### CO-06 Strangers and regulars
- **Story:** a burst of sweeps in a stock where nobody has swept for days is a stranger in a hurry: when he is finished, the price comes back. Where the same side has swept for three days the crowd returns tomorrow and the level holds. PF28 found that moves made by sweeps, exchange and retail trades come back 3.6, others 1.3, but never asked which kind of sweep. The payer is the stranger.
- **Rule:** 13:00, ranks 1-600 at $20-300, no news, not under Rule 201. Residual move since the open over 1.5 units, and sweep flow since the open over +1 on the side of the move. *Stranger*: average sweep flow of the last three sessions on that side under 0.3. Fade the stranger; in at the market, out by the tape 15:30. Sector ETF, netted over the book. About 10 a day.
- **Control:** the same with a run on the side of the move (regulars), faded. **Kill:** strangers less regulars under 2 bp.
- **Variants:** (a) main; (b) out in the auction; (c) retail flow in place of sweeps, to see whether PF28's 3.6 was retail.
- **Arithmetic:** 6 against 4.5 (half of about 4 at 13:00, half of about 3 at 15:30, hedge 1); 2,500 a year.
- **Data:** have.
- **Nearest:** PF28, PF23, TS70. New: the memory of the flow decides about the fade. Both answers are useful.

### CO-07 The trend day in the stocks that lag
- **Story:** on a trend day the hedged stock book throws away the part that goes on. The last half hour carries the index further (TS2), a high-beta stock carries it further still, and a stock that has not yet kept up with its beta has a small catch-up on top. The payer is the leveraged holder, as in CO-03.
- **Rule:** SPY beyond 1 daily sigma at 15:30. Ranks 1-200, beta over 1.2, no news: the 20 names whose residual since the open is furthest *behind* the market's side and whose L is not against it. With the market at 15:30, out by the tape 15:52-15:54. **No hedge.** One bet a day: size the basket like one index trade.
- **Control:** 20 names of the same beta that *lead*; and beta x SPY. **Kill:** if it doesn't beat beta x SPY by 1 bp.
- **Variants:** (a) main; (b) hedged against beta x SPY (measures the lag alone); (c) VIX over 20 only.
- **Arithmetic:** index leg 4 x beta 1.4 = 5.5, lag and habit 1.5: 7 against 2; 75 days, 1,500 trades a year, but only 75 independent bets.
- **Data:** have.
- **Nearest:** TS2, LL64, LL75, PF6 (a two-sided reversal score, not this: T7).

### CO-08 Rest where a giant stands
- **Story:** a large patient order dampens the price on both sides (T10: answer to sell and buy sweeps both 0.3 deviations smaller on days when an owner trades 20-40% of the volume). Its side can't be read, but a supplier of liquidity doesn't need it: he needs strays that come back. The payer is the stray. Others do rest there, but they are paid by the millisecond; at 2.5 sigma and five-minute patience there is room (LL77).
- **Rule:** ranks 1-1000. Loud and deaf by 10:30: volume since the open over 1.3 of normal, and realised movement of 5-minute residuals, given that volume, in the lowest fifth of the cross-section, each against the stock's own 20 sessions. No news; no signed takeover (exclude targets in `merger_terms`, and names moving under half the median stock). 10:30-15:15: resting orders on both sides at 2.5 residual sigma of LL77's fair value, renewed every 5 minutes, cancelled on news and SPY jumps. Exit: resting at fair value, else at the market 15:30.
- **Control:** equally loud names whose price is *not* deaf; deaf names with normal volume. **Kill:** under 3 bp better than loud and hearing.
- **Variants:** (a) main; (b) the same state on each of the last two sessions as well (today is such a day again with 26-31% against 5%: T11; movement is back to 0.92-0.94 of normal: T12); (c) 3.5 sigma.
- **Arithmetic:** LL77 made 3.8 in ranks 201-1000, 7.1 in ranks 1-200; here 5-6 against 2.5 (part of the exits cross the spread at 15:30); 1,200 fills a year.
- **Data:** have.
- **Nearest:** LL77, TS57 (heavy volume without progress as a *breakout* signal: nothing). New: presence as a permit for resting orders.

### CO-09 The clients come on the third day
- **Story:** the broker's note is out on day 0; the client's committee meets later. After 29,500 upgrades and downgrades (2012-2016, ranks 1-2000; target changes are not in this count) sweeps are *against* the note's side on day 0 (-0.07 deviations, standard error 0.006), +0.01 on day 1, +0.05 on days 2 and 3, +0.04 on day 4; downgrades alone -0.09, +0.01, +0.07, +0.07, +0.06. Retail is with it on days 0 and 1 and then gone (T12). The payer is the public that has bought the dip of day 0. EV126's control, the least influential brokers *faded* from the close of day 0 for three sessions, lost 10.3 (t -2.1, 5,792 trades, ranks 1-1000, up- and downgrades).
- **Rule:** downgrades (`events` kind `rating`, side -1), ranks 1-1500, no results in the last two sessions. Short market-on-close of day 1, out market-on-close of day 4. Sector ETF.
- **Control:** the same names, close of day 7 to close of day 10. **Kill:** under 6 bp.
- **Variants:** (a) main; (b) inside the session: days 2 and 3 only, 10:00 to 15:50, where sweeps are on the note's side by 10:00; (c) upgrades, long (weaker flow: +0.03); (d) in at the close of day 0, as EV126.
- **Arithmetic:** 7-10 against 4.9 for (a), about 1,500 a year; EV126's 10 began a day earlier, so part of it may be gone. The flow alone would be worth 1-1.5 a day; the rest must be slow information, or luck of a control.
- **Data:** have.
- **Nearest:** EV126, EV131, LK27. New: the wait of a day, the sign of day 0, the reason why.

### CO-10 A seller with more than half left
- **Story:** a ten-percent owner reports a sale and still holds more than half. He sits on every rally until he is done. Buyers who see the form think the bad news is out; it has just begun. CF8's *control* measured it from the wrong side: such stocks, bought for five sessions, lost 38.8 (t -2.8, 5 of 6 years negative, 2,071 trades).
- **Rule:** Form 4 of a non-officer ten-percent owner with open-market sales on at least two dates in the last 85 days and over half of what he held before them still left (`more` in `f215_handed_out.py`), known before 09:25: short market-on-open, out in the closing auction of the fifth session. Not twice within five sessions. Sector ETF; borrow cost charged.
- **Control:** owners' reports of sales that leave under 5% of the holding. **Kill:** under 20 bp over the five sessions.
- **Variants:** (a) main; (b) report accepted 09:35-15:00: short one minute later to the close, then as (a); (c) only with 25-85% of the ration used.
- **Arithmetic:** 25-30 against 5.6 plus borrow. The control had 345 a year; without overlapping reports of the same owner perhaps 150-200, and they cluster in a few hundred names, so its t of 2.8 is generous.
- **Data:** have.
- **Nearest:** CF7, CF8. It is the reverse of a control: count it as one look already spent.

### CO-11 Two crowds with opposite memories
- **Story:** three days of one-sided sweeps on one side, three days of one-sided retail trades on the other. Next day both go on (+0.29/0.34 and +0.44/0.26 deviations: T7). Retail runs lose 3.9 on the day after (PF12's control). PF12's own 3.3 is partly the same thing seen twice, because its flow measure leaned against retail by arithmetic (T3). Where both crowds are truly present the two should add. The payer is the public.
- **Rule:** ranks 1-1000, `retail_ok`; run in sweeps, retail flow in the outer third on the *other* side on each of the last three sessions. With the sweeps, market-on-open to market-on-close. Hedge: SPY on the net. About 8 a day.
- **Control:** retail run alone; sweep run alone. **Kill:** if it doesn't beat the retail run alone by 1.5 bp (then only the public matters).
- **Variants:** (a) main; (b) out by the tape at 12:00; (c) five days.
- **Arithmetic:** 5.5 against 2.7; 2,000 a year.
- **Data:** have; the tick pilot disturbs retail marks from October 2016.
- **Nearest:** PF12, F-01, S-02. New: the conjunction, on a clean measure.

### CO-12 Behind the regular
- **Story:** when a stray order hits a stock in which the same side has swept for three days, the next buyers are already on their way. A resting order on *their* side of the market fills against the stray. B's objection stands (T6, T12): the regulars are a crowd, and they buy less when the price is under their average.
- **Rule:** LL77 as tested, ranks 1-200, but only the buy order in names with a buying run and only the sell order in names with a selling run. Exit at fair value or in the auction.
- **Control:** the forbidden side in the same names. **Kill:** permitted less forbidden under 3 bp.
- **Variants:** (a) main; (b) ranks 201-500; (c) as an execution rule: any trade of ours against a run rests at the touch for 10 minutes, any trade with a run goes at once; measured as saving per trade.
- **Arithmetic:** 8 against 2.2; 1,300 a year; free to test on top of LL77.
- **Data:** have.
- **Nearest:** LL77, S-12.

### CO-13 Lifted at the close, let down after the open
- **Story:** names with a habit of rising in the last half hour have a habit of falling in the first (-0.21 / -0.20: T7). That is what repeated closing pressure looks like. Nobody holds both halves in one hand. The payer is the investor who buys at every close.
- **Rule:** ranks 1-300, score F x 1.88 less 0.5 x L x 1.45 for names whose *yesterday's* last half hour also went the habit's way by over 0.5 unit. Top and bottom 5%: market-on-open, out at 10:00 at the market. Hedge: net. About 30 a day.
- **Control:** the same with yesterday's last half hour against the habit. **Kill:** under 1.5 bp more than F alone.
- **Variants:** (a) main; (b) as an exit rule: a long that would leave in the opening auction leaves there without exception if L is over 1; (c) out at 10:30.
- **Arithmetic:** 4.5 against 3.5; 7,500 a year. Marginal as a trade, free as a rule.
- **Data:** have.
- **Nearest:** FL7 (first half hour, 20 sessions: 3.3 at 7.4), P5-05.

### CO-14 Whose habit is it?
- **Story:** if repeated closing demand comes from money flowing into funds, the habit belongs to the fund and all its active holdings share it; a hundred holdings cut the noise that limits FL7. Objections (T8): fund flows last longer than 6-8 sessions, and hundreds of holders cancel out into style. B gives it 25%.
- **First step, no trade:** are the last-half-hour residuals of co-held stocks more alike on the same day than at 12:00-12:30, and more than in a random owner graph with the same sizes and styles? If not, stop.
- **Rule, if it passes:** each manager's habit = precision-weighted mean of the last-half-hour residuals of his holdings (active 13F weights, as `known`) over 10 sessions; a stock's score = ownership-weighted sum over its holders, plus its own L. Ranks 1-500, top and bottom 2%, 15:30 at the market to market-on-close.
- **Control:** the random graph. **Kill:** under 1 bp more than L alone.
- **Variants:** (a) all holders; (b) index families only; (c) without them.
- **Arithmetic:** 5 against 2.5; 5,000 a year.
- **Data:** have.
- **Nearest:** FL7, PF1, LL39.

---

## Rejected, with the reason
- **Dip under a multi-day sweeper** (T3): in 40% of cases he is gone, and "he" is a crowd, not a buyer with a plan (T4, T12); TS68 earns 0.3.
- **The late clock** (behind schedule on quiet days, T5): he follows volume, the same share whatever trades (T6).
- **The order hurries before results** (T7): it slows down (+0.22/0.23/0.25 against 0.30/0.30/0.35).
- **Sweepers chase harder on trend days** (T7): no more than the whole tape.
- **The buyer's price limit** (T6): his price sensitivity doesn't repeat from day to day.
- **The wall with a side** (weak answer to selling when a buyer rests, T9): both sides are equally deaf (T10).
- **Owner at work, open to close** (T8): he is a shock absorber, he doesn't push (T9).
- **Rule 144: he must stop at the limit / starts again on day 91** (T9, T12): true, five to ten events a year each.
- **The hidden list** (names swept together, T5): exists, a third of the name's own signal, adds nothing; perhaps one more graph for LK3.
- **Sector habit in sector funds** (T6): FL7 is already relative to the sector, and the fund's own return *is* the members' average (T7).
- **Large news gap from the auction to 10:30** (T10): is NE68.
- **Credit move without duration and equity** (T10): only a side test in CO-03; agreement with SPY helps TS17, so the slow part isn't pure credit.
- **Heavy breakout with a known buyer** (T2): PF33 is earned by fading; and a veto for sweep-made moves would drop the better half of the fades (T4).
- **Be the shares he sweeps** (near sell limit, T4): TS102's distance, and it sells the drift one is betting on (T5).
- **Join the order that came back this morning** (T2): enters after the order has traded, units of flow aren't bp (T3).
- **Mergers with a floating ratio** (T9): 3 of 102 agreements.
- **Volume bursts as the other man's clock** (opening A): the toll is about 1 bp a burst (TS70).
- **FL7 with better weights alone** (opening A): 2.7 in the decile, 3.7 in the top 2%, at best 4.9 with half the noise.
- **The country's backlog** (was CO-15): SPY with the market-wide sweep flow of the last three sessions, which is correlated 0.21 / 0.17 with the next one. Line 1 of this page speaks against it (flow isn't price), LL106 found nothing in fund flow for SPY (TS22, market-wide flow, has no result in the table), and 100 bets a year leave a standard error of 3 bp on an expected 5: it can't be judged here (T14).
- **The averaging window of convertibles** (T9): is W-05.
- **Wait for a burst against you before sending an order** (T14): the toll of about 1 bp is real (TS70), but a burst of that size comes in about one bucket in a hundred per side; it saves nothing.

## Enter or leave between 09:35 and 15:55
Both ends: CO-02, 03, 06, 07, 08, and 04 in ranks 1-500. One end: CO-01, 04, 05, 12, 13, 14, and the session variants of 09 and 10. Neither: CO-09, 10 and 11 in their main form.

## Order of testing
Cheap and decisive first: CO-03 (a repair of cost on tested trades), CO-01 (a difference on an existing book), CO-06 and CO-12 (one flag on tested rules), CO-04 (named owners). CO-02 needs its table. CO-01 and CO-05 are one effect, CO-03 and CO-07 another: count each pair once.
