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

