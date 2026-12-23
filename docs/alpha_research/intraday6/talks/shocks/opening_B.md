Source of every number: the 2012-2017 table, or my counts (`pairs/shocks/census_b.py`, `index2_b.py`, `crowd_b.py`: triggers only, no price after a trigger).

**Three facts that puzzle me**

**1. The unwind has the wrong sign.** LL71 detects by 11:00 that the standard styles lose together (z under -2, at least four of five, index quiet) and *joins*. Joining loses 10.6 (t -2.4, 6,743 trades), at z -2.5 it loses 21.7 (t -2.6, 2,644). So buying the mistreated book at 11:00 made 10-22 to the close at a cost of 7, and nobody picked it up. Cause: the liquidator trades at the open and is done by eleven; the makers who took it unwind into the afternoon. Weak spot: the names are thousands, the *days* a few dozen at best.

**2. Two identical jumps, opposite ends.** Up 8% without news in names not crowded by shorts, on 3x volume: *goes on*, +65 (FL71 control, t 2.5, 414). Up 8% without news, no volume condition: *comes back*, 19.8 (PF45 mirror, t 3.1, 2,120). And with crowded shorts or many retail trades the same jump falls: -33, -111. I think heavy volume without a story is a story we don't have, and light volume is a hole in the book. Falls were never split that way.

**3. A collapse has a timetable, not a direction.** Opened 8% down on news: short to the same close 70, to the next close 89.6 (NE68). After a collapse on day one, bought at 10:00 on day two: +22.8 (TS96, t 3.6, 1,505), and *best after earnings* (33.7, t 2.4), which was meant to be the control. Then M-01: short the open of day three, 51. So: down through day one, down in the night and the first half hour of day two, up from ten, down again on day three. That is Rule 201's clock: on day two nobody may short at the bid, on day three everybody may.

**A count to go with them.** 16,457 name-days touched -8% having opened above -4%. Of 9,479 without news after 09:45, 5,637 (59%) fell on days with more than 20 such fallers; four days hold 664. The "single stock without a reason" is mostly a crowd. The entry price is sound: after five minutes only 5% of these (ranks 1-1000) stand above -7%, so bad prints aren't the problem.

**Ideas**

1. **Buy back the unwind.** LL71's alarm, checked every half hour from 10:00, threshold -2: long the losers' side, short the other, out at the close, hedged by netting. Nobody has it because the sign was wrong on paper. Kills it: under 15 independent days.
2. **Count the fallers.** One stock's flow has no memory, but the *stream of new fallers* does. On days with 20 or more touches of -8%: when new touches per 15 minutes drop to a third of their peak, buy all fallers so far as one basket, SPY and sector hedge. Counted: 156 trigger days, 3,986 names, median trigger about 13:00; at the median only 35% as many fallers still come (upper tenth: 190%, that's the risk). It answers "when is the bottom" where there are enough observations to see one.
3. **Ten o'clock on day two.** Yesterday opened 8% down on news *and* closed below its open; the lock is on. Buy at 10:00-10:30, out at the close. Control: yesterday down 7-9.5% and never locked. Kill: control pays as much.
4. **Heavy goes on, light comes back.** Jumps of 6-8% without news, volume of the jump against its normal: top third follow, bottom third fade. Both directions, one rule.
5. **The false alarm.** The index falls (or jumps) three deviations in ten minutes and takes 80% back within 45: the reason is proven void. Names still displaced beyond beta were sold by somebody who had to. Buy them, 60 minutes. 110 such alarms in six years, 23 April 2013 13:10 among them with 207 displaced names. *Against my own idea:* overall I count 7,541 names still displaced the wrong way and 9,570 the other way, so most of it is ordinary noise. Only the alarm with a footprint can pay.
6. **The heavy member.** One stock with a tenth of a sector fund crashes on its own news. Fund sellers and arbitrage drag the rest. Buy the other members (or the fund against its largest member's beta) once the fund has moved more than weight times crash. Kills it: true read-across; so only news about the company alone.
7. **Second fall in a week.** 3,626 of 16,457 falls come within seven days of another in the same name. Is a repeat a bigger seller or an answer? I'd bet the second, without news, pays more: the first wave of owners is out.
8. **Ladder by depth.** -6% pays 20.0, -8% 39.1, -10% 72.7 (universes differ). A fixed ticket is wrong: a third at -6, rest at -10.

Weakest: 5 and 8. Strongest: 1, 2, 3.