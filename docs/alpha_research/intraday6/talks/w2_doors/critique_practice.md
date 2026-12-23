# Critique of w2_doors, lens: practice

*2026-12-23. Counts are mine, 2012-2017, from parquet files; no return after an entry was read. Table numbers are gross / t / cost in bp. [c] counted, [d] a difference of two table rows, [g] guess.*

**General trap:** the closing-auction cut-off of NYSE names is **15:45** in all of 2012-2017 (some 60% of our names [c]), not 15:50. The engine wants a decision strictly before it, so 15:40.

## DO-04 · Nobody carries it over tonight's bell: REPAIR, score 8
- **Objection 1, the date.** "A story with the date" can't be coded, and the 52-week rule gives a week, not a day. But Benzinga prints a daily list of the day's reporters, nearly always between 01:00 and 08:00, on about 240 days a year. It names 55% of our evening reporters in ranks 1-1000 [c].
- **Objection 2, the filter kills the trade.** That list is itself an item in `r3/news.parquet`: with "no item today" read there, **none** of the listed names is left [c]. Use own items in `r3/events.parquet` (story, 8-K, release, rating, offering), not lists.
- **Counts.** Evening, over 1 unit at 13:00, no own item: 340 a year, 490 in 2015-17. Named by that morning's list: 180 a year, 264 in 2015-17.
- **Cost.** 5-6 holds for ranks 1-600; ranks 601-1000 pay 8.4 (PF23). Blend about 6.5.
- **Repaired rule.** Evening reporters named in a schedule story published before 12:00 that day; own items only as filter; ranks 1-600 main, 601-1000 apart; rest as written. All calendar names as a second row. Tomorrow's morning reporters only by the 52-week rule, shown apart.
- **Mine:** 7 at 6.5, 180-260 a year. Error near 3 for the listed names alone, so the path after 15:00 and the dose must carry the verdict.

## DO-05 · The free exit: KEEP, score 7
- Known at 13:00, no new position, no borrow, and a measured parent (6.0 / 3.8, error 1.6).
- **Objection.** 6.0 is one cut; the honest prior is 3.9. And it is small: 700 exits x 3 net on $25,000 is some $5,000 a year.
- **Fix for the coder.** PF23's list holds ranks 1-600 at $20 and more only: say so. Report the paired difference per position, hedge included on both sides.
- **Mine:** 4.5 at 1.6, 700 a year. Error near 1.1, so the kill line of 3 is a real one.

## DO-02 · Is there somebody above?: REPAIR, score 6
- **Objection.** 8% is two daily deviations in one name and six in another, so the overhead share partly sorts by volatility, and a bp gain grows with volatility by itself. The error of the thirds' difference is 3.7 (PF33 implies 147 bp a trade), so a bar of 4 is one error.
- **Repaired rule.** Band = present price to 4 daily deviations above it. Thirds formed within volatility halves. Report the slope over all breaks as well as top less bottom. Dead if the slope has t under 1.5.
- **Mine:** 10 at 7.0 in the top third, 530 a year. A cut of priced trades: cheap.

## DO-09 · The third auction: REPAIR, score 6
- **Objection 1.** 140 / 1.9 falls to 12 without its six best days. "90" carries an error of 70.
- **Objection 2.** The takeover filter of FA-03 is missing. The orders lie there before the news is read, so an agreed price fills us.
- **Objection 3.** The engine has no reopening entry, and `n_reopen` is per 5-minute bucket. `trade_buckets.first` is the reopening print only when the bucket before was empty. For shorter stops take the open of the first minute after the gap (F405's `i1`).
- **Repaired rule.** FA-03's 160 events; fill at that open if it lies 3% or more beyond the last price moved with the fund; out in the closing auction; cancelled if a deal story is out before the print, deals after it left in. No sell in a locked name. **Main measure: the paired difference to FA-03's entry in the same event**. Dead at zero or less.
- **Mine:** 70 at 6, 25 a year. The broker's answer comes first.

## DO-10 · Fresh and old: KEEP, score 6
- No trade, one table, a clear use.
- **Undefined:** PF23's score is a mean of five measures and can't be "split". Split the residual since the open against the sector fund, each part in its own window's deviations; ten-session and peer parts stay outside.

## DO-07 · The opening print breaks the level: REPAIR, score 5
- **Objection.** As written it isn't TS27. The limit fills 1,290 times a year before the overhead condition [c], but the median fill lies only 0.56 daily units (86 bp) above the fair start and 21 bp above the limit; 42% are under half a unit. The right yardstick is FL28 out at the close (**3.0 / 1.8 / 3.1**), not TS27 at 2 units (12.2).
- "Upper half" of what? Undefined.
- **Repaired rule.** Limit at the higher of the ten-session high and fair start + 0.75 daily units, sent at 09:25. No overhead condition: overhead (as in DO-02) is a sort afterwards. Control as written, matched on distance to the high.
- **Mine:** 5 at 3.2, 450 a year [g]. After DO-02.

## DO-01 · Yesterday's list had fifty places: REPAIR, score 4
- **Its mechanism is refuted twice in F450.** (1) If evening readers push the open, the night before must pay the holder: names up 8%, bought at the close, sold at the open, **lose 9.3 (t -2.1)**. (2) At gaps of 2-5% the size of the jump, which decides who is on the page, does nothing: 51 / 48 / 42 for jumps of 4-8, 8-15 and over 15%.
- The rule drops the gap, the only thing with a dose (up 8% without a higher open: -7).
- Variant (b) has no support: down 8% and 2% lower, sold, loses 19 (t 0.5).
- **Power.** Counted after the filters, 5-12% up: 1,640 a year in places 1-50, 1,590 beyond 100, but the latter on some 410 days, 36% of them on 30. A difference of differences has an error near 12 [g, from the grid's 4.0]; a bar of 8 is noise.
- **Repaired rule.** No new trade: place as a column in F450's grid (up 4% or more), inside its gap bands, error by day. Dead unless places 1-50 beat 100+ with t over 2 in the bands from 0% up. Drop (b).
- **Mine:** 17 at 5.4, what the grid makes without any place (19.1).

## DO-03 · Three o'clock's six hours tomorrow: REPAIR, score 4
- **Objection.** The unhealed early bars, half of the sample, have a tested cousin of the opposite sign: large moves without news still there at 15:40 (NE67), followed, make 2.0 to the next open and 7.0 to the next close, so about **+5 with the move during the next day** [d].
- "Two bp an hour" is one look, errors 2-4 a cell.
- **Repaired rule.** Late bars only (14:00-15:35, ranks 1-600 at $20 or more), healed or not; market-on-open, out in the closing auction; control as written. Drop the early bars and variant (b).
- **Mine:** 3 at 3.2, 900 a year, error near 2.3. An answer, hardly a trade.

## DO-06 · The offer at the price the news was worth: REPAIR, score 4
- **Objection 1.** NE60 has no implied price: its score is a count-weighted sum of moves in deviations times a fixed slope of 0.1. Only LK48 has an implied move.
- **Objection 2.** The best guess is under its own bar: clean fills earn 2.4-3.7 (PX-15), the auction saved is 1.2, the drift given up after 10:30 is 1.3 (NE60). About 2.5 against a kill line of 3.
- **Objection 3.** The engine's `target` is one fixed price; an order moved every five minutes needs new code and loses its place in the queue.
- **Repaired rule.** A variant of DO-05, LK48 only: one fixed exit limit set at 10:00 at implied move + 1.5 units, strict trade-through, not moved; unfilled to the closing auction. DO-05 goes first.
- **Mine:** 2.5 (a difference), cost -1.2, 300 fills a year [g].

## DO-08 · On the page you leave, off the page you stay: DROP, score 2
- **Both signs are against it.** Main rule: buy back the listed riser at the close. But listed risers *fall* over the night (-9.3 for the holder), so the fader should stay. Variant (b): stay in listed fallers. But PF45's night costs 3.7.
- 15:45 is too late for NYSE names in these years.
- Counted: PF23 holds 220 listed risers and 248 listed fallers a year, PF33 130 and 145. RG-08 and OF-08 already ask "one auction or the next".

## Order I would test
DO-10, DO-04, DO-05, DO-02, DO-09 (after the broker's answer), DO-07.
