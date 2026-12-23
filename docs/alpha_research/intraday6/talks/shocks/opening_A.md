**A's opening. Returns are rows of the 2012-2017 table; the counts are mine, on events, flow and volume only, no price after an event.**

### Three facts that puzzle me

**1. A halt with news comes back; a gap with news goes on.** Fade the jump over a news halt: 143.7 (EV28, 115 trades, t 3.0, 5 of 6 years), 120.1 on the stricter list. The same animal seen by TS61: *following* the reopening after news **loses** 155.4 (100 trades, up in 0 years), FL68 -125.9. The overnight gap on news goes the other way (sold at the open 70.0, NE68). Same information, same "one price for everybody".
*Cause, I think:* overnight the opening price is made by people who had hours. A halt gives thirty minutes to those who sit at the screen: who has to be out sends a market order, who would take the other side needs an analyst first. The reopening collects the frightened and not their counterparty.

**2. The day after pays for the wrong hours.** TS60 without news: 72.7 at the close, 55.7 a session later: night plus day two cost 17. But fallers of yesterday bought at *10:00* earn 22.8 to the close (TS96, t 3.6, 1,505). If the populations are alike, the hole between 16:00 and 10:00 is about 40 deep. Margin is computed at night, brokers sell in the morning, dip buyers of yesterday see red at 09:31.

**3. The law is visible in the tape, but not where we looked.** Day-two signed flow (share of volume), names that stopped just short of the -10% trigger the day before against names that just touched it (ranks 1-1500):

| yesterday's low | n | day-two net flow | day three |
|---|---|---|---|
| -9 to -10% | 3,098 | **-0.5** | -0.2 |
| -10 to -11% | 2,526 | **+3.2** (se 0.15) | -1.0 |

A jump of 3.7 points at one tick of depth, 20 standard errors, in sweeps too, gone and reversed the day after. Nobody became a buyer. Shorts may not hit the bid, so they sit on the offer and get *lifted*, and each lift is signed "buy". So the lock doesn't remove shorts, it turns them from takers into makers. (Side effect: marked retail buying also drops by 0.7 at the threshold. I read that as wholesalers who won't sell short to their clients, not as retail. Everything that uses retail marks on a locked day is biased.)

### Ideas

**A1. The halt's frightened majority.** Rebuild the list of news halts from reopening prints (`n_reopen`) *plus* empty minutes. I count 676 name-days with a reopening print in six years without 22 August 2013, 251 with an own item in the two hours before. Fade a reopening jump of 3%+ two minutes after the first print, out after 30 minutes. *Not* when the stock is pinned (a cash bid: range of the first two minutes under 0.5%). *Kill:* new events (not in EV28's 115) under 40 at a cost of 16-25.

**A2. The scar: same index, different stock.** SPY falls 0.4% or more within the session and climbs back to where it was within 150 minutes. I count 202 such round trips. At that minute the index return is zero, so *no beta is needed*: whatever a stock still lacks isn't the market and isn't a wrong beta, it's where somebody had to sell into the fall. On round trips of 0.6% about 95 of 1,000 names are more than 1.5 of their own units behind. Buy the furthest behind without news, sell the furthest ahead, out at the close. Everything else here (LL64, PF6) fights with beta. *Kill:* same residual, same hour, on days without a round trip earns as much.

**A3. Two holds with a hole between.** PF45/TS60's faller: sold in the closing auction of day one *always*, bought back at 10:00-10:30 on day two only if it traded under the first day's close in between. *Kill:* the hole isn't there in one population.

**A4. The shorts' queue, measured in the session.** From fact 3: on day two the excess of signed flow over the name's norm, with the price *not* rising, is the size of the short interest that waits. Large: sell short at the first free open on day three (M-01's gate, 51.2). Small: nobody waits, own it. A public number at 16:00 of the day, not a guess from yesterday's short share. *Kill:* top minus bottom third under 25.

**A5. Ask the bond.** A SPY five-minute move beyond four units: 316 a year. In 36% of them TLT doesn't move at all (under one unit). No macro news leaves Treasuries still, so the quiet-bond shocks are a futures order: fade 30-60 minutes. TLT jumped too: follow. Cost 0.5-1. TS11 pooled both and got 3.3 on falls. *Kill:* quiet less loud under 3.

**A6. Holes have addresses.** Some stocks' books collapse again and again: a one-minute low 1.5% under the minutes on both sides. If that is a trait, rest bids only in the 40 names with the most holes in 60 sessions, 1.5-2% under the price of five minutes ago, re-centred each minute with the sector. W-10 (27.1 at 4.1) waits 9% down in a thousand names and needs 25 million of buying power; this needs one. *Kill:* first stage, holes don't repeat.

**A7. The neighbour during the pause.** While a stock is halted its owners can't sell *it*, so they sell its twin. The twin's move during the pause, beyond the sector, goes back when the halt ends. Trades the liquid twin, not the wild stock. *Kill:* the news was for both.

**A8. The fall with no time left.** PF45 stops at 15:00. A faller of the last hour hasn't had its bounce when the bell rings, and nobody wants it overnight. Buy in the closing auction (1.2 a side), out at 10:30 or in the next opening auction. But fact 2 says the night is where it hurts. One of the two is wrong, and that is the test.

**Strongest:** A2 (a measurement nobody has made) and A1. **Weakest:** A7 by count, A5 because everyone thinks of it.