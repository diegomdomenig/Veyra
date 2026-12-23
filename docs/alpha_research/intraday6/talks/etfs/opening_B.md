**B, opening. I start from numbers that look wrong.** (All 2012-2017; four looks in the trade store used, 21 left for the pair.)

**Puzzle 1: the last half hour is a one-sided effect, and nobody noticed because every stock rule is hedged.** PF13 (`every day, no index filter`) holds equal numbers of longs and shorts without a hedge, so the average of its two sides is the equal-weighted market from 15:30 to the close. On days when SPY was more than 1 sigma below its open (105 days): shorts +10.5 (t 4.4), longs -6.6 (t -2.7), so the average stock loses about 8.5 bp. On days more than 1 sigma above the open: shorts +0.6, longs +2.8, about 1 bp. With VIX under 13 the falling days still give about 7. Yet TS2, measured from the *previous close*, says down days are no better than others (4.9 against 4.8). So the reference point matters: a fall *in the session* is what goes on. Suspect: money that has to be raised by people who saw their loss form today (redemptions, stops, risk limits, funds marked at the close); a gap was already funded overnight.

**Puzzle 2: the index changes sign with the clock, and our tests averaged it away.**
- pre-market move, open to 10:30: comes back, 6.0 (t 2.9, TS14 wrong sign, 6 of 6 years), 5.9 for PF43;
- violent first hour, 10:30 to 15:00: comes back on **both** sides (TS9 -7.9 after falls when shorted, control +8.1 after rises when shorted);
- SPY beyond 2 daily sigma at 12:00, to the close: goes on, 11.2 (t 2.4, cost 1.7). It was only a *control* (LL103) and nobody picked it up;
- TLT beyond 1 unit at 11:00, to the close: goes on, 5.9 (t 3.0, cost 2.0). Also only a control (TS17).
A plain trend rule (TS6) mixes them and gets 0.5. What separates row 2 from rows 3-4 is not the size but the *path*: TS9 demands high minute variance, the other two demand distance. Distance made quietly is somebody's programme; variance without distance is a thin book.

**Puzzle 3: the press conference.** EV136 expected the FOMC statement's move to be undone from 14:30. Seven ETFs lost 26.1 (t -3.8, 0 of 6 years): the move goes on. Without a press conference: -4.0 (t -0.4). The largest number in our area, wrong sign, and conferences doubled from 2019. While 40 minutes from 14:05 is noise or reversal (LL18 -3.3; HYG catch-up -13.4). So the algorithm's first five minutes are wrong, and half an hour of reading is right.

**Puzzle 4: a flow that moves the members but not the fund.** LL106: signed flow in a sector ETF predicts lagging members (2.2, t 5.2) and does nothing for the ETF (-0.5, t -1.7). Its cause may be the members' own programmes, of which the ETF print is the hedge.

**Ideas**

1. **Fell since the open, sold until the bell.** 15:30, SPY < open by 1 sigma: short IWM, MDY, SPY to MOC. Sharper: weight by the share of the fall made after 12:00 and by the number of *members* at session lows (the holders under water). Control: same day's loss made by the gap. About 18 a year, 7-9 against 1.9. Dies if gap days do the same.
2. **Quiet distance.** At 11:00, 12:00, 13:00: |move since the close| over 1.25 sigma and move²/realised variance in its top third: with it to MOC; bottom third with high variance: against it to 15:00. SPY, QQQ, IWM, TLT, GLD, HYG: three really different assets. About 100 a year, 6-8 against 1.7.
3. **The market inside our discarded hedge.** Each stock rule removes the common part. Add the signs up instead: dollar-weighted sum over the S&P's names of PF13's/FL7's forecast for the last half hour, less its own 60-day mean, traded in SPY and in sector funds against SPY. 250 days a year, 2-3 against 1.9: only the outer fifth pays. Dies if the ETF's own last-half-hour habit does as well.
4. **Every live speech is a press conference.** Benzinga stamps Fed remarks to the second; I count 183 half hours with three or more Fed headlines on 140 days (71 in 2012, 12 in 2017: the coverage falls, a weakness). 25 minutes after the first headline, if SPY, TLT and GLD moved in a pattern that a rate shock makes, follow for 60-90 minutes and to MOC.
5. **Clocks in the tape.** `sec01_vol` (volume in the first second of each minute) marks slicing algorithms. FL84 is per stock. Over 500 stocks at once: excess clock volume x bucket sign = programmes being worked in the whole market. SPY and sector pairs, 11:00 to 15:30.
6. **Who moved: futures or members?** SPY jumps over 3 units in five minutes. If the cross-section moved exactly by beta (residual dispersion normal, ETF's share of dollar volume high): a basket order, fade 30 minutes. If a few names lead and dispersion jumps: information, follow. LL65's fade (1.0) died of sector-ETF cost 4.9; SPY, QQQ, IWM cost about 0.7.
7. **Locked members, sold funds.** When many members are under Rule 201, shorts must use the fund. XOP, KRE, XBI, OIH against their unlocked members on days with over 15% of the members locked.
8. **Do not trade XLF, trade its five largest.** One cent on XLF is 4 bp; five big banks cost 2.4. Halves the cost of every sector rule. A lever, not an idea.

**What I doubt in my own list:** 1 and 2 are one bet on a trending afternoon; honest t at 100 trades a year and 45 bp of noise is 6/45 x sqrt(600) = 3.3 if the edge is truly 6.