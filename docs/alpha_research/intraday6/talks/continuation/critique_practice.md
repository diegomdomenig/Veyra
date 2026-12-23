# Critique "continuation": practice

*2026-12-22. Events counted from parquet files (2012-2017; two numbers: 2013 / 2015). Five looks into the trade store, all at FL7. "My" gross is a guess.
"Error": standard error over six years, scaled from the tested relative by number of trades.*

## Three facts for the whole list

1. **When the closing habit happens** (store, FL7, 20 sessions, decile; bp after an entry at 15:30):

| ranks | after 5 min | after 15 min | last bucket | official close |
|---|---|---|---|---|
| 1-200 | 0.2 | 0.4 | 2.1 | 2.0 |
| 201-500 | 0.4 | 0.9 | 2.4 | 2.2 |
| 501-1000 | 0.4 | 0.6 | 2.5 | 2.4 |

 It survives in ranks 1-500 (t 12-14): good for CO-01 and CO-05. But two thirds or more comes after 15:45, and the closing print adds nothing. **15:30 is the wrong door.**
2. **Whoever holds the night on to 10:00 gives it back.** FL23: 1.6 to the open, -0.8 to 10:00. TS90: -0.2, then -6.1. PF36: 5.3 to the open, -0.7 to the next close. So "leave at 10:00 instead" starts 2-6 bp behind.
3. **Many kill lines lie below the noise:** CO-02, 04, 06, 08, 11, 12.

## Verdicts

**CO-01 · night book, four doors: repair, 7.** Clean inputs, cheap, large sample (error of the difference 0.1-0.2).
*Objection:* the late exit is worth 2.9 by the file's own arithmetic, less 1.5 of cost, less the 2-6 bp that night positions lose by 10:00 (fact 2). It loses. The early entry is too early, and scoring at 15:25 instead of 15:40 changes the book for no reason.
*Repair:* entry door only. PF36's score at 15:40 as tested; if side x L > 0.5, at the market 15:42-15:44; otherwise market-on-close. Always out market-on-open. No early short under Rule 201. Variant: 15:30. Dead under 0.15 a trade over the book, or if a random stock's L does as well.
*Numbers:* L is worth 1.2 per deviation in ranks 1-500, not 1.45; some 80% is left at 15:42. 31% x 1.1 = **+0.3 a trade, not +0.7**. Whole trade: 5.0 at 3.2.

**CO-02 · the Fed's clock: repair, 8.** Best story of the file: forced buyer, public clock, 1 bp of cost, not among the 924.
*Objections:* (i) The control breaks in 2012: from memory, that programme *sold* short maturities. (ii) Error 1.8, of a difference 2.3-2.5: a line of 2 is a coin toss. (iii) 09:45-10:58 contains the 10:00 data. (iv) Publication minutes may not be in the table. (v) 2018-2021 has purchases only from March 2020, with several windows a day.
*Repair:* purchases only. Main control: same weekday and clock without an operation over 10 years, same share of 10:00 releases; short *purchases* only for 2013-14. Leg 1 alive if it makes over 3.5 and beats the control by 2.5. Leg 2 starts 10 minutes after the window closes, reported apart. Judge only on days with one long operation. My 5 at 1.

**CO-03 · trend day by the tape: repair, 7.5.** Counts confirmed: 395 trades on 150 days a year. Error about 1.1.
*Objection:* the exit throws away more than it saves. FL1 makes 3.7 from 15:30 and 2.4 from 15:45, so leaving at 15:53 keeps about 2.6 of 3.7. Lost 1.1, saved 0.7-0.9 in SPY, QQQ, IWM and nothing in XLE, SMH, KRE. The gap-only control has 26 trades on 18 days a year (error 4): it can't refute anything. TS2 without its VIX-over-20 cell: 3.4.
*Repair:* out at the market **15:58-15:59** in SPY, QQQ, IWM; closing auction in the three sector funds. Same size at every VIX as main, the VIX weight as variant. Control: moves of 0.5-1 sigma, same clock. Dead under 2 gross. Drop the noon variant (its neighbours failed). My 3.7 at 1.5.

**CO-04 · dip that meets a named owner: repair, 7.**
*Objections:* (i) One normal move by 11:00 is **0.85** daily sigma (counted), not 0.6. So 0.5 sigma is 0.6 normal moves, far shallower than CF12's trigger. (ii) The buyback arm *is* CF12, not new; its start date is blurred (the module says so). (iii) FL62: dips in companies with buybacks 3.0, without 3.2. (iv) Error 4 for the owners, 5-6 for the difference: a line of 5 can't be read. (v) Variant (c) is empty: 870 owner days among 500,000 name-days a year, so about 20 of the 12,800 PF23 / LL57 / LK64 trades.
*Repair:* owners only as main (some 140 a year), trigger 0.6 normal residual moves at 11:00; variant 1.0. Buyers and sellers apart; sellers' shorts not under Rule 201 nor on the threshold list. Second control: the owner's own names on dip days more than 40 sessions from any report. Alive if over 10 gross and 8 better than the stale owner. Strike (c). My 12 at 8.5.

**CO-05 · one ticket, 15:30 to the open: repair, 6.** Both habits hold in ranks 1-500.
*Objections:* cost 2.6 is too low: PF36 in ranks 1-500 was charged 3.2 with two auctions. PF36's 2% tails earn more (6.7 at 3.2). The line "1.5 over N alone" sits exactly on the expected value of the L part (about 1.6), so it kills a true effect every second time.
*Repair:* L measured from 15:40 to the close, entry 15:42-15:44, weights 1.2 and 1.65 without a second shrinkage (slopes from deciles are shrunk already), top 15 a day. Dead under 0.8 over the *same names* close to open. My 4.3 at 3.2.

**CO-06 · strangers and regulars: repair, 5.5.**
*Counts:* as written **800-850 strangers a year, not 2,500, and 110-115 regulars**. That control has an error near 5 against a line of 2: useless. Cause: PF28's "1.5" are median units, i.e. 1.0 deviation; the file took 1.5 deviations.
*Repair:* move over 1.0 unit, sweep flow in the outer third on the move's side, ranks 1-600, over $20. Stranger: three-day mean under 0.3 (5,100-5,400 a year); everybody else is the control (3,000). Error of the difference about 1.2, so 2 can be read. Out in the closing auction (1.2 against 1.35 for the tape).
*Gross:* PF28 made 3.6, strangers perhaps 4.3 at 4.3. More useful as a flag on PF23.

**CO-07 · trend day in lagging stocks: drop, 3.** The extra over CO-03 is a leverage factor (free with more SPY) plus the lag. The lag was measured: day losers against winners make 0.5-0.7 to the close (LL60, TS41). The basket costs 1.5 more than SPY. The new part loses about 1 bp, on 63 days a year (counted; file: 75). At most a diagnostic line in CO-03.

**CO-08 · rest where a giant stands: repair, 6.** State known at 10:30, cheap on LL77's code.
*Counts:* 38 names a day are loud and deaf at 10:30; LL77's bands fill **5,200 / 6,400 times a year on 2,300 name-days, not 1,200**. Fills per name-day: loud and deaf 0.53 / 0.67, loud and hearing 0.79 / 1.10, deaf at normal volume 0.28.
*Objection:* the unit is the usual volatility, but the state means less movement than usual. A price that still gets 2.5 units away has just stopped being deaf: the giant has gone, or there is news. Error of the difference near 2.5-3.
*Repair:* write the state out: volume 09:30-10:30 over 1.3 of its 20-session mean; ln(sum of absolute 5-minute residuals over its mean) - 0.45 ln(volume ratio) in the lowest fifth of ranks 1-1000. One fill per name and side a day. **At each renewal the last 30 minutes must still be deaf** (same movement ratio under 1), else no order. Equal weight per day. Show the fills the price jumped through. Alive only if 3 better than loud and hearing *and* over 4 alone. My 5 at 2.5.

**CO-09 · clients on the third day: drop, 3.** Our own table: most of a rating's drift is earned on day 0.
Same day, then 3-5 sessions: all changes 6.8, 10.5 (EV122); best brokers 9.4, 10.6; worst brokers 6.8, 12.4 (EV126); downgrades to hold 7.9, 9.6; to sell 20.3, 31.1 (EV133).
For downgrades, weighted by number, about 4 is left over four sessions, and the rule skips one of them. My 3.5 at 4.9, not 7-10. Only downgrades to sell (480 a year) have something left, with an error of 13.

**CO-10 · seller with more than half left: repair, 5.5.**
*Counts:* 2,132 name-days, spaced by five sessions **256 a year** (not 150-200), 284 names, 59% beyond rank 1000, ten names hold 26%. Variant (b): 79 a year, ten names hold 60%.
*Objections:* the control "under 5% left" has 55 a year, ten names hold 78% of it: unusable. CF7's nearest row, first large sale, short: 1.2 (552 trades). Code S also contains underwritten sales, another story. Borrow is a flat 0.5% in our data before 2018; these are small, closely held names.
*Repair:* spaced events; reports of a sale through an underwriter (424B within three sessions) out; no threshold-list names. Control: the same names more than 40 sessions from any report. 2012-2017 only as a check; 2018-2021 decides, line 20 net of borrow. Skip (b) and (c). My 18 at 6.5.

**CO-11 · two crowds: keep, 5.** Count confirmed (7-8 a day, 1,900 a year).
*Objection:* error about 1.7, so "1.5 better than the retail run alone" can't be decided; the retail run already earns 3.9 at 2.8 on six times the trades. Read it as a double weight inside the retail-run trade, `retail_ok` only, by sign in five of six years; no exit at 12:00. My 4.8 at 2.8.

**CO-12 · behind the regular: drop, 2.5.** *Counts:* runs cover 6% of name-days a side (ranks 1-1000), not 9-10%; permitted fills from 10:30 in ranks 1-200 are **440 / 720 a year, not 1,300**, forbidden 490 / 725. Error 5-6 per arm, near 8 for the difference: a line of 3 is a lottery. The pair conceded that the regulars buy less when the price falls. Variant (c) rests at the touch, where TS102 (-4.9) and FL80 (-5.5) lost.

**CO-13 · let down after the open: drop, 3.** Store: the first-half-hour habit makes 3.8 in ranks 1-200 and 2.6 in 201-500, charged 5.0 and 6.7; with a net hedge perhaps 4. A correlation of -0.2 adds 4% of variance. As an exit rule it says "leave in the auction as always". My 3.5 at 4.

**CO-14 · whose habit: drop, 3.** Fund money invested at the close should show in the closing print; the store shows nothing there (fact 1). Holdings are 45-135 days old, a habit lives 6-8 sessions. At most the structure test, at 15:45-16:00 against 12:00. My 2.5 at 2.7.

**Order:** CO-03, CO-01 with CO-05, CO-02 (needs its table), CO-04, CO-08, CO-06; then CO-10, CO-11.
