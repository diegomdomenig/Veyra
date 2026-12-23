**What these columns know.** Three people meet at the bell. The *evening customer* decides after dinner, types a market order and gets the official opening price. The *wholesaler* sees all those orders before 09:30: he matches buyers with sellers, keeps what he likes, and sends the rest to the auction. `op_*` is therefore what stayed **in his house**. It is the matched and kept part, not the pressure. The pressure is in the auction itself. The *bank* that promised a fund "the closing price, whatever it is" prints a block after 16:00 at exactly that price: `cl_big_vol` is a promise that was kept, and often no trace of it is in the auction volume.

**Counts I made (name-days, no returns):**
- `x = op_n - op1_n` is small: op volume is 3% of the auction. In 2014-17 x is 3.0 / 3.7 / 2.6 / 2.0 on ordinary mornings, 5.2 / 6.7 / 3.5 / 2.5 after a weekend, 6.6 / 7.2 / 5.1 / 3.6 after a long one. The dose of evening orders grows with the evenings.
- Surges (x at least 10 and 4 times its 20-day mean): 8,250 a year. **About three quarters have neither an item before the bell nor a pay date**, half have a gap under 0.5%, and in 68% the public was *quiet* yesterday. A third repeat next day. They cluster: 250 names on 2015-05-04. That smells of model portfolios, not of attention.
- The level of x and the retail share correlate at only 0.5: two different publics.
- `cl_big_vol` over 3% of a normal day: 31,000 a year, **over half (16,000 a year) on days when the closing auction was not even 1.5 times normal**. 19% of those had one the day before as well (base 6%). Heavy-auction rules (FL95, FH-06) are blind to them.
- Pay dates (yield over 0.5%): x rises by about 2, the auction itself from 0.67 to 1.04 of its mean. A name's past pay-date surges say something: the top fifth has ten waiting orders more in 19% of its next pay dates, the others in 1-8%.

**Ideas**

1. **Two publics (explains the deep gaps).** Household share = evening part (x over retail trades, 60 sessions) and screen part (session prints). Deep gaps down, 2% and more, sold open to close as ST-02. If *waiting buyers* hold the print up, the evening part must sort; if screen traders buy the dip after 09:30 and are the last buyers, the screen part. Trade the winner. *Kills it:* neither sorts inside the retail thirds.

2. **The weekend as an experiment.** Same names, same cause, twice the evening orders. "Noticed yesterday" names with a high evening trait (S-01, FL26, risers) sold in the opening auction after a weekend or holiday, against Tuesday to Friday. The dose is set by the calendar, not by news. *Kills it:* the excess is no larger than in names with a low trait.

3. **The guaranteed close.** Blocks at the close of 3% or more of a normal day, auction normal, last half hour moved over one unit. The bank bought ahead of its promise; the push isn't information and the auction shows nothing. Against the push from the next opening auction to the close. *Kills it:* equal pushes without a block come back as much; or the bank never hedged and still has to buy, then the sign is the other way.

4. **The client is done.** Closing blocks on three of four days in one direction of drift, then a day with none: against the drift, three sessions. While they last, no fade. *Kills it:* direction can't be read from the drift.

5. **He sells to people who are waiting.** Retail frenzies owned overnight (PF39: 10.4, without news 21.1) are sold in the opening auction to evening orders. Then only names with evening customers can pay. Closing to opening auction, top half by evening trait. *Kills it:* the bottom half pays as well, so the night premium isn't delivered at the bell.

6. **The dose of reinvestment.** The pay night pays 14.5 where the yield is over 1%, but 4.0 on 7,500 nights at 0.5-1%. Choose those by the name's own surge on its last four pay dates. *Kills it:* past surge adds nothing to yield times retail share.

7. **The basket nobody announced.** Mornings on which 40 or more names surge with no item: names that surged together before are one model portfolio. Its orders are blind and small; the late clients come tomorrow (a third repeat). Fade the open-to-09:40 residual to 11:00 in ranks 1-1000. *Kills it:* volume too small to move anything (median 2,700 shares); I fear this one.

Weakest points I see myself: no side anywhere, `op_n` is unusable before December 2013, and four good years are few.