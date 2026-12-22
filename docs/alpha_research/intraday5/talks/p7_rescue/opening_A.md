**Opening A: mechanisms.** I parsed both result files (3,261 variants). 187 variants have |t| >= 4 and gross below cost. I sorted them by *why* they are below cost, not by family. Counts marked (c) are my own, 2015, no returns.

### Three puzzling facts

1. **The night book is paid back in full by day, and nobody listed the trade.** PF36 earns 5.4 to the next open and -0.3 to the next close. So its names lose 5.7 between the auctions: about 9.6 on the longs, 1.8 on the shorts. The day book we built from stories (PF37) earns 2.5. The unlisted leg is twice the listed one. Same hole elsewhere: PF39 goes from 19.8 at the open to 6.9 at the close (-12.9 by day), and PF45 from 44.6 at the close to 26.0 at the next open (-18.6 by night). *Cause:* the bidder at the opening auction (retail queues, holders paid for the night) isn't there at 15:59, and whoever sold to him sells all day.
2. **The limit-on-close trades carry no hedge.** 7 to 41 bp on 7,000 to 200,000 trades, t about 2. The engine hedges `loc` fills from the next open, so "next open" variants hold naked stock overnight. Fills are 70% one-sided on the day they happen, and ten days hold 28% of them (c). The t measures the index, not the idea. F11, PF25, PF4 and CF38 are untested, not weak.
3. **The best opening trade is done after the auction we wanted.** Names that open 5 minutes late fade by 44.0, at a cost of 17.3, because we enter after the print. NYSE accepts orders for a stock until that stock opens. At 09:31 about 138 of the top 1,000 haven't opened, at 09:33 about 39 (c). A third of TS27's fills are such names (c), priced with a fair value that was six or more minutes old.

A general remark: parallel netting failed because the parts are one number. But effects in **different windows** can't be one number. Rank correlation of the 14:30 reversal score with the last-half-hour habit is 0.02, and with the night score 0.10 (c). One entry can collect several of them.

### Ideas

**A1 · The bill for the night.** At 09:25 take the night book's names with the sign turned round, open to close. Better: only where the pre-market shows that the night was paid (gain over half a unit of `sig_on`). *Other side:* those who queue overnight for the open. *Why new:* it exists only as a difference between two rows. *Expected* 6-10 at 3-5. *Killed by* equal earnings from volatility alone, or by day beta (the night hedge uses the overnight beta).

**A2 · An order for an auction that is already late.** At 09:31, for NYSE names not yet open: fair price = previous close moved with sector and SPY as they trade *now*; limit-on-open orders 1.5-2 units away. Out at the close or 10:30. *Other side:* a market-on-open imbalance the market maker is showing around, with no natural seller. *Why new:* all late-open ideas enter after the print. *Expected* 25-40 at 3-7. *Killed by* fills that come from news we lack.

**A3 · Hedge at 16:01, not at 09:30.** The same limit-on-close orders, fills known from the print, SPY sold at once in the evening session (a cent wide). *Expected:* same gross or half, t from 2 to 6. *Killed by:* the gross was the index bouncing. Then we close four families for good.

**A4 · One toll, three roads.** At 14:30 buy names that are (a) down against peers without news, (b) habitual risers in the last half hour, (c) night-book longs; sell the mirror. Out at the next open. Three mechanisms (impatience, a standing order, the overnight bid) pay one after another: 2.8 + 3 + 3, one cost of 5. About 12 names a day (c). *Killed by* the effects cancelling: a habitual closer may be the one who made the residual.

**A5 · The hedge must earn.** We hedge with ETFs whose alpha is zero. Hedge open-to-close longs with a basket of the names from A1 in that sector, and overnight shorts with night-book longs. The effect that couldn't pay its own cost replaces a cost already paid. *Expected* +4-8 for +1.5. *Killed by* a noisier hedge.

**A6 · Reversal in cents, not in sigmas.** Every fade picks its tails in standard deviations, but the spread is paid in cents. A 3-sigma move in a sleepy utility is worth 2 bp. Rank the cheap list by residual in bp over expected cost. *Killed by* volatile names moving on private news.

**A7 · The desk is full.** Fades double when SPY moved over 1.5 units since 10:00 (7.5; 9.9 to the next open), but not with VIX alone or news counts. *Cause:* index market makers hold the basket's risk and widen on single stocks. So measure the *inventory* directly: signed SPY, QQQ and IWM flow against the move, then fade only the names in which the basket is heavy. *Killed by:* it is only wrong betas.

**A8 · Fall, bounce, sink.** Down 8% in session: +44.6 to the close, then -18.6 overnight. Double the closing order: sell the bounce and go short to the open. *Why it lasts:* day traders buy forced sales but won't carry them. *Killed by* Rule 201 (short sales barred after -10%), or by the t of a difference between two noisy numbers.

**A9 · The regular customer, from the other side.** We front-run habitual closing flow from 15:30 (2.4 at 5.4). Instead *be* the closing auction's other side, against the habit, out at the open: cost 2.6. *Killed by* a pressure too expected to leave a dent.