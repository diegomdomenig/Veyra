# Round 6, third wave: what is tested, and how

Two pairs wrote 19 ideas from the new retail details (`brief3.md`); two critics judged each (`talks/w3_*/theses.md`, `critique_truth.md`, `critique_practice.md`). None survived as written; eight questions go on, in the critics' form.
Read `testing_brief.md` first: it holds unchanged, as do the rules for all in `queue2.md`. Where this page rules, this page wins. 2012-2017 only.

**Corrections to `brief3.md`** (found by the pairs). `nn_bs` is a public purchase right after *another buyer's* trade, not into a falling price. `imp_*` holds only the fraction of the last cent: a price only in one-tick names, and there it says nothing about the next half hour. So the wholesaler's price
is no signal in our data, and round 5's F-09 is closed with it. `op1_n` counts two prices, so waiting orders = `op_n` - `op1_n`/2, usable from 2014. Odd-lot buys carry a daily batch at 14:00-14:05 from 2014 to early 2016: leave that bucket out.

**Clock.** `op_*` is known only 5 minutes after the stock's *own* opening auction (use 6). `check` can't see that in a table of your own: read it twice and say so.

## F462, who had waited for the bell (4)

*Queue*: q = waiting orders this morning over the name's own habit (median of 60 sessions, floor 1). *Cleaning (RB-10)*: a morning's tickets count as a robot's if their mean is under 20 shares **and** under $1,000; a robot's mornings are missing, never zero. The "many names at once" rule uses only what is known at the entry minute.
Everything is a slope on log(1 + q), clustered by day, in volatility units and in bp, inside thirds of yesterday's return (long queues follow yesterday's risers).

- **RB-01, silent gaps up.** Test, not a trade. Gaps up decide, gaps down are the placebo. Matched on gap, first-ten-minute surge and imbalance; from 09:41 (later if the stock opened late) to the closing auction and to the next open. Silent against own item is reported for gaps over 3 normal nights. *Dead* if the silent slope has t under 1.5 or the wrong sign; then
  the queue is closed as a column and RB-02 and RB-03 are only reported.
- **RB-02, tonight's buyers were in line this morning.** PF39's 3x nights (its own trigger): slope inside thirds of the gap's share of the day; rival: retail imbalance after 13:30. A weight, no cut. Alive if positive in silent names and in three of four years. RT-05 is the second table: the same nights by surprise in the *number* of retail tickets. Count the two as one try.
- **RB-03, S-01 and EV21 by this morning's queue.** A reading of the open-to-close short, not tradable. Only if the slope holds: yesterday's queue as a weight at 09:25.
- **RB-06, a second unit at 10:00.** No queue in the rule, all six years. ST-02's names, not under Rule 201, the public a net buyer 09:30-10:00: sell at the market at 10:00, out in the closing auction; the next open as a column. Control: the same names with the public selling. Show own item and none apart (ST-02 lives where there is one). Cost near 12.5, not 10. *Dead* under 17,
  or under 8 above the control.

## F463, which way the small public leans (4)

*Lean*: the public's net side against (or along) the stock's move, as a surprise over the name's habit in the same clock window. **Three meters side by side, always:** odd-lot tickets (2014-17), number of all retail tickets (2012-17), net retail shares (2012-17). Both critics counted that the small tickets' surprise is about 0.03-0.13% of the day's volume, so they can't *absorb* news; the lean can only
be a *mark*. If the number of all tickets sorts as well, it replaces the odd lots.

- **RT-01, results nights.** LW-01's trades and the evening-before group, one pooled slope with a dummy for the group, inside thirds of the move and of the move after 14:00; shorts under Rule 201 out. Two-sided, since the nearest evidence has the other sign (WC-02's control). *Dead* if leaned less along is under 6 or t under 2; read the evening group apart.
- **RT-04, one o'clock.** PF23's own 13:00 trades plus an item cell. Three cells: the company's own word or a rating, somebody else's story, none. Interaction = first less third; the middle must lie between. To the next open. *Dead* if it is under 4, t under 1.7, or both slopes have one sign. The only trade is the faded, leaned half without an item.
- **RT-02, the bell remembers.** Pay dates: memory = mean surge of the opening auction on the name's last four pay dates, each divided by the same day's median of non-payers; no third Fridays, no index rebalance days. Night into the pay-date auction, yields over 0.5%, against bottom-third memory inside bands of yield and halves of retail share. The day leg is only a column. *Dead* if top less
  bottom third is under 5.
- **Columns only, one table each, no verdict of their own:** RT-03 (ST-02's gaps by past lean and by distance under the 250-day high), RT-07 (CR-01's downgrades by the lean of the first hour, 10:31 to the close, inside thirds of that hour's move).

**Dropped:** RB-04 (runs inside RB-01 at best), RB-05, RB-07, RB-08, RB-09 (RT-02 has the better meter), RT-06, RT-08, RT-09.
