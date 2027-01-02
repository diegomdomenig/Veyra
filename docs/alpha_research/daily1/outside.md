# outside: facts about companies that are not in their reports or prices

Gross Sharpe, unsmoothed, 2012-2023, neutral to industry, beta, volatility and size, unless said otherwise. "Own" = my own scripts; every cell looked at is counted at the end of each cycle. Book: $1 million (owner's decision of 2027-01-02).

## What I believe now

(empty: nothing tested yet)

## Cycle 1: what is there, and a first look at the two broad sources

**Before any price** (written 11:05). Of some fifteen sources I expect most from those with a reason, daily or weekly news and many stocks:

| | Source | Reason | Direction | Horizon | What would prove me wrong |
|---|---|---|---|---|---|
| W1 | Wikipedia page views against the same weekday of the 8 weeks before | a sudden crowd of private people buys what it reads about | sell the crowd | 1 to 20 days | news articles above normal do the same |
| W2 | the same, together with the move of the day | a move with a crowd is made by private people | not sure (#resid: a move with private buyers stays) | days | no difference |
| W3 | views of a quarter against the year before | customers, not traders: sales to come | buy growth | months, paid on release days | nothing on release days |
| T1 | companies with patents in the same classes | news for one is news for the other, across industries, and nobody reads patents | follow the peers' own moves | weeks | random patent owners do the same, or nothing left after #395 (similar texts) |
| G1 | contracts of the defense department (17:00 each day, until 2021), large against market value | small companies are not followed that evening | buy | days | move over by the next open |
| G2 | federal spending on a company over a year against the year before | sales to come, seen before the report | buy growth | months, paid on release days | nothing on release days |
| E | approvals, recalls, trials, purchases by members of Congress | first look only | see script | | |

**First tests** (close unless said; all 11 sent are shown):

| Test | | Sharpe (t) | 12-17 | 18-23 | 20-23 | turnover |
|---|---|---|---|---|---|---|
| 588 | sell the crowd, latest day | -1.19 (-3.8) | -0.56 | -1.64 | -1.89 | 98% |
| 589 | the same at the open | -0.95 (-3.3) | -0.31 | -1.39 | -1.71 | 99% |
| 590 | sell the crowd, 5 sessions | **-1.54 (-5.1)** | -1.44 | -1.66 | -2.07 | 35% |
| 591 | control: news articles above normal, sold | 0.41 (1.1) | 0.83 | 0.09 | 0.45 | 34% |
| 592 | growth of views in a year, bought | 0.60 (2.1) | 0.46 | 0.72 | 0.82 | 3% |
| 593 | control: few readers for its size, bought | -0.05 | -0.03 | -0.07 | -0.09 | 2% |
| 594 | moves of technology peers | 0.58 (1.7) | 0.43 | 0.69 | 0.92 | 21% |
| 595 | only peers of another industry | 0.52 (1.6) | 0.57 | 0.50 | 0.52 | 21% |
| 596 | only larger peers | 0.95 (2.7) | 0.60 | 1.23 | 1.47 | 21% |
| 597 | control: random patent owners | 0.31 (1.0) | 0.12 | 0.46 | 0.62 | 23% |
| 598 | technology peers, months 2 to 12 | 0.53 (1.8) | 0.81 | 0.31 | 0.25 | 9% |

- **I was wrong on W1, and clearly**: after more readers than usual a stock does *better*, not worse. Negative in no half, 11 of 12 years, and made in the two liquid thirds. News articles don't do it. The side that earns is the crowded one.
- **T1 is refuted**: after the five nearest lab alphas nothing is left (-0.20, -0.06, 0.08). Whom patents tie together similar texts tie as well. Dropped.

## Cycle 2: why do stocks rise after many readers?

Expected before the test (11:10): (1) if it is only the high-volume premium, the control with volume is as good and the rest is nothing; (2) if it is the premium around releases, the quiet weeks show nothing; (3) readers at work against readers at home; (4) if it is growing interest, the slow form holds. I think (3), people at work, 50%; volume 25%.

**Coverage in our universe** (stock-days a year; stocks a year; share of these stocks gone by the end of 2023, against 0.38 of all members in 2012 and 0.13 in 2020):

| Source | Stock-days | Stocks | Gone 2012 / 2020 | Date and holes |
|---|---|---|---|---|
| Wikipedia views | 310,000 | 1,270-1,370 (60% of members) | 0.31 / 0.08-0.10 | posted in the night; the way of counting changes in May 2015 (robots out, phones in): never compare across; 7 days missing |
| patents granted | 26,000 | 950-1,160 | 0.36 / 0.14 | the day itself |
| federal spending | 16,000 | 460-600 | 0.29 / 0.11 | 90 days late for defense; **the table ends in early 2022**; amounts are as corrected later |
| lobbying | 7,000 | 870-980 | 0.33 / 0.13 | good; quarterly |
| Congress trades | 2,000-3,900 | 450-900 | 0.25 / 0.04 | begins in 2014; reports of departed senators are missing |
| trials posted | 1,500-1,900 | 130-210 | 0.47 / 0.19 | most columns are today's |
| DoD contracts | 1,000 | 94-127 | 0.28 / 0.10 | ends December 2021 |
| 510(k) / device recalls / new drugs / first PMA | 440 / 290 / 31 / 12 | 65 / 47 / 20 / 9 | | few; new drugs rest on 102 stocks in 12 years |

**Results of cycle 2** (tests 615-622, buy when many read):

| Test | | Sharpe (t) | 12-17 | 18-23 | 20-23 | turnover | net $1M, best |
|---|---|---|---|---|---|---|---|
| 615 | mean of 7 days | 1.56 (5.2) | 1.44 | 1.69 | 2.07 | 34% | 0.86 (half-life 60) |
| 616 | without volume, news, size of moves | 1.63 (5.4) | 1.64 | 1.67 | 2.23 | 35% | 0.85 |
| 617 | control: dollar volume | -0.42 | -0.53 | -0.38 | -0.73 | 33% | |
| 618 | Monday to Friday only | 1.47 (5.0) | 1.29 | 1.64 | 1.99 | 37% | 0.82 |
| 619 | weekend only | 1.15 (3.8) | 0.94 | 1.33 | 1.75 | 24% | 0.71 |
| 620 | quiet weeks only (6 to 50 sessions after a release) | 0.96 (3.4) | 0.91 | 1.02 | 1.35 | 38% | 0.68 |
| 622 | 28 days against the 182 before | 1.19 (4.1) | 0.92 | 1.41 | 1.61 | 10% | 0.78 |

- **Not volume, not news, not large moves** (616, 617): readers say something of their own. 1.58 after momentum and reversal, 1.57 after styles.
- **Readers at work and at home say about the same** (two days of weekend are as good per day as five of work). My favourite reason, professionals, is not supported.
- **Not only around releases**: the quiet weeks alone have 0.96.
- **Own event table** (`c2_why.py`, 9 ranks x 5 windows and splits, about 130 cells): monotone from rank 0.2 up, the gain goes on for months and is not given back (top tenth against the middle: +5 bp in days 1-5, +15 in 21-63, +25 in 63-126). Private investors buy *before and during* the crowd (their net share is highest 5 to 10 days before the count), not after. So it is not a push that comes back: W1's reason is dead on both counts.

**Dropped** (first looks): new drugs, new uses, generics, devices, recalls, trials, contracts of the defense department, trades in Congress: 20 kinds at both auctions, about 170 cells of own event tables, largest t in the expected direction 3.0 (phase 3 trials posted, days 21-63; without the ten best names nothing). As many cells give that by luck. The reaction to approvals (-114 bp in the session of the news, the larger since 2018) is over when one can trade. Money of the state #661-664: 0.27, 0.11, 0.27, level -0.06; lobbying #665: 0.05. The lists are too slow (90 days for defense) or already in the price.

