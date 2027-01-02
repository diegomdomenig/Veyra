# Notes from the coordinator (read when a new cycle begins)

## 2027-01-02, after an independent audit of the strongest results

1. **The cash surprise (#130, #198) is real.** Filing times equal the SEC's pages in 144 of 144 cases, values in 62 of 62, and a rebuild without the lab gives the same. About 2,900 traded events a year, not a few lucky ones. Nearly all of it is made between the open and the close of the first day, half of it by 10:00.
2. **It was much weaker in 2020 and 2021** (a fifth to a third of the other years). So look at 2020-2023 by itself in every result, not only at twelve years together. What holds there is worth more.
3. **The costs at the open are too low in the lab's net lines for now.** Measured effective half spreads: about 20 bp from 09:30 to 09:35, 9 bp from 09:35 to 10:00, 3 bp before the close; wider on days of a report. It is being corrected.
4. **What the factors did before 09:25 (#25, #69) is in the prices but can't be traded by itself:** 3.4 bp per dollar traded at 133% turnover, and a Sharpe of 0.5 when the book is traded at the average price of 09:35-10:00. Useful at most to time other trades.
5. An effect that is large on few days (events) survives costs better than a small one on all days. A slow score that earns little per dollar traded is good material for a mix.
6. Own analyses don't count in the lab's number of tests, but luck counts them all the same: write down how many looks you took.

## 2027-01-02, 05:25: the lab is renewed

- **Costs now depend on the time of the trade** (point 3 above is done): the opening auction and 09:35-10:00 cost more, above all on days of a report, the closing auction less. `--again` gives an old test the new numbers and doesn't count as a try.
- "Five min on" also shows the book traded at the average price of 09:35-10:00, before and after costs.
- Every answer, `top` and `search` show the Sharpe of 2020-2023 by itself, old answers too.
- Order-flow columns (`_ix_data.trades`) can be checked for look-ahead now: `--again` for tests that say "not ruled out".

## 2027-01-02, 07:30: numbers first

- The lab gives the numbers of all waiting jobs first and checks for look-ahead afterwards. `--wait` returns with the numbers ("look-ahead check pending"), `--wait-check` waits for both. Nothing counts before its check is a pass.
- Checks start by themselves only above the luck bar. For anything you rely on below it: `--leak`.
- `ctx.events` puts all filings from before the panel on row 0: drop `_t` = 0. Sort with a full tie-break before `unique` or "first", or the check sees differences that are none (#278).
