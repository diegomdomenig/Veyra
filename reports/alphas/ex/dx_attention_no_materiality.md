# dx_attention_no_materiality

Attention without materiality: minus (rank of abnormal Benzinga article count + rank of abnormal Wikipedia views over w sessions) x (1 - rank of the highest Jev v1 materiality over w sessions), only after a positive w-session return (0 otherwise) [w=3, rank].

Family D, catalogue idea AT4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.33** |
| Sharpe, gross, unsmoothed | 1.13 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.36 / 0.84 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.34 / 1.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 13% / 4% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 1.97 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 47% |
| event IC (scored names only), mean / t-stat | -0.0010 / -0.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.20 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.85 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | 1.04% |
| daily turnover | 8.3% |
| cost-model cost a year | 3.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.81% / 1.57% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.33 | **1.36** | -0.05 | 0.68 | 0.75 |
| unsmoothed (h0) | 1.13 | 0.84 | -0.02 | 0.47 | 0.43 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.25 | 0.00 | -0.04 | -0.01 | 0.48 | -0.63 | -0.26 | -0.30 | -0.31 | 0.25 | 0.28 | 0.16 | 0.22 | -0.14 | 0.75 | 0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.17 | 1.13 | -8.61% | 11.43% | 90.7% |
| 2 | -0.85 | 1.33 | -2.50% | 6.17% | 49.0% |
| 5 | -0.18 | 1.26 | -0.53% | 4.00% | 31.8% |
| 10 | 0.15 | 1.21 | 0.42% | 2.75% | 21.8% |
| 20 | 0.29 | 1.06 | 0.79% | 1.86% | 14.8% |
| 40 | 0.35 | 0.90 | 0.96% | 1.28% | 10.1% |
| 60 | 0.38 | 0.84 | 1.04% | 1.05% | 8.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.00 | -0.07 | -0.07 | -0.00 | 0.09 | 0.07 | -0.07 | -0.18 | -0.15 | 0.00 | 0.04 | 0.07 | -0.10 | 0.00 | -0.12 | -0.07 | -0.16 | -0.09 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.46 | 3.58 | -0.97 | 3.25 | -5.10 | 2.35 | 1.49 |
| 2013 | 0.05 | 2.88 | -2.24 | 1.68 | -7.64 | 3.57 | 2.76 |
| 2014 | 0.15 | 0.24 | -3.09 | -0.29 | -7.19 | 0.52 | -0.21 |
| 2015 | 0.72 | 2.04 | -1.34 | 2.15 | -5.15 | -0.36 | -0.85 |
| 2016 | 0.54 | 1.16 | -1.96 | 2.46 | -3.67 | 0.37 | -0.19 |
| 2017 | 0.16 | 0.86 | -3.01 | 1.53 | -6.02 | 0.64 | 0.03 |
| 2018 | 0.01 | 1.79 | -1.88 | 1.48 | -5.30 | 0.23 | -0.31 |
| 2019 | 0.09 | 0.41 | -2.86 | 0.66 | -5.65 | 1.24 | 0.71 |
| 2020 | 0.64 | 2.38 | 1.46 | 1.69 | -0.20 | 1.32 | 1.08 |
| 2021 | -0.54 | 0.51 | -1.17 | -0.09 | -3.38 | 0.26 | -0.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.33

- Top 1% of name-days: 61% of the gross P&L (13% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.34 (return a year 3.88% against 3.92%).
- Against the market: long side 1.60% a year (Sharpe 1.26), short side 2.37% (Sharpe 1.21; positive = its names lagged the market); long share 40%. Raw: long 9.34%, short -5.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.92% | 0.64 | 0.37 |
| mid | 43% | 1.68% | 1.24 | 0.34 |
| high | 34% | 1.32% | 1.00 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.036% | -0.9% | 1339 |
| OMI@2004-01-02 | OMI | 0.029% | 0.7% | 2366 |
| CDLX@2018-02-09 | CDLX | 0.028% | 0.7% | 588 |
| ALNY@2004-05-28 | ALNY | 0.028% | 0.7% | 2516 |
| MOH@2004-01-02 | MOH | 0.027% | 0.7% | 2516 |
| HOLI@2008-08-01 | HOLI | 0.026% | 0.7% | 2389 |
| DSW@2005-06-29 | DBI | 0.026% | 0.7% | 2074 |
| VIR@2019-10-11 | VIR | -0.025% | -0.6% | 315 |
| BLI@2004-01-02 | BIG | 0.025% | 0.6% | 2516 |
| ITMN@2004-01-02 |  | 0.025% | 0.6% | 690 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00084 | 295.4% | 0.2483% | 0.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00069 | 281.1% | -0.1942% | -0.5% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | -0.00292 | 61.9% | -0.1809% | -0.5% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00233 | -75.9% | 0.1765% | 0.5% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00308 | 55.7% | -0.1715% | -0.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00095 | 171.6% | 0.1634% | 0.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00069 | 230.9% | -0.1594% | -0.4% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00160 | 96.0% | -0.1539% | -0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00127 | 119.6% | 0.1514% | 0.4% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | -0.00212 | 69.6% | -0.1476% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.13

- Top 1% of name-days: 46% of the gross P&L (13% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 1.17 (return a year 3.11% against 3.07%).
- Against the market: long side 1.23% a year (Sharpe 1.01), short side 1.89% (Sharpe 0.81; positive = its names lagged the market); long share 39%. Raw: long 8.98%, short -5.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 1.32% | 0.96 | 0.37 |
| mid | 28% | 0.85% | 0.67 | 0.34 |
| high | 29% | 0.90% | 0.87 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EXTN@2015-11-04 | EXTN | -0.056% | -1.8% | 777 |
| SSRI@2004-01-02 | SSRM | -0.042% | -1.4% | 2371 |
| VSTO@2015-02-10 | VSTO | -0.038% | -1.3% | 1491 |
| SM@2004-01-02 | SM | -0.038% | -1.2% | 2306 |
| CWEI@2004-01-02 |  | -0.038% | -1.2% | 1339 |
| AAWW@2006-05-31 | AAWW | -0.038% | -1.2% | 2516 |
| ALNY@2004-05-28 | ALNY | 0.035% | 1.1% | 2516 |
| VPRT@2005-09-30 | CMPR | 0.034% | 1.1% | 2516 |
| ASPS@2009-08-10 | ASPS | -0.033% | -1.1% | 2223 |
| OI@2004-01-02 | OI | 0.031% | 1.0% | 2516 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00913 | 55.7% | -0.5086% | -1.7% |  |
| 2020-03-13 | SM@2004-01-02 | SM | -0.00854 | 35.5% | -0.3029% | -1.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00219 | 130.0% | -0.2852% | -0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00121 | 230.9% | -0.2791% | -0.9% |  |
| 2020-03-12 | ALK@2004-01-02 | ALK | -0.01112 | -23.2% | 0.2585% | 0.8% |  |
| 2020-03-12 | UNFI@2004-01-02 | UNFI | -0.01304 | -19.6% | 0.2550% | 0.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00083 | 295.4% | 0.2442% | 0.8% |  |
| 2020-03-17 | VSTO@2015-02-10 | VSTO | -0.00615 | 37.6% | -0.2313% | -0.8% |  |
| 2020-03-12 | BABY@2004-01-02 | NTUS | -0.01308 | -17.3% | 0.2257% | 0.7% |  |
| 2020-03-17 | UNFI@2004-01-02 | UNFI | -0.00633 | 35.5% | -0.2244% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.09 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **65,767**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
