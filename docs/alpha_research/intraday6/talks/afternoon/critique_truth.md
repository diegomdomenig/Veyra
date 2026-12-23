# Critique: truth and novelty (afternoon, AF)

*2026-12-22, independent critic. 2012-2017 only. "/" is gross / cost in bp; my own forecasts are guesses. Four logged looks at the trade store (all CF38).*

**In short.** Three to test first (01, 03, 04), each with a changed rule or control. Five more with a repair (09, 06, 02, 08, 05), one free diagnostic (13), four to drop (07, 10, 11, 12). The most common
fault: the nearest tested rule already holds the control, and it did as well.

| Id | Verdict | Score | My gross / cost | Trades a year |
|---|---|---|---|---|
| AF-01 | repair (controls) | 7.5 | 5 / 4.3 | 2,500 |
| AF-03 | repair | 7 | 6 / 3.3 | 175 |
| AF-04 | repair (story, ledger) | 6.5 | 10 / 5.5 | 350 |
| AF-09 | repair: part (a) only | 5.5 | 6 / 3.6 | 200 |
| AF-06 | repair, after AF-01 | 5 | 4.5 / 5.2 | 2,000 |
| AF-02 | repair | 5 | 5 / 4 | 250 |
| AF-08 | repair, wait for data | 4.5 | 7 / 7 | 220 |
| AF-05 | repair | 3.5 | 2.5 / 2.8 | 80 |
| AF-13 | keep as a diagnostic | 3.5 | 0 / 0 | - |
| AF-07 | drop | 2.5 | 1 / 2.2 | 200 |
| AF-10 | drop | 2.5 | 3 / 5 | 200 |
| AF-11 | drop (a line in AF-02) | 2 | 1 / 1.7 | 80 |
| AF-12 | drop | 2 | 1 / 3.5 | 800 |

## AF-01 The minute he leaves: repair

- **Payer:** clear, and the story gives the sign.
- **Missed neighbour: FL84**, "after it ends, against, 30 minutes": 0.3 / 8.1 (t 4.7, 382,000 trades). "Order ends" *was* tested, with another detector. New are the
  volume path, the quiet peers and the hold to the close.
- **For it:** TS43. Smooth moves followed to the close lose 1.9 to 2.3; jumpy ones faded lose 0.8 to 0.9 (another exit). "Pushed, not jumped" points the right way, by about 3.
- **Against it:** FL82's 4.5 on heavy days mixes orders that ended with orders that run. It may be a plain premium for heavy volume; then "dry" adds nothing. Control (b), which would show it, has no number in the thesis.
- **Repair:** match both controls to the main cell by size of the residual (three bands) and half hour, or a larger move wins by itself. Dead if gross is under 4, *or* the lead over still-wet is under 1.5, *or* over one-jump under 1.5. Closing auction as main: same cost in ranks 201-700, and it keeps the last five minutes.
- 15,000 trades in six years decide this.

## AF-03 The fund larger than its pond: repair

- **Not as new as said:** TS2's ten ETFs already contain GDX, XBI, XLF, XLE, SMH and IWM (4.8 / 3.1; over 2 sigma 8.7). FL2's sort of member stocks by pressure gave -0.1 (n 29,879). New is only the dose over time within one fund: a good test.
- **Rival story:** volatility. TS2 pays 14.2 with VIX over 20. XBI's 3x funds were born in May 2015, just before biotech's wildest year. Before against after proves nothing by itself.
- **Wrong weight:** L(L-1) is 6 for a +3x fund and 12 for a -3x fund. Summing dollar volumes ignores it.
- **Repair:** pressure = (6 x bull + 12 x bear volume) over the fund's own volume, x |move|, the line rescaled to give the same number of days. Compare high and low ratio at equal move *in sigmas* and equal VIX half. Out in the closing auction as main (GDX,
  XBI: 1.2 instead of half a spread; the funds trade until 16:00). GDX apart. Dead if high less low ratio is under 3 after matching.

## AF-04 With the seller, never with the buyer: repair

- **The story fails for the largest list.** "Nobody sold ahead because that needs dear borrow" can hold for leavers. The sold side of the equal-weight rebalance is the *quarter's winners of the S&P 500*, the easiest borrow in the market.
- **It throws away the best number in the file:** FL46 on the day, *both* sides, 11.1 / 5.0 (t 5.1), unhedged because it is long and short.
- **Law from the same data:** additions -30.2 and leavers +42.6 come from FL40, whose main rule was -8.6 (t -1.0). In the 400 and 600 the joiners made +1.1 (180 trades): there the buyer is *not* late. CF24's own count of S&P 500 leavers: 26.4 (t 1.4, 33).
- **Repair:** two books, judged apart. (i) Events: leavers short; S&P 500 additions short; 400/600 joiners as control. (ii) Rebalances: FL46 and FL47 from 14:00, both sides, main; sold less bought is the *finding*, not the filter. Share updates (-2.3 on both sides): a report line. Kill (ii) if both sides together are under 6, whatever the split. t by dates (24 large ones in six years).

## AF-09 Volume certain, side not: repair, part (a) only

- **(c) is taken.** CF38's expected size already uses the name's own past auctions of the same calendar class. "Russell and quarterly expiry" *is* that row: 9.2 / 3.4.
- **(b) is refuted by the parent.** CF38 also carries the last three auctions. Expected over 2x earns 5.4, 1.3-2x 6.1: no dose. Outside Fridays the main rule earns about 1.6 at 3.8, and with over 3x volume that day -6.8 [store]. "Plain days, large expected auction": -88.6 (137 trades, t -1.1). So a swollen auction without a calendar may be somebody who knows.
- **(a) is new.** Objection: a five-day programme has *one* side on all five days. Who fades it on day 4 still faces the buyer of day 5.
- **Repair:** names with swollen days 1 and 2, on days 4 and 5 only (day 3 is the expiry, already CF38). Day 5 is main: after it nobody comes. Out at the next open. Control: the same names and evenings a month later, and unswollen names on day 5. In 2012-2017 there are two windows: count only; fix the bar now (at least 3 over the control).

## AF-06 The reversal list at its own minute: repair, after AF-01

- **Waiting costs:** PF23 pays 3.9 at 13:00, 3.3 at 14:00, 2.8 at 14:30. A name that waits an hour gives up about 0.6 before the dry mark helps.
- **Repair:** first the free cut: PF23's 13:00 trades split into still wet / just dry / never wet. Go on only if still-wet is at least 2 below the rest. Then main = drop them; "enter at their dry mark" is the variant.

## AF-02 Toronto shows its hand: repair

- **Original**, and the volume count convinces. But volume isn't pressure.
- **The parent failed its control:** PF4 7.3 (t 2.4), and the minutes *before* New York's publication 6.0 (t 2.2). As market-on-close 1.5. What paid was the limit, not the news of the imbalance. Any limit 1.5 gaps away in the auction earns 3.3 (CF38's control).
- FL9: jumps at publication *go on* to the next open (1.2, t 4.1).
- **Power:** about 1,500 fills on clustered evenings, nights of 100 bp or more: a standard error near 3-4. A true 7 can't be told from the floor of 3.
- **The trade is dead live** in the form that history can judge (Toronto's minute moved to New York's cut-off).
- **Repair:** measure the story first, inside the session: does the residual move 15:40-15:43 go on to the New York close in two-city names (follow) and return by the next open (fade), at 1 unit, against US names and Toronto holidays? No fade trade unless it passes. Then the fade must beat US names at the same limit distance by 3.

## AF-08 The first print prices the industry: repair, wait for data

- **Truth:** the opposite story is as good, and as far as I remember the literature finds rivals *falling* on large completed offerings. The thesis lets the table choose: a coin with two winning sides.
- **Not without a warning:** the final price against the range is known the evening before, and indications run on the tape before the first print.
- **Repair:** one signed test. Trade the *difference*: peers of hot firsts long, peers of cold firsts short, surprise ranked against the last ten; a general fall cancels. The mean of both is the rival story. Kill under 10 for hot less cold. Drug developers out.
- **Order:** collect offer prices first, take the open of the first day from daily bars, and count the hot and cold events. Standard error near 5 in six years. Build minute bars only if at least 25 a year remain on each side.

## AF-05 Three settlements: repair, low priority

- **The other two markets already said no:** LL93 (gold jumps, GDX follows) -3.3, to the close 0.2; LL85 (Treasuries, rate-sensitive funds) 0.1, to the close -0.8. They ran at all hours; the settlement minute must turn nothing into 4.
- The 8.9 is three energy funds on 165 days, unhedged, picked as a wrong sign from 3,238 rows.
- **Miscount:** "27 days a year in oil" is the count *without* the "under half of beta" filter. With it perhaps 10.
- **Repair:** main without the lag filter (a variant), SPY hedge, XLE alone apart from XOP and OIH. Kill if gold *or* Treasuries is negative (the thesis says "and").

## AF-13 No regular client before results: keep as a diagnostic

- A sensible report line for FL7 and PF13, not an idea: it touches 2-4% of trades of books at 2 / 5. The count is of flow, the books trade the *price* habit. Add the split when FL7 is run again.

## AF-07 Wet and dry in the funds: drop

- Fund moves don't come back within the afternoon: TS8 faded -0.7, to the close -2.5, *on volume over 1.1x* -1.0; TS11 0.4. A sector ticket is hedged into the members within seconds.
- 150-250 trades a year can't show 3. ET-04 has the better version (the sign from 500 tapes).

## AF-10 Home is closed: drop

- New York's last hour still trades 77% of normal in these names: the checker isn't away.
- TS17 is the opposite measurement for bond funds: HYG and LQD moves from 11:00 *go on* to the next close, 7.5 (t 4.5).
- Some 15 days a year, two of them full bond holidays: about 90 day clusters in six years. An 8 can't be told from zero.

## AF-11 Toronto shows New York's hand: drop

- By its own arithmetic at best 1 net. FL9: following such jumps earns 0.4. AF-02's repaired first step (does the push go on after 15:43?) answers it on 50 names.

## AF-12 The client who didn't come: drop

- The parent is measured, and nearly zero: fading a late move from 15:30 0.3 (t 0.6), on light volume 1.1. Late moves are habits (FL7, PF13), not pushes.
- "Silence" is judged at 15:44, before the auction, his usual door: he can't be called missing yet.

## Doubles

- AF-01, AF-06, AF-07: one bet. AF-02, AF-11: one question. AF-09 (c) is CF38. AF-03 is a subset of TS2 with a dose.
- **Order:** 01, 03, 04, the cut for 06, 02's first step, 05, 08's count. 09 waits for the later years.
