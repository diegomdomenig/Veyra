# r2_pa25_cluster_rel_rev__c4_hl5

__c4 with the half-life capped at 5 sessions.

Family PX-A, catalogue idea PA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.61** |
| Sharpe, gross, unsmoothed | 1.50 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.45 / 1.27 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.63 / 1.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 70% / 12% / 11% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 0.79 |
| IC t-stat (Newey-West, 10 lags) | 2.38 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 2.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.10 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.07 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -2.11 |
| annual return, net of 5 bps | 0.47% |
| daily turnover | 14.9% |
| cost-model cost a year | 5.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.26% / 1.35% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 16% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.61 | 1.29 |
| best-gross half-life | 5 | 10 |
| Sharpe, gross, unsmoothed | 1.50 | 1.29 |
| residual Sharpe after momentum and reversal | 1.45 | 1.15 |
| Sharpe, gross, returns clipped at ±30% | 1.63 | 1.26 |
| rank IC x 100 | 0.29 | 0.27 |
| IC t-stat | 2.38 | 2.09 |
| P&L t-stat, gross, unsmoothed | 4.10 | 3.72 |
| Sharpe, gross, best-net half-life | 1.58 | 1.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.22 |
| best-net half-life | 10 | 10 |
| style R² | 0.15 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.61 | **1.45** | -0.03 | 0.20 | 0.15 |
| unsmoothed (h0) | 1.50 | 1.27 | 0.02 | 0.31 | 0.24 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.20 | 0.06 | -0.04 | 0.01 | 0.21 | -0.11 | -0.23 | -0.02 | -0.20 | 0.08 | 0.16 | 0.08 | 0.07 | 0.02 | 0.15 | 0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.99 | 1.50 | -4.81% | 8.20% | 65.1% |
| 2 | -0.46 | 1.43 | -1.01% | 3.86% | 30.7% |
| 5 | 0.07 | 1.61 | 0.14% | 2.66% | 21.1% |
| 10 | 0.28 | 1.58 | 0.47% | 1.88% | 14.9% |
| 20 | 0.02 | 1.01 | 0.03% | 1.22% | 9.7% |
| 40 | -0.06 | 0.62 | -0.09% | 0.75% | 6.0% |
| 60 | -0.01 | 0.55 | -0.01% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.28 | 0.27 | 0.20 | 0.13 | 0.14 | 0.17 | 0.07 | 0.20 | 0.28 | 0.18 | 0.06 | 0.06 | 0.03 | 0.04 | 0.10 | 0.03 | -0.08 | 0.04 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 1.26 | -0.47 | 1.32 | -3.15 | 1.61 | 0.21 |
| 2013 | 0.15 | 0.73 | -1.38 | 0.86 | -3.57 | 1.28 | -0.53 |
| 2014 | 0.40 | 0.34 | -1.32 | 0.88 | -3.89 | 0.39 | -0.93 |
| 2015 | -0.13 | 0.83 | -0.76 | 0.29 | -3.53 | 0.08 | -1.23 |
| 2016 | 0.47 | 1.13 | -0.63 | 0.42 | -3.30 | 2.25 | 0.90 |
| 2017 | 0.70 | 1.88 | -0.05 | 2.42 | -1.44 | 1.54 | -0.04 |
| 2018 | -0.22 | 0.85 | -1.02 | 0.34 | -3.68 | 0.52 | -0.98 |
| 2019 | 0.35 | 2.32 | 0.62 | 1.66 | -2.20 | 1.73 | 0.35 |
| 2020 | 0.81 | 3.49 | 2.59 | 3.42 | 1.25 | 3.18 | 2.33 |
| 2021 | 0.12 | 2.10 | 0.65 | 2.13 | -0.68 | 2.48 | 1.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.61

- Top 1% of name-days: 70% of the gross P&L (12% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 1.63 (return a year 3.02% against 3.05%).
- Against the market: long side 1.46% a year (Sharpe 1.03), short side 1.59% (Sharpe 1.11; positive = its names lagged the market); long share 48%. Raw: long 9.33%, short -6.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.83% | 0.70 | 0.30 |
| mid | 39% | 1.19% | 1.01 | 0.33 |
| high | 34% | 1.02% | 0.99 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OMER@2009-10-08 | OMER | 0.081% | 2.7% | 243 |
| LCC@2005-09-27 | AAL | 0.053% | 1.7% | 707 |
| USNA@2004-01-02 | USNA | 0.050% | 1.6% | 695 |
| HTZ@2006-11-16 | HTZ | 0.050% | 1.6% | 523 |
| CDIS@2004-01-02 | HLX | 0.049% | 1.6% | 461 |
| SPTN@2004-01-02 | SPTN | -0.047% | -1.5% | 916 |
| MCFT@2015-07-17 | MCFT | 0.047% | 1.5% | 324 |
| MUR@2004-01-02 | MUR | 0.045% | 1.5% | 806 |
| Z@2011-07-20 | Z | -0.044% | -1.5% | 664 |
| DATA@2013-05-17 | DATA | 0.044% | 1.5% | 643 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00385 | 92.5% | 0.3565% | 1.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00372 | 95.2% | -0.3539% | -1.2% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00385 | -81.4% | -0.3133% | -1.0% | yes |
| 2020-03-10 | CY@2004-01-02 | CY | 0.00553 | 48.9% | 0.2702% | 0.9% |  |
| 2015-09-17 | AERI@2013-10-25 | AERI | 0.00381 | 67.1% | 0.2560% | 0.8% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00283 | 86.9% | -0.2463% | -0.8% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | 0.00385 | 61.9% | 0.2384% | 0.8% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00313 | -75.5% | 0.2363% | 0.8% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.00285 | 79.9% | -0.2276% | -0.7% |  |
| 2014-12-19 | IMGN@2004-01-02 | IMGN | -0.00503 | -43.7% | 0.2199% | 0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.50

- Top 1% of name-days: 58% of the gross P&L (11% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 1.55 (return a year 3.66% against 3.64%).
- Against the market: long side 1.50% a year (Sharpe 0.84), short side 2.14% (Sharpe 1.13; positive = its names lagged the market); long share 41%. Raw: long 9.38%, short -5.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 1.55% | 1.04 | 0.29 |
| mid | 17% | 0.62% | 0.39 | 0.33 |
| high | 40% | 1.47% | 1.09 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PHM@2004-01-02 | PHM | 0.096% | 2.6% | 559 |
| GEB@2004-01-02 | INO | -0.092% | -2.5% | 242 |
| DATA@2013-05-17 | DATA | 0.087% | 2.4% | 408 |
| ARMK@2013-12-12 | ARMK | 0.084% | 2.3% | 176 |
| HAQ.U@2005-07-29 | ALT | 0.081% | 2.2% | 146 |
| HP@2004-01-02 | HP | 0.075% | 2.1% | 612 |
| PAGS@2018-01-24 | PAGS | 0.070% | 1.9% | 131 |
| WLL@2004-01-02 | WLL | -0.067% | -1.8% | 458 |
| TTD@2016-09-21 | TTD | 0.066% | 1.8% | 93 |
| CFX@2008-05-08 | CFX | 0.063% | 1.7% | 414 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00634 | -81.4% | -0.5161% | -1.4% | yes |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00765 | 64.9% | 0.4960% | 1.4% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00606 | -75.5% | 0.4575% | 1.3% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.00526 | 79.9% | -0.4209% | -1.2% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00387 | 108.0% | -0.4180% | -1.1% |  |
| 2016-02-05 | DATA@2013-05-17 | DATA | -0.00825 | -49.4% | 0.4078% | 1.1% |  |
| 2021-07-23 | VNE@2018-07-02 | VNE | -0.00699 | 56.4% | -0.3942% | -1.1% |  |
| 2020-03-16 | DSW@2005-06-29 | DBI | -0.00875 | -39.9% | 0.3490% | 1.0% |  |
| 2018-12-27 | WATT@2014-03-28 | WATT | 0.00648 | 53.7% | 0.3478% | 1.0% |  |
| 2019-12-26 | SPPI@2004-01-02 | SPPI | 0.00533 | -60.0% | -0.3199% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.33 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **48,694**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
