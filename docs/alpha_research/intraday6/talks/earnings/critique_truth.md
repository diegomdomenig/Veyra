# Earnings: critique, truth and novelty

*2026-12-22. Numbers are 2012-2017, gross / t / cost in bp. No back-test, no look at the trade store (the parents aren't in it yet). I read the parents' code and counted moved calls without returns. (sub) = by subtraction; se = my estimate of the standard error, from the parents' t.*

**Across the file**
- **Most kill lines can't be decided.** A results-day trade to the close has a deviation near 240 bp (LK50); 500 trades have an se of 11.
- **Same money, several names:** EA-01, EA-03 variant 2, EA-07 variant 1 and TR-04 hold the same stock on the same side through the same call. EA-04, EA-05 and EV61 hold the same night.

| id | verdict | score | gross / cost / trades a year (my guess) |
|---|---|---|---|
| EA-01 | repair | 7.5 | 13 / 10 / 410 |
| EA-04 | repair | 6.5 | 8 / 4.3 / 600 |
| EA-05 | repair | 6.5 | 5 / 3 / 700 |
| EA-07 | repair | 6.5 | 10 / 3.5 / 450 |
| EA-03 | repair | 5.5 | 6 / 6.5 / 180 |
| EA-02 | repair | 5.5 | 16 / 4 / 850 |
| EA-12 | repair | 4 | 4 / 6 / 190 |
| EA-13 | drop | 3.5 | 15 / 10 / 55 |
| EA-10 | drop | 3 | 6 / 4 / 65 |
| EA-06 | drop | 3 | 3.5 / 4 / 240 |
| EA-08 | drop | 2.5 | 4 / 2.3 / 100 |
| EA-09 | drop | 2 | 3 / 5 / 35 |

### EA-01 The call says the same as the gap: repair, 7.5
The best idea of the file: a plain loser (whoever quotes and hasn't listened), and delay doesn't hurt. Agreeing less contradicting calls, 18, has a t of about 3 (sub). Objections:
1. The 16.4 belongs to another split. FT4 compares the call with the move *from the last close to the call*; EA-01 uses the gap alone. By their count 43% of the good remainder is "nothing had happened yet", which is variant 2, not the main.
2. Minute 30 rests on a volume curve and was never priced. "Dead if c+30 doesn't beat c+45" would kill a true effect for an untested entry.
3. **The placebo hour is contaminated and too small.** I count 907 calls whose old hour lay between 10:00 and 13:30. In 387 the new call comes *later*, so the old hour is NE6's wait, which reverses. Perhaps 180 trades remain: se 18, threshold 8.
4. Ranks 1-1000 earned 4.7 (sub) in NE1. Nine is hope.

*Repaired:* main at c+45, FT4's own definition of the day (last close to call, at least 1 unit, same side). Variants: c+30; nobody had moved until the call; the gap as the judge. Control: reporters whose call is over, with the *same agreement test* (thousands of trades). Placebo hour only as a line in the report. Kill: main less control under 7, or ranks 1-1000 under their cost. One family with TR-04, 07, 08.

### EA-04 The call that ends too late: repair, 6.5
A dose is a real test, and the night does belong to the call: after the bell reporters whose call was over lose 4.7, live ones gain about 8 (both sub). Objections:
1. 507 trades, se about 11: neither "13" nor "matched difference under 5" can be seen.
2. The exit at 10:30 costs half a spread, and night winners give back in the morning (FL23 1.6 to the open, -0.8 to 10:00).

*Repaired:* all session calls that moved over 1 unit and hold two thirds at 15:45; closing auction to the next close (the parent, 4.3), next open as variant. The test is one number: gain by hours left (four bins), the day's move held equal. Control: reporters whose call was over, entered in the *same auction*. Kill: no rising order, or the late half under 6. If only the mean survives, it is NE1's old variant.

### EA-05 The call-backs: repair, 6.5
The one new payer in the file, and surveys document him: most companies do ring back after the public call. Objections:
1. The control isn't empty: after evening calls the ring-round surely goes on next day, so a null proves little.
2. Signed flow is a weak instrument: worth -0.1 to the close and 0.2 overnight in general (TS78).
3. Big holders working ordinary orders make the same flow without knowing anything. Then the sign is variant 2's.
4. The exit at 10:00 pays the dearest spread of the day.

*Repaired:* closing auction to the next opening auction (cost 3); 10:00 and next close as variants. Dose instead of a yes/no control: own call at 08:00-09:30, 09:30-11:30, last evening, and no call at all. Matched on the move to 13:00 *and* the move 13:00-15:30, otherwise flow only repeats the price. Kill: this morning's callers less last evening's under 2.5. Variant 2 is the same trade with the other sign: don't choose afterwards.

### EA-07 An order for the time before the appointment: repair, 6.5
NE6 is true (21.4 against 5.8) and dies of two crossings; an honest rescue. Objections:
1. A resting exit "sells the winners and keeps the losers": the authors' own words, under Rejected.
2. The unit is that of an ordinary day, so 2.5 units is a common move: 41% of calls get there. Fills at 09:55 are digestion, not nerves, and orders resting after news lose (EV160 -12 to -33).

*Repaired:* rest only in the last 60 minutes before the call, never before 10:15, at 1.5 units from the **09:45** price (NE6's own threshold), cancelled at c-5. Out in the closing auction; at market at c+65 as variant. Compare with NE6's market entry on the same names. Kill: the filled ones earn under half of the market entry, or under 6.

### EA-03 The silent sag: repair, 5.5
Good question, wrong evidence:
- EV55's 30.9 is the gap that did *not* sag. Its "over half retraced" row, where figures and gap disagree, implies +12.5 (t 0.7) for *joining*: the cell the pair calls its control.
- EV54 "against the gap": a first half hour against the gap, followed from 10:00, makes **+3.0** / 0.6.
- NE13's fade was measured **to 11:30**. Entering at 10:56 buys inside the decline that was just shown.
- A control is missing: the same supported gap that never sagged.

*Repaired:* in at 11:31, sag measured 09:45-11:30, no call begun since 08:30, to the closing auction. Controls: (a) supported gap, no sag, same minute; (b) figures disagree. Variants: 10:56; next close. Report the path of all supported gaps from 09:45 to the close once: that table answers EA-03 and EA-06 together. Kill: under 6 in ranks 1-1000, or no better than (a).

### EA-02 His money back: repair, 5.5
As a short: refuted.
- PF59 joins gaps after results that run *against* the last ten sessions and earns 15.4 / 3.2 / 4.0 to the close. A gap up out of a falling stock is that trade.
- The parent TS105 (t 2.5, one variant of three) sells *quiet* returns, at least ten sessions after results.
- US account data (Ben-David and Hirshleifer 2012) find little evidence of a jump in selling at zero profit. The disposition effect says *winners* are sold, so the control group should sell more.

*Repaired:* the pair's own "second use" as a splitter of a trade that pays. Gap up over 1 night after results, bought in the opening auction (PF59, both kinds together), out in the closing auction. Clean sky (95% of 120-session volume below the pre-market price) against zone (30% around it, holders at a loss). Gap size and ten-session move held equal, or it is momentum. Kill: clean less zone under 10 bp. Variant: the third close. No short.

### EA-12 The pessimist on the telephone: repair, 4
Step 1 is the best part: one cheap number, and a meaningful gate (about 1,200 firms with six calls give an error near 0.75%). But holders have seen the same habit eight times, and in at c-5, out at c+60 crosses twice, which killed NE6.
*Repaired:* step 1, less the same share for the hour before the call. If over 2%, use the trait only as a tilt on EA-07's fills (agree against disagree). No trade of its own.

### EA-13 What the customer says he will order: drop, 3.5
The story breaks the rule: a spending plan "is his cost and somebody else's order book", so on just that news the customer falls and the supplier should rise. Following the customer's price is then the wrong sign. The right sign needs the words of the call. Without them it is LL29 with a lower threshold (customer's results only: 69.5 / 2.0 / 15.4). After the "slow" filter about 330 trades over three sessions, se near 25: "18, dead under 12" can't be judged.

### EA-10 Printed at nine: drop, 3
Machines read a headline in milliseconds. The nearest result was missed: EV12, news after 08:30: 3.2 / 0.6 / 20.0 to 10:30. When figures were heavily traded before the bell, following them lost 6.4 (NE11), and figures that agree with a small gap lost 20.9 to the next close (NE9). The deciding cell has 180 trades, se near 20, against a forecast of 18: the test can't say no.

### EA-06 Sold to the opening crowd: drop, 3
The 13.0 comes at a cost of 21, so it lives in small names. For ranks 1-1000 we have a number: TS26, gaps with news, faded: 3.3 / 1.3 / 10.6. The offer 14 bp away fills in 86% of cases; the rest are the gaps that faded at once, the best ones. What stays is a rule for others: don't join a supported gap between 09:45 and 11:30.

### EA-08 Rest when the private round is over: drop, 2.5
600 fills in six years for a difference of 2 against LL77. PF23 says reversal is half as strong where there is news (1.8 against 3.9). Nor is it EA-05's mirror: that one earns overnight. A day label in the passive pair's table (PX-14, PX-15).

### EA-09 Cover before he speaks: drop, 2
205 cases, gain "perhaps 8", three exits, se about 20. It belongs in NE68's path table: remaining fall from c-5, call ahead or not.

## Order
EA-01 with EA-07 (one module: waits and calls), EA-04 with EA-05 (one auction, one night, matched on the day), then the path table for EA-03 and 06, then EA-02's split on PF59.
