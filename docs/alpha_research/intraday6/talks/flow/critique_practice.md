# Critique "flow": practice

*2026-12-22. Own counts, 2012-2017: `data/research/intraday/r6/pairs/flow/C_count1.py`, `C_count2.py`; triggers only, no return after a decision. OF-04/-11 use the median stock instead of the sector.
"My gross" is a guess from tested relatives; standard errors are rough (assumed noise, widened for clustered days).*

## Faults that touch several ideas

1. **Sweeps are signed by the tick rule: an up-tick is a buy, and a zero tick keeps the old sign.** So "the flow has turned" says largely "the price has gone up". Counted:

| | flow up: price already moved | flow down |
|---|---|---|
| OF-01, the 15 minutes before the decision (median) | +47 bp | -29 bp |
| OF-02, open to 10:30 (mean) | +119 | -166 |
| OF-03, 15 minutes after the touch (median) | +46 | -48 |

The good group is bought 75-285 bp higher than its control. If both end at the same price, the control wins by that much. **Every flow sort needs a control matched on the price move**; no thesis has one as its main test.

2. **Kill lines under the noise:** OF-01 (8 against an error of 11-17), OF-02 (15 against 15-22), OF-03 (10 against 25-35), OF-05 (5 against about 8). Each needs an "undecided" zone of two errors.
3. **Look-ahead:** none found, if S uses complete buckets only and entry comes a minute later.
4. **Shared events:** OF-03 = FH-04, PX-06, MS-01. OF-05 = FA-06, PX-05. OF-06 = FA-05. One test each.

## Verdicts

**OF-01 · The seller has left: repair, 6.5.**
Count confirmed: 5,364 falls, 1,467 turned (244 a year) on 568 days.
*Objection:* fault 1. "28 against 13" takes PF45's 20.0, which was bought 5 minutes after its trigger, and adds 8 for a sort nobody has priced; the first 47 bp aren't deducted. PF45 also includes locked names, the richest part (TS60), which this rule removes. Cost 12 is fair.
*Repair:* trade = turned **and** price within 0.4% of the touch bar's close, or lower (679 cases, 113 a year). Decisive control = still selling in the **same band** of ±0.4% (551 against 692 cases). Alive if the trade beats its cost and the matched difference exceeds 25; under zero dead; between undecided. My gross 18.

**OF-02 · The second day under the lock: repair, 5.5.**
Count: 1,101 (184 a year) over +3%, 1,219 under 0. Half-spread 5.0 at 10:30, so cost is 7-8, not 9.
*Objection:* first-hour sweeps and first-hour price correlate 0.37; the buy is a stock already up 1.2% that morning. "1.4 points x 20 bp" turns a slope of the same minutes into a forecast: the slope is high *because* the tick rule reads price. And the average day is weak (TS60: 72.7 at the close, 55.7 a day later).
*Repair:* terciles of the move from open to 10:30 (within locked days, cut points from earlier years), top against bottom sweeps **inside** each tercile, equal weight. Alive if the top beats cost and the matched difference exceeds 30. My gross 8.

**OF-03 · Under the lock only owners sell: repair, 6.**
Count: 733 touches without news in ranks 1-1000 (122 a year), 530 over -2%, **203 dumping**. So 88 a year, perhaps 100 with the second look, not 130.
*Objections:* (a) TS60 buys **one** minute after the touch, in ranks 1-2000. After 15 minutes the "normal" names are 46 bp higher at the median; "55-70, nearly all TS60's own" forgets to subtract it. (b) With 203 dumping names the sort's error is about 30. (c) Equal depth, 359 against 2,125: error about 25, so "dead under 10" is a coin toss.
*Repair:* no waiting. Main = TS60 in ranks 1-1000 over $10, opened above -4%, bought at the market one minute after the touch, out MOC, as **one job with MS-01 and FH-04**. The 15-minute sweeps enter only as an *exit or keep* table, matched on price. Equal depth: law supported over 50, dead at or below zero. My gross 50 at 15, 120 a year.

**OF-04 · He paid and he's gone: keep, 8.**
Counted 3,126 (521 a year) on 1,146 days, control 8,175, half-spread 1.96: 2 + 1.2 + 0.7 = 4, so 4.5 is honest. The error of the difference is about 2.7, a line of 4 just readable.
*Objections:* 8 is generous: the best split of this kind gave 3.6 against 1.3 (PF28), PF23 beyond 2.5 deviations 5.6. "Fair value" lies 1.8 half-day units away, so few will leave before the auction.
*To fix for the coder:* target = entry price that puts the residual at zero, computed once at 12:30 and not moved (engine field `target`); S of January uses last year's sessions (`w=40`). Match the cells on the last half hour's residual move. My gross 6.

**OF-05 · The leg that was pushed: repair, 6.**
*Objections:* (a) "300-400 a year out of 1,400" counts legs. LK64's 8,366 trades are two legs each; its loud leg has 4,119, or **690 events a year**. After 4% on one leg, under 2% on the other and a stop, I expect 80-130. (b) Cost 6.5 is wrong: the single leg was charged 7.8 with the sector ETF, and the partner as a hedge adds a second stock round trip, about 9-10 together. (c) LK64's loud leg already earned 13.4 without signs.
*Repair:* pairs from `lists=("sic","text")` (19,768 legs, 13.3). X = the leg whose sweeps since the open go along its own departure by over 2% and exceed the partner's by 2 points; enter at LK64's trigger, no waiting; sector ETF as hedge; out MOC. Control: same events, larger mover, no sweeps on either leg. One job with FA-06 and PX-05. My gross 13 at 7.8, 350 a year; kill if the difference is under 0, prove at 10.

**OF-06 · Who filled me: repair, 5.**
The parent is good (7.1 at 2.2, 15,000 fills a year); the witness isn't an idea of its own. By the thesis's own slopes it is worth 2-4 bp on a fifth to a quarter of fills: **0.4-1.0 bp a trade**.
*Practice:* up to 400 orders of $25,000 resting at once, renewed every five minutes, are $10m of open orders; brokers reserve buying power for them. Post only names whose last price is within one deviation of the limit, at most 40 at a time, nearest first.
*Repair:* fill in bucket k; S over k+1 to k+3; exit one minute later. A column in FA-05's run. Variant (c), the price rule, is the main control. My gross 7.5 at 2.4.

**OF-07 · Stopped out at the level: repair, 7.5.**
In session `_r4flow` holds only the sum of retail trades (`rn`); signed counts must be pulled from `trade_buckets` into a small table. PF33 has 3,500 trades a year, so 600-900 is right, fewer from October 2016 on. The error is about 2, so 5 is readable. Cost 7.0 (PF33 7.3; ranks 1-300 6.5).
*Objections:* the authors' own count shows retail with the move twice as often as against it in ordinary fast bars, so the label is weak. The per-name mean will often lack its 5 bars.
*Repair:* subtract only the mean of size group (1-300, 301-600) x direction over the previous 60 sessions, in-range fast bars. Main = highest third of the score, control = lowest third, second control = same thirds inside the range. My gross 10.

**OF-08 · One auction or the next: repair, 7.5.**
The cheapest gain in the file.
*Objections:* (a) The veto "still beyond 2.5 units: leave" rests on PF24, which holds to the next **close**. To the next **open**, stretched names gained: PF23 beyond 2.5 deviations 7.8 (unhedged), against 5.6 at the close (hedged). (b) Its book consists of trades that haven't been shown to earn. (c) Results due tonight are only a variant; they belong in the rule. (d) Overnight buying power is half the intraday one.
*Repair:* main = PF23's 56,332 trades, decided at 15:40. Hold to the opening auction unless retail's net orders (own 40-session rank) are in the third against us, or results are expected before the next open; `retail_ok` false = neutral, hold. Stock and ETF both leave in the opening auction. No veto by stretch. Control: signed non-retail flow, and coin. Alive if nights kept less nights avoided is over 2. My gain 3 bp a trade over the close exit (7 in all at 5.6), about 6,000 nights a year.

**OF-09 · Nobody at home: repair, 8.**
Counted 1,979 losers a year in ranks 1-500 without news, before the issuer filter; 1,500 is right. Only 1.1% are under Rule 201; borrow is easy in this size; news is read to 09:25.
*Objections:* (a) Cost 6 fits a sector ETF (half-spread 2.6 + 1.2 + 1), **not** the stated hedge of other stocks, which adds 4. (b) During the day the issuer didn't matter: FL62 3.0 with repurchases, 3.2 without. It may be size and beta. (c) FL63's -10 is ranks 1-1000 from the evening before; ranks 1-500 in CF23 gave 3.5.
*Repair:* main = group without issuer (`none` + `blackout`, FL63's code), sector ETF, moo to 10:15, locked names out. The issuer is the *test*, not the hedge: `none` + `blackout` against active, matched by rank and sigma. If the trade pays but the issuer explains nothing, rename it "losers from the bell". My gross 7 at 5.

**OF-10 · The bank with a switch: drop, 2.5.**
CF12 has 85 trades a year. Among names (ranks 1-1000) down one unit at 11:00, sweeps are over +2% in **24%**: about 20 a year, 120 in six years, not 35 a year, and under the testers' minimum of 150. Error about 25. One line when CF12 is next run.

**OF-11 · Up while they sold: repair, 4.5.**
Count fine (1,196 a year). *Objection:* two tested relatives say no: TS68, flow against price, 0.3; PF28, moves made off exchange and in blocks, 1.3. The income would be predictable flow, which TS70 priced at nothing.
*Repair:* the corner cell of OF-04's table, same exits, same matching; promoted only if over 5 gross and 3 above "neither" (1,400 a year). My gross 3 at 4.

**OF-12 · He is back this morning: drop, 2.**
Its own arithmetic is 3 against 4. PF12 already trades the same runs from auction to auction: 3.3 at 2.7. Entering at 10:30 gives up the first hour and pays half a spread.

**Note, the clock for losers: do it.** Old rules that buy losers at the bell, repriced at 10:15 after half a spread.

## Order

1. OF-04 with OF-11 as one table. 2. OF-09. 3. OF-08 on PF23. 4. OF-07. 5. OF-03 inside the joint lock test. 6. OF-01 and OF-02 with matched controls. OF-05 and OF-06 as columns in the jobs of FA-06 and FA-05.
