# Critique: practice (w2_crowd)

*Independent critic, 2026-12-23. Counts are mine, 2013-2017 a year, ranks to 1500, no returns read after any event. Errors come from EV122: 6.8 at t 3.4 on 12,904 trades, so about 230 bp a trade with its clustering.*

**For all ideas.** The crowd isn't matched on size: household names with a rating have a median rank near 300, fund names near 675. Small names earn more in EV122, so size works *against* the label; carry rank as a column. Ratings and own-item inputs are known at 09:20 as claimed; the retail share ends the day before.

## CR-01 One analyst, two crowds: REPAIR (7)
- **Objection: power.** I find 129 groups and 324 legs a year, close to theirs. That is about 152 matched pairs a year; six years give an error of about 10.6 bp a pair. The kill line of 12 is one error wide, so it can't kill or prove.
- **Repair:** keep the same morning as the pure row. Decide on *same broker, same direction, same calendar week*, household against fund name, matched on gap in own sigma (thirds). That gives about 375 pairs a year: error 6.7. Dead if the pair is under 12 there or negative on the same-morning row. The weekly row is for the difference only, since later legs aren't known when the first is traded; the trade is each leg at its own opening.
- 9 a leg at 4, 320 legs a year.

## CR-02 The last print isn't part of the news: REPAIR (5)

1. **The kill test has no data.** Closing print less last trade before it, on results days with a move over one sigma: middle half -2 to +2 bp, 5-95% range -14 to +13. A print jump of 0.2 sigma *with* the move happens in 0.7% of candidates, some 20 of 3,000 a year.
2. **The order doesn't refuse the print.** From 15:45 to the print, ordinary trading has a spread of outcomes of 61 bp, the print 10. The limit filters sixteen minutes of tape. This is a late-reversal filter, not an auction test.
3. **It earns less by its own forecast.** 51% fill. LW-01 at market nets 8.3 on every name. 14 on half of them nets 5.2 per candidate and implies the *refused* half still earns 10. The limit only helps if refused names earn under their cost of 3.7.
- **Look-ahead:** the 15:44 bar ends at 15:45:00, NYSE's cut-off until March 2019. Use the last price of the 15:43 minute, decide at 15:44. The hedge for an unknown fill trades after 16:00.
- **Repair:** no new order. Cut LW-01's stored trades by the move from 15:44 to 15:59 and by the print (thirds, in sigma). Only if the third running furthest *with* the move earns under 4 is the limit worth pricing. Dead otherwise. My guess for filled names: 13 at 3.7, 1,500 a year.

## CR-03 Whose clients?: REPAIR (5)
- Counts hold: wirehouse 358 household / 333 fund, research 144 / 122.
- **Objection: the decisive leg can't decide.** EV122 from 09:45 to the close makes 2.4 at 9.7 over all names. Most of the drift is over by 11:00. 8 from 10:00 is a hope, 6.5 of cost is low for the first hour plus hedge (8), and the error of the difference is about 9-12.
- UBS, Morgan Stanley and Merrill also have the largest institutional desks, so "wirehouse" is partly "big bank".
- **Repair:** make opening to close the main row. Score each broker by kind (wire 1, bank 0.5, research 0) and report the slope in household *and* fund names on all 2,700 ratings a year instead of two thin corners. The 10:00 row is reported, never traded. Dead if the household slope isn't 10 above the fund slope. It costs one join on trades already priced.
- 15 at 4 from the auction; the late leg 4 at 8.

## CR-04 The same busy morning, with and without a reason: REPAIR (7)
- **Counts are low.** (a) 303 a year in the middle and high thirds, 223 in the high one. (b) about 1,140 over both, twice the stated 550.
- **"No reason" isn't clean:** 168 of the 303 are named in a multi-stock article. Split them.
- **(b) buys gaps up, and those lose.** CF11b's mirror -15.2, the largest gaps up -2.0. 609 of the 1,140 are gaps up. 80 a year carry a takeover story (65 of the 301 busy ones): pinned prices that earn nothing. The forecast of 22 rests on downgrades and on the best cell of the last look.
- (a) sells names up a median 5.5% on heavy volume, a fifth of them up over 10%. Borrow there is dear, and unknown before 2018.
- **Repair:** drop names with a takeover story. (a) high third only; list / no list as a column; require 15 gross after taking off 10 for borrow. (b) gaps down, and gaps up only with an upgrade; both sides reported apart. Limit-on-open as written.
- (a) 25 at 5, 220 a year; (b) 15 at 5, about 700.

## CR-05 It falls while they buy: KEEP (6)
- Recount: 318 against 645, exactly theirs. 6% of the arm (more among falls) is already 10% down at 10:00 and can't be sold.
- **Cost is 8, not 7:** half a spread averages 4.2 by the table, and names that have just gapped are wider (finding 11); plus auction and hedge.
- **Gross 14 is generous.** Joining at 10:00 makes 4.8 (CF11b), 09:45 makes 2.4 (EV122); TS68 and FA-01's flow cuts say disagreement carries nothing. I say 9.
- Still the best trade that starts inside the day: known at 10:00, codable, error of the difference 7. 38% of the arm are results; make "without results" a fixed second row. Enter 10:01.

## CR-06 One print by the clients: REPAIR (6)
- **More trades than stated:** 1,170 a year to rank 1500, 900 to rank 1000, of which 29% silent. Six years give an error near 3: the only crowd idea with real power.
- **Not new enough:** TS27 earns 12.2 to the close (cost 3.2) from *any* two-unit gap by limit-on-open. So 12.5 for a rating may simply be TS27 in fund names. M-05 already has "downgrades bought outside retail names".
- **Repair:** decide by the control. Every fund-name gap of the same size (thirds, in sigma) and the same silent morning, with and without a rating, same market-on-open order. Then the rated ones by limit-on-open at the 09:25 price, TS27's order. Dead if rating less none is under 5. Drop the variant for names without a pre-market price: no gap is seen, the rule guesses.
- 8 at 4.

## CR-07 Many tickets or one, at noon: REPAIR (5)
- **63 and 33 a year is no test:** error of the difference near 20 against a kill line of 14. The other 600 moves are thrown away.
- **The item isn't first.** 504 of 683 are stories. In half of those the fifteen minutes *before* the item moved more than the ten after: the newsroom writes about a move.
- **Repair:** use all moves over 0.4%. Rank by mean trade size over the name's 20-session normal, same minutes; follow the lowest third, fade the highest, 230 a year each. Report items whose previous fifteen minutes moved more than the ten after apart. Dead if low less high is under 12. Error near 9.
- 8 at 8.

## CR-08 The day the professionals stay away: REPAIR (4)
- **Count is wrong:** 211 trades a year on 42 days (46 days over 1.10), not 70.
- The kill line of 8 is about one error. Entry at 10:00 pays 6-8 for a drift that is mostly over by 11:00.
- **Repair:** no trade. Yesterday's state as a column in CR-04(b) and EV122, middle third, opening to close. Forget it if the top fifth isn't 10 above the rest.
- 5 at 7.

## CR-09 How was the three per cent made?: KEEP (6)
- Known at 09:20, cheap, and it separates "argued about" from "big event". Not a trade: a column of CR-04. The threshold of 8 needs all busy mornings (about 400 a year with an item, high third), not (a) alone.

## CR-10 The reopening that nobody prepared: DROP (2)
- **There is no group.** Of 163 stops with a 3% jump in five years, 17 had under normal volume in the half hour before, 88 over three times. That is 3 a year, not 12.
- FA-03 without its six best days is 27.8 at 24, or 40 with real reopening spreads.

## Order I would test
CR-04 with CR-09 as columns, CR-06 with its control, CR-01 with the weekly row, CR-05. CR-02 and CR-03 are cuts of priced trades.
CR-01, 03, 04(b) and 06 share the same mornings: one discovery, one bar.
