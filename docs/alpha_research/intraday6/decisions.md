# Round 6: what is ready for a decision

**Idea and test agents must not open this page.** It shows 2018-2021. Written 2026-12-23, about 05:55. Details: `results.md`.

Every rule was written down and committed before 2018-2021 was priced. About 58 ideas got that far in round 6; about 25 met their bar. With that many tries, a few passes are luck. The check on 2022-2023 is what sorts them out, and each trade
gets it once.

Money columns: backtested, $25,000 a trade, at most $250,000 of new positions a day per trade type, after modelled costs. They flatter, because the list was picked after these years had been seen. Sharpe is per trade type alone.

## Answers of the owner, 2026-12-23

- **Questions 1-3:** the check on 2022-2023 was approved for all eleven trades, for CR-06 as the twelfth and for the changed EV122. Done, except RT-05, whose data is still loading: `check_2022_2023.md`.
- **Repeat looks at 2022-2023 are fine from now on.** 2024-2026 is for strategies and, in some cases, single alphas: one that loses a lot there leaves the strategy.
- **LL25 and LL21** come back into paper trading with our own peer list. **EV34 and EV129** are in the book. **The backup** is deleted.
- **Not answered:** Massive on machine learning, options data, OpenRouter credits, re-scoring strategy 1 and the library.

## 1. Suggested for the one check on 2022-2023 (one version per family)

| | Trade | 2012-17 bp / t | 2018-21 bp / t | Cost | A year | Net $ a year, 2018-21 | Sharpe 2018-21 |
|---|---|---|---|---|---|---|---|
| LW-01 | Results or call today: hold the day's move from the close to the next open | 12.0 / 15.4 | 14.7 / 11.3 | 3.8 | 2,900 | 32,000 | 3.2 |
| L-04 | Limit order in the opening auction for the peers of a company with overnight news (round 5) | 18.5 / 15.7 | 20.7 / 11.8 | 3.9 | 7,700 | 94,000 | 4.2 |
| ST-02 | Short the deepest opening gaps in stocks the public trades, to the close | 49.9 / 6.8 | 36.5 / 3.4 | 5.3 | 1,000 | 73,000 | 1.5 |
| CR-01 | A broker's ratings: with them in the public's stocks, against them in fund stocks | 16.9 / 3.4 | 24.3 / 3.5 | 2.8 | 280 | 14,000 | 1.5 |
| SH-02 | Buy the fourth or later stock of a sector to fall 8% in a session, to the close | 57.5 / 2.9 | 92.2 / 4.1 | 12.5 | 150 | 23,000 | 2.0 |
| LD-12 | Short stocks up 5% since the open without news, to the close | 34.2 / 5.2 | 29.2 / 2.9 | 13.1 | 230 | 6,000 | 0.6 |
| FI-13 | The cash flow table that the earnings release left out, three sessions | 61.4 / 5.0 | 55.1 / 2.3 | 5.4 | 54 | 4,000 | 1.0 |
| E-01 | Into the dividend pay date and out of it (round 5, two halves) | 29.7 / 5.3 and 18.2 / 4.1 | 18.7 / 2.4 and 19.1 / 2.9 | 5.7 | 1,040 | 36,000 | 0.9 and 1.1 |
| RT-02 | Dividend payers whose opening auction swelled on past pay dates, held over the night before the next one | 10.4 / 7.5 | 14.1 / 3.1 | 4.8 | 350 | 10,000 | 1.2 |
| RT-05 | A rise on three times the usual retail buying without news, held over night, weighted by the retail tickets (PF39 improved) | 18.5 / 5.4 | 26.5 / 2.5 | 5.3 | 1,100 | 29,000 | 1.2 |
| P5-01 | The night list by limit order at the close (round 5) | 7.8 / 15.3 | 6.0 / 4.7 | 3.5 | 16,600 | 18,000 | 1.1 |

Known weak spots, to be reported whatever the check shows: LW-01's short side made nothing in 2020-21; ST-02 and LD-12 need shares to borrow; SH-02 comes in clusters on bad days; FI-13 will have some 60 trades in two years, too few to prove much; L-04 is a
cousin of LL25 (0.32); RT-05's median night makes only 2, 2018 lost money; RT-02 overlaps E-01's last night.

## 2. Met their bar, but could wait

UD-02 takeover mornings (27 a year), UD-03 bids under takeover targets ($3,000 a year), FI-07 officers' sales (thin), BG-03 giants beside news (use: when NE60 agrees), BG-02 (cousin of TS27), FA-03 jumps after halts (true cost near 40),
SH-10 and S-01 (relatives of FL26, which failed in 2022-2023), S-03, RG-02 fades when SPY moved (3 bp left), AF-03 by dose (picked afterwards), RG-01 (nothing left).

## 3. Changes to trades in the book

- **EV122:** don't short downgraded fund names. 44.2 becomes 53.2 in 2012-17, 19.9 becomes 33.2 in 2018-21; the trades left out made -34.1 and -87.1.
- **EV110:** the cleaner list of insiders' forms (NW-01 during the session, FI-02 from the closing auction).
- **Netting:** don't sell at the close what LW-01 or FI-02 buys that evening (+20.1 at 4.8 in 2018-21).
- **CO-01:** for overnight purchases in stocks that are lifted into every close, buy at 15:41 instead of in the auction (+5.6 for 2.5 of cost; +2.0 for 2.2 earlier).

EV122 and EV110 have had their look at 2022-2023. A changed version is a new rule, so paper trading is the cleaner proof.

## 4. Questions for the owner

1. Run the check on 2022-2023 for the eleven trades of section 1?
2. LW-01 with both sides (as tested), or long only? Suggestion: check it as tested, with the sides shown apart.
3. CR-06, buying downgraded fund names (20.8 / 4.0, then 36.9 / 4.2 at 4.8): keep it out, or let it have its check? It was ruled out before 2018-2021 was seen, by a line that rested on 83 trades.
4. Take the changes of section 3 into paper trading?
5. Still open from before: LL25 and LL21 back into paper trading with our own peer list; EV34 and EV129 into the book; Massive's answer on machine learning; options data; OpenRouter credits for the AI reading; re-scoring strategy 1 and the library on the
   repaired data; deleting the 2.5 GB backup.

## 5. What this round closed

Pairs within the day; resting orders inside the session (our simulator had flattered them: stray prints filled orders that nobody could have had); trades in the hours around a call; the last half hour of index funds; bonds within the day; flow without
retail; most fades at one o'clock; choosing stocks by size, spread or retail share as a cure for costs in older trades.

What the survivors share: **a known fact that few have read yet** (forms, tables, results), **who trades the stock** (public or funds), and **a cheap door** (one or both auctions). Pure price patterns inside the session paid only after large falls and rises.
