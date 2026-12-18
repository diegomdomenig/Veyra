# r2_pa25_cluster_rel_rev__c3m4

PA25 (a) with clusters cut to n / 3, only groups of 4 or more kept (at least 3 others).

Family PX-A, catalogue idea PA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.47** |
| Sharpe, gross, unsmoothed | 1.41 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.28 / 1.19 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.51 / 1.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 72% / 11% / 3% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.45 |
| IC t-stat (Newey-West, 10 lags) | 1.22 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 1.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.57 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.04 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -1.34 |
| annual return, net of 5 bps | 0.27% |
| daily turnover | 11.8% |
| cost-model cost a year | 3.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.85% / 1.18% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 28% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.47 | 1.15 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 1.41 | 1.08 |
| residual Sharpe after momentum and reversal | 1.28 | 0.99 |
| Sharpe, gross, returns clipped at ±30% | 1.51 | 1.16 |
| rank IC x 100 | 0.13 | 0.10 |
| IC t-stat | 1.22 | 0.90 |
| P&L t-stat, gross, unsmoothed | 3.57 | 3.10 |
| Sharpe, gross, best-net half-life | 1.32 | 1.15 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.12 |
| best-net half-life | 10 | 5 |
| style R² | 0.23 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.47 | **1.28** | -0.03 | 0.28 | 0.31 |
| unsmoothed (h0) | 1.41 | 1.19 | -0.01 | 0.30 | 0.34 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.23 | 0.05 | -0.06 | 0.02 | 0.21 | -0.19 | -0.33 | -0.02 | -0.22 | 0.11 | 0.21 | 0.10 | 0.12 | 0.02 | 0.23 | -0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.51 | 1.41 | -2.96% | 5.48% | 43.5% |
| 2 | -0.04 | 1.47 | -0.08% | 2.63% | 20.9% |
| 5 | 0.18 | 1.47 | 0.29% | 1.90% | 15.1% |
| 10 | 0.18 | 1.32 | 0.27% | 1.49% | 11.8% |
| 20 | -0.03 | 0.84 | -0.05% | 1.04% | 8.3% |
| 40 | 0.12 | 0.78 | 0.19% | 0.73% | 5.8% |
| 60 | 0.02 | 0.58 | 0.03% | 0.60% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.10 | 0.11 | 0.09 | 0.08 | 0.14 | 0.12 | 0.15 | 0.13 | 0.11 | 0.05 | -0.02 | -0.01 | -0.01 | -0.02 | 0.00 | 0.00 | -0.10 | -0.17 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 1.15 | -0.87 | 2.17 | -1.84 | 1.68 | 0.38 |
| 2013 | -0.08 | 0.00 | -2.50 | -0.13 | -4.70 | 0.02 | -1.54 |
| 2014 | 0.06 | 0.14 | -1.81 | -0.40 | -4.25 | -0.24 | -1.53 |
| 2015 | 0.30 | 1.99 | -0.01 | 1.68 | -2.01 | 0.90 | -0.37 |
| 2016 | 0.25 | 0.90 | -0.96 | 0.65 | -2.77 | 1.73 | 0.48 |
| 2017 | 0.23 | 2.66 | 0.49 | 2.34 | -1.35 | 2.33 | 0.86 |
| 2018 | -0.37 | -0.12 | -2.09 | -0.04 | -3.72 | -0.61 | -1.90 |
| 2019 | 0.19 | 2.03 | 0.17 | 2.12 | -1.39 | 1.59 | 0.34 |
| 2020 | 0.58 | 2.93 | 2.20 | 2.97 | 1.45 | 3.07 | 2.40 |
| 2021 | -0.08 | 1.96 | 0.54 | 1.46 | -1.11 | 1.54 | 0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.47

- Top 1% of name-days: 72% of the gross P&L (11% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.51 (return a year 2.75% against 2.80%).
- Against the market: long side 1.08% a year (Sharpe 0.63), short side 1.73% (Sharpe 1.01; positive = its names lagged the market); long share 38%. Raw: long 8.95%, short -6.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.39% | 0.42 | 0.23 |
| mid | 47% | 1.32% | 1.20 | 0.32 |
| high | 39% | 1.09% | 1.04 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.077% | -2.8% | 886 |
| LCC@2005-09-27 | AAL | 0.074% | 2.6% | 1848 |
| SEDG@2015-03-26 | SEDG | 0.071% | 2.5% | 1156 |
| HA@2004-01-02 | HA | -0.066% | -2.4% | 1257 |
| CXO@2007-08-03 |  | 0.056% | 2.0% | 1612 |
| STRA@2004-01-02 | STRA | 0.055% | 2.0% | 1765 |
| TDSC@2004-01-02 | DDD | -0.054% | -1.9% | 748 |
| CLB@2004-01-02 | CLB | -0.053% | -1.9% | 760 |
| PATK@2004-01-02 | PATK | 0.045% | 1.6% | 920 |
| UAUA@2006-02-02 | UAL | 0.045% | 1.6% | 2059 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | 0.00364 | 124.5% | 0.4531% | 1.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00327 | 95.2% | -0.3114% | -1.1% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00263 | -89.9% | 0.2362% | 0.8% | yes |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00280 | -81.4% | -0.2276% | -0.8% | yes |
| 2020-03-09 | TRGP@2010-12-07 | TRGP | -0.00422 | -52.9% | 0.2235% | 0.8% |  |
| 2020-03-19 | PFGC@2015-10-01 | PFGC | 0.00364 | 59.1% | 0.2150% | 0.8% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00316 | 64.9% | 0.2053% | 0.7% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | 0.00300 | 61.9% | 0.1856% | 0.7% |  |
| 2015-02-13 | MX@2011-03-11 | MX | -0.00359 | -49.9% | 0.1794% | 0.6% |  |
| 2020-03-16 | DSW@2005-06-29 | DBI | -0.00449 | -39.9% | 0.1790% | 0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.41

- Top 1% of name-days: 73% of the gross P&L (11% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 1.39 (return a year 2.70% against 2.77%).
- Against the market: long side 0.91% a year (Sharpe 0.51), short side 1.86% (Sharpe 1.02; positive = its names lagged the market); long share 33%. Raw: long 8.79%, short -6.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.32% | 0.32 | 0.23 |
| mid | 39% | 1.09% | 0.94 | 0.32 |
| high | 49% | 1.36% | 1.16 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UAUA@2006-02-02 | UAL | 0.078% | 2.8% | 1860 |
| SEDG@2015-03-26 | SEDG | 0.077% | 2.8% | 1066 |
| PHM@2004-01-02 | PHM | 0.064% | 2.3% | 1686 |
| CXO@2007-08-03 |  | 0.062% | 2.3% | 1463 |
| DATA@2013-05-17 |  | 0.056% | 2.0% | 605 |
| HA@2004-01-02 | HA | -0.048% | -1.7% | 1083 |
| CLB@2004-01-02 | CLB | -0.047% | -1.7% | 642 |
| LCC@2005-09-27 | AAL | 0.047% | 1.7% | 1651 |
| STRA@2004-01-02 | STRA | 0.046% | 1.7% | 1589 |
| CSIQ@2006-11-09 | CSIQ | -0.045% | -1.6% | 1498 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | TRGP@2010-12-07 | TRGP | -0.00523 | -52.9% | 0.2769% | 1.0% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00302 | -89.9% | 0.2713% | 1.0% | yes |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00330 | -81.4% | -0.2685% | -1.0% | yes |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00349 | 64.9% | 0.2261% | 0.8% |  |
| 2020-03-16 | DSW@2005-06-29 | DBI | -0.00536 | -39.9% | 0.2139% | 0.8% |  |
| 2020-03-19 | AMBC@2013-05-01 | AMBC | 0.00609 | 34.8% | 0.2120% | 0.8% |  |
| 2014-11-07 | ECOM@2013-05-23 | ECOM | 0.00403 | 46.3% | 0.1866% | 0.7% |  |
| 2020-03-18 | AMBC@2013-05-01 | AMBC | 0.00527 | -35.1% | -0.1851% | -0.7% |  |
| 2020-03-18 | SUM@2015-03-12 | SUM | -0.00530 | -34.4% | 0.1822% | 0.7% |  |
| 2015-02-13 | MX@2011-03-11 | MX | -0.00361 | -49.9% | 0.1805% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | 0.21 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **51,200**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
