# Critique of area "fades": truth and novelty

*Independent critic, 2026-12-22. Gross bp per trade, 2012-2017. "Expected" is my own guess. One count on trade features (no return after the event), two looks at the trade store (CF39, CF23 by gap; the second useless).*

## Four objections to the whole list

1. **TS68 was read the wrong way round, a second sign error after TS61.** The code (`f88`) trades *against the flow*, so *with the price*: 0.3 to the close (t 1.2). So *fading* a move made against the flow earns about **-0.3**, not +0.3. That helps FA-01 a little (rest of PF23 6.1, not 5.7), but TS68's moves are mostly tiny.
2. **Four or five trades, not fifteen.** FA-01, 08, 09, 10, 11 are PF23's 9,400 trades a year. FA-02, 04, 12 are session fallers. Run each group as one table with one count of cuts.
3. **Many kill numbers can't decide.** (Errors scaled from the parents' t.) FA-11: difference +-2.4, kill at 3. FA-12: +-24, kill at 10. FA-08 to the next open: +-3.8, kill at 5.
4. **Neighbours in round 6 have the same trade:** FA-06 = LD-06, OF-05, PX-05; FA-08 = RG-02; FA-13 = SH-06; FA-14 = NW-07; FA-05 shares its fills with OF-06 and the PX list. Test once, in one place.

## Idea by idea

**FA-01 Pushed or marked: repair, 8.** The best question here. But the story doesn't fix the sign: textbook microstructure says trades carry the information and quotes the noise. And the *top third* is not the clean cell. A high share means much flow for little movement; the overshoot story wants the opposite (much movement for little flow). The clean cell is "flow against the move"; the tick rule's bias can't produce it.
*Repaired:* main = all PF23 tails whose flow agrees with the move (today's variant b), against those whose flow opposes it, both to the close and the next open, within thirds of |residual| and of volume. The top third is a variant. Dead if agree less oppose is under 2.5 to the close (error about 0.8). Expected 5.5 to the close, 7.5 to the next open, at 4.5; 6,200 a year.

**FA-02 The price list: repair, 6.** The premise survives one check: at 8% the gain doesn't shrink in large names (PF45: 40.2 in ranks 1-500, 23.7 in 1001-2000). The lower half has no support. PF26's 11.0 is a chosen cell (peers flat, over $20) of LL51, which earns 6.9 at five units. PF23 beyond 2.5 deviations earns only 5.6 at 6.3. Rises pay half of falls. First touches select local extremes.
*Repaired:* falls only; the thresholds as they are; beside it a fixed clock (same depth at 11:00, 12:30, 14:00). The judge is the *share of the fall that comes back* by size group and own volatility, not the mean. The 8% arm is PF45, no new evidence. Expected 5-6 / 9 / 30, pooled 8 at 6.5; 3,200 a year. Run it for the law, not for the money.

**FA-03 Reopenings: repair, 7.** The largest gain here, a real reason, and a better trigger than empty minutes. Three faults.
(a) EV28's 115 trades and TS61's 100 are largely the same events with the sign turned: one piece of evidence.
(b) Counted: 633 name-days with a reopening from 09:35 to 15:20 without 22 August 2013; the first print is 3% or more from the last price in **198, 184 of them over $5: 31 a year**, not 40-60. Eleven are 24 August 2015.
(c) **132 of the 198 jumps go up**, so two thirds are shorts in small, wild names: borrow decides. And "one minute after the bucket" is up to six minutes late, while 82 of the 120 come in the first ten.
*Repaired:* the reopening print names the event, minute bars give the time; in two minutes after the first print. Falls and rises apart, shorts only with easy borrow. Report without 24 August 2015, and separately on events EV28 did not have. Expected 90 at 28; 30 a year.

**FA-04 The session faller, repaired: repair, 6.** Two of the five repairs belong to another trade. (3) An 8-K *within five days* can't hurt a position closed the same afternoon. (4) CF8's -38.8 is a five-session return, about 8 a day, against 39 earned in hours.
*Repaired:* only (1), (2), (5). Judge (1) on the same events, paired; judge (2) by the added names alone (dead if they earn under PF45's news cell, 19.2). Show it without the ten fullest days (first ten of a session: 30.0). Expected 36 at 16.5; 450 a year.

**FA-05 Who came to whom: repair, 6.** A clean split of the row with the best ratio. But the table leans to "no difference": LL77 *without* the sector anchor, where every fill is a stock that itself fell, earns 3.5 against 3.8. The story doesn't predict a sign either. Two diseases of the parent stay: no reaction time, and fills on lone bad prints.
*Repaired:* fair value one minute old; a second fill rule (minute VWAP through the limit) beside the strict one; no partner condition; exit unchanged. Forecast fixed now: *served* is better, because only there somebody pays for haste. Dead if the labels differ by under 4 (error about 2.2). Expected 8 at 2.5; 6,000 a year.

**FA-06 Only the leg that was hit: repair, 5.** The parent earns, but three other areas hold the same trade, PX-05 with a cheaper entry. "News on one leg", LK64's control, earned 7.5 (t 4.1), so the parent's story isn't proven. New is only the sign of the flow. *Repaired:* no separate trade; add "flow agrees with the move / opposes it" as a cut to LD-06, ranks 1-500 and 501-1000. The mirror (quiet leg, same distance) is the control. If FA-01 fails, drop it. Expected 10 at 5.5; 330 a year.

**FA-07 Heavy openings that nobody expected: repair, 7.** Good mechanism: the same gap on an auction under 1.5 times normal loses 4. Two things are wrong in the rule.
(a) The exit. LL58 to the close earned 51.0 at **10.0**, to 10:30 52.5 at 13.1.
(b) Widening to 1.5 deviations dilutes the effect: FL30 (one unit, over 3 times normal, *late* prints) made 19.9 at 14.1. In CF39's trades in ranks 1-500, entered at 10:00, gaps of 0.5-2 units earn 9 to 12 and gaps beyond 2 units 17 to 28 (t 0.9 to 2.2). "Surprise" differs from LL58's raw ratio (over 1.5) on perhaps 20 days a year, and that is the only new claim.
*Repaired:* 2 deviations, `s` >= 2, ranks 1-1000, out at the close; gain shown in steps of `s` (under 1.2, 1.2-2, 2-4, over 4) at the same gap: it must rise. Expected 28 at 10.5; about 300 a year.

**FA-08 Only the full side: repair, 6.** The story predicts a sign and a control exists. But S-10's 18.2 against 3.7 comes from ten-session breaks; RG-02 trades the same days, balanced and *without* choosing a side. The other explanation, betas measured too low, predicts the same on the main side. *Repaired:* one run with RG-02. Judge crowded less other side **to the close** (error about 2; dead under 4), the next open only as P&L. Match on beta *measured on days when the market moved*. Up and down days apart: the story needs both. Expected 11 at 5; 600 a year on some 25 days.

**FA-09 Stock or yardstick: repair, 4.** The table nearly has the answer: laggards 4.8 (t 8.0), PF23 3.9, LL77 with and without anchor 3.8 and 3.5. All say "equal". A limit at the last price, planned for still names, loses the fade (LL51 1.3 against 3.4, TS44 -0.2 against 1.0).
*Repaired:* no trade; two columns (mover / still) in FA-01's run, both at the market. Expected 4.5 at 4.4 for the better half.

**FA-10 Healed on light volume: drop, 2.** Refuted by its own count: 81% of the tails are unhealed at 15:40, so healers can't explain the night. Residuals bought at the close earn 0.9 (LL59). The opposite story (the easy part is over) sounds as good. 2 at 2.6.

**FA-11 The speed thermometer: drop, 3.** Imaginative, but two thermometers exist: last week's fade results say nothing (FT34: 3.7 best, 4.1 worst), the state of the market says a little (PF31: 5.9 against 2.6). In thirds inside high variance 3 bp can't be seen. 5 at 4.8.

**FA-12 The insider's certificate: repair, 5.** The law forbids trading on what he knew; it doesn't say that nothing has happened since. A fall of 6% may be the case in which he was wrong. EV113 has the order reversed. 488 cases can't show 10 bp over a control. *Repaired:* ranks 1-1000, -4%, no own news, officer's or director's purchase in the last 20 days, **held three sessions** (EV110: 25.0 the same day, 63.3 in three). Control: same names and depth 60-120 days after the purchase, and the plain drift of EV110 without a fall. Dead if not 15 above the drift. Expected 40 at 14; perhaps 150 a year (guess, to be counted).

**FA-13 The innocent echo: drop, 3.** The file predicts both signs: by FA-01 an unsold partner is "marked" and stays, by this story it returns. Nearest rows: peers moved too 2.6 (t 0.5), bystander dragged along -2.4. SH-06 asks the same with a measured echo per pair and a both-legged hedge: test it there. 3 at 5.5; 120 a year.

**FA-14 The answer on the wire: repair, 5.** Clear, and new as a same-hour trade. But large names react in seconds; "the analyst calls the fall wrong" is LK26, which did nothing the same day (-2.0); a language model may *remember* how a 2015 story ended. *Repaired:* company only (denial, clarification, outlook repeated); names, dates and figures of price blanked before reading; main in ranks 500-2000. Report the price at minutes 0, 2 and 5. Count after reading first: under 25 a year, stop. One table with NW-07. Expected 22 at 18; 40 a year.

**FA-15 The curve without a company: drop as a trade, 2.** The authors expect zero. It isn't a clean control either: sector moves go on for a reason of their own (LL67 1.5; TS6 in all funds 1.0), and 2% is an ordinary day in a mining fund and a shock in a utility fund. Keep it as a free line under FA-02. 0 at 3.5.

## What I would run

FA-01 (with FA-09's columns), FA-03, FA-07, then FA-05 and FA-08 beside their neighbours, then FA-02 and FA-04 in one table of fallers. Only FA-03, FA-07, the deep fallers and FA-05 can earn two or three times their cost; FA-01 may reach 1.7 and has the most trades. 