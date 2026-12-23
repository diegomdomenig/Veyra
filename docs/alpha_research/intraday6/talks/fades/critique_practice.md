# Critique "fades": practice

*2026-12-22. Counts for 2012-2017, triggers only, no return after an event. "My gross" is a guess from tested relatives. Errors: gross / t of the nearest tested row, scaled by the root of the count.*

## Faults that touch several ideas

1. **Three counts are wrong.** FA-07: 360 a year, not 1,200. FA-03: 32 a year after the 3% condition, not 40-60. FA-11 needs 10 gaps a day from 1 to 23 pairs.
2. **"Lists aren't own news" has evidence against it.** In LL58, names that only a list mentioned earn 14.4 (t 0.8, 318), names without any article 52.5. Use the loose filter as a variant, never as the main rule. The engine has both
   (`news_count`, `_events.own_news`); don't write a third from titles, which are stored in their *latest* version.
3. **Kill lines under the noise:** FA-08, 10, 12, 13 and FA-04 (3).
4. **Engine:** entries are three-minute VWAPs. Borrow is 0.5% for every name before 2018, so "only where borrow is easy" can't be coded: use the threshold list and ranks 1-1000.
5. I found no look-ahead, except where noted.

## Verdicts

**FA-01 · pushed or marked: repair, 8.** Inputs clean, 3,100 a year and 4.5 right. *Objections:* (a) `k` per name rests on 60 points with 5% explained (t about 1.8): the order of names is partly the order of errors in `k`. (b) The top third of *all* candidates isn't balanced, yet it goes unhedged into the night.
(c) The tick rule signs trades by the price move, so flow agrees with the move partly by construction. (d) 8-10 is generous: like splits gave 3.6 against 1.3 (PF28), 4.5 against 1.8 (FL82).
*Repair:* `k` = the size group's slope (own slope as variant); top third *within each side*, equal buys and sells, SPY for the rest. My 8 at 4.5.

**FA-02 · price list: repair, 7.** *Counts confirmed:* 2,830 / 2,600 / 340 a year, ten fullest days 3.4%. *Objections:* in ranks 1-200, 2.5% is little more than PF23 beyond 2.5 deviations (5.6 at 6.3): my 5 at 4.5. A third of those events fires by 10:30, 13% at the first look at 10:00, which is a state and no touch, at the
morning's spread. *Repair:* from 10:30; **3.5% in ranks 1-200, 4.5% in 201-500, 8% in 501-1000**: 1,000 / 1,130 / 330 a year (counted). The test of the curve is one fixed table, 2.5 / 3.5 / 4.5 / 6 / 8% in all three groups, instead of the exchange. My 14 at 7.5 pooled.

**FA-03 · reopenings: repair, 8.** *Counted:* 608 name-days with a reopening print, 09:35-15:20 (22 August 2013 out); jump from the last price before: **190 over 3%, 91 over 6%**, 113 of the 190 in ranks 1-1000, 75 with own news. That is 1.6 times EV28's 115 cases, not six to ten times. 26 of the 608 fall on 24 August 2015.
*Objections:* waiting for the end of the bucket costs one to six minutes; EV28 made 82 of its 120 in ten. NW-04 (livenews) is the same trade from headlines and finds most reopen *higher*: shorts in a stock that just jumped.
*Repair:* union of prints and holes of four or more empty minutes; exact minute from one-minute bars; jump measured on the first two minutes, trade in the third; one test with NW-04; longs, shorts and 24 August 2015 apart. Error with 200 trades about 21, so kill under 45. My 65 at 25, 40 a year.

**FA-04 · session faller: repair, 7.** Trigger and cost honest (39.1 at 13.5; 15 with the measured spread). *Objections:* five changes at once, each inside PF45's error of 12. The names dropped by (3) are about 15%, error about 30: no judge. (2) has evidence against it. (4) rests on a five-session row and touches a
handful. The kill line uses 2018-2021 only. *Repair:* main = PF45 with (1) and (5); (3) reported as a prior, (2) and (4) out. My 39 at 15, 400 a year.

**FA-05 · who came to whom: repair, 8.** Best ratio of gain to cost here; 15,000 fills a year is LL77's own count. *Objections:* (a) near fair value the label is a share of nearly nothing. (b) The order must rest *under* the last price, so the last step to every fill is a fall: "lifted" can still mean "hit".
(c) Labels per minute need a new order loop. *Repair:* label once, when LL77's five-minute order is posted: share = beta x sector move / (beta x sector move - stock's move), both since the 30-minute average; only if the last price is already one deviation from fair value on the order's side, else "no label". Partner
condition as a variant. OF-06 cuts the same fills: one set for both. My 9 at 2.2 for the better half, 5,000 a year.

**FA-06 · the leg that was hit: keep, 7.5.** Exists in code (`split(legs="loud")`); flow and rank known at the trigger. Use `lists=("sic","text")`: the wider list earned more (13.3 against 10.5). *Count:* LK64's loud legs are 690 a year in all sizes; ranks 1-500 with the right flow leave perhaps 200, with text peers 450.
*Objection:* OF-05 and PX-05 cut the same events: one test for all. My 12 at 5.5.

**FA-07 · heavy openings: repair, 7.** *Wrong unit:* "2,000 a year at 1.5%" is percent, the rule says *deviations*. Counted (ranks 1-1000, open by 09:35, no own news):

| Gap beyond | s >= 2, six years | a year | s < 1.2 |
|---|---|---|---|
| 1.5 deviations | 2,173 | 360 | 775 |
| 2.0 | 1,065 | 180 | 440 |
| 2.5 | 573 | 95 | 304 |

LL58 already demands an auction over 1.5 times normal, so variant (a) is LL58 with a tighter line; new is only the median correction. The wide version is weak: no-news gaps faded to 10:30 earn 10.0 at 13.8 (EV13), 0.4 beyond 1.5 units (TS26).
*Repair:* main at **2.0** deviations, s >= 2, strict news filter; expiry days apart, where the new measure differs most. My 28 at 13, 180 a year.

**FA-08 · crowded side: repair, 7.** *State copied wrongly:* PF6's code measures SPY from **10:00 to 13:00**, not from the open. 600 a year on about 32 days is right. *Objections:* a one-sided book bets on 32 days a year; the error of the difference is about 4, so a line of 5 is a coin toss.
*Repair:* PF6's own state; one weight per day; SPY held overnight as hedge; alive if crowded less other exceeds 5 *and* crowded beats matched names by 6. My 11 at 5.8.

**FA-09 · stock or yardstick: repair, 5.5.** *Objection:* half the rule is an entry that has lost before: a limit at the last price earned 1.3 against 3.4 at the market (LL51), -0.2 against 1.0 (TS44). Names between one and two thirds aren't assigned.
*Repair:* both at the market, own move less beta x SPY, three cells, reported inside FA-01. My better half 5 at 4.5.

**FA-10 · healed on light volume: drop, 3.** 930 a year at 2.6; the same residual without the path earns 0.9-1.3 (LL59). Its own count kills the story: 18% of the names can't carry the night. Error about 2.5, line 3. Keep one line in FA-01's report: the night by share healed at 15:40. My 1.5.

**FA-11 · thermometer: repair, 4.** *Can't run as written.* Pairs in ranks 1-300 with residual correlation over 0.8 (same year, daily, SPY out): **1, 9, 6, 8, 23, 10** in 2012-2017, among them GOOG/GOOGL. Ten gaps by 12:40 won't happen. Over 0.6: 37 to 259 pairs. "Slowest third" needs a trailing rule.
*Repair:* pairs over 0.6, one class per company, three pairs per name at most; gaps over 2 units, 10:30-12:40; speed ranked in its own last 250 sessions; under 10 gaps "normal". My 5 at 5: a table beside PF31, no trade.

**FA-12 · insider bought: repair, 5.** Acceptance known to the second. *Objection:* with 488 trades the error is about 24, so "10 above the control" can't be seen. *Repair:* -4% in ranks 1-500 pooled with -6% in 501-1000, purchases of the last 40 days, alive only if 25 above the control; a flag on FA-02 and
FA-04, no own run. My 26 at 14, perhaps 150 a year.

**FA-13 · innocent echo: drop, 3.** 60-175 a year, both relatives negative: peers that moved too 2.6, t 0.5 (PF26), bystander -2.4 (NE48). By FA-01 the unsold partner is *marked* and should stay. My 3 at 5.5. If FA-01 holds, look at the cell.

**FA-14 · answer on the wire: repair, 5.** *Objections:* our newsroom follows the wire by minutes to hours, so the price has often gone; at most 100 a year before reading; error over six years about 15; the reader may remember the company. *Repair:* first by fixed title words, no model; ranks 1-1000; drop events that
regained a third of the fall in the five minutes *before* publication; closing auction (cost 12, not 18). Read texts only if the words earn 20. My 18 at 12, 60 a year.

**FA-15 · curve without a company: drop as a trade, 4.** 330 a year is right, but of 1,991 events 530 are GDX and 557 XOP and OIH: gold and oil, not fear. Midday spreads 4.2 in GDX, 7.3 in XBI, 5.8 in IBB: 5-8 all in, not 3-4. *Keep it as FA-02's control,* without those three. My 0 at 5.

## Order

FA-01 (with FA-09 and FA-10's line); FA-05; FA-02 (FA-15 as control); FA-06 with OF-05 and PX-05; FA-03 with NW-04; FA-08; FA-07; FA-04 with FA-12's flag; FA-11 and FA-14 last.
