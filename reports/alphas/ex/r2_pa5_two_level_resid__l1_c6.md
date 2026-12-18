# r2_pa5_two_level_resid__l1_c6

PA5 with lambda 1 and clusters of about 6 names.

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.28** |
| Sharpe, gross, unsmoothed | 1.21 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.11 / 0.97 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.30 / 1.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 89% / 12% / 1% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.34 |
| IC t-stat (Newey-West, 10 lags) | -0.87 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.87 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.81 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.55 |
| Sharpe, net, traded one session later | -0.39 |
| Sharpe, net of the cost model ($100M) | -1.16 |
| annual return, net of 5 bps | -0.58% |
| daily turnover | 8.0% |
| cost-model cost a year | 2.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.51% / 0.17% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 82% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.28 | 1.04 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.21 | 1.00 |
| residual Sharpe after momentum and reversal | 1.11 | 0.86 |
| Sharpe, gross, returns clipped at ±30% | 1.30 | 1.06 |
| rank IC x 100 | -0.07 | -0.09 |
| IC t-stat | -0.87 | -1.13 |
| P&L t-stat, gross, unsmoothed | 2.81 | 2.35 |
| Sharpe, gross, best-net half-life | 0.36 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 | -0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.49 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.28 | **1.11** | -0.06 | 0.25 | 0.37 |
| unsmoothed (h0) | 1.21 | 0.97 | -0.03 | 0.27 | 0.43 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.24 | -0.08 | -0.04 | 0.03 | 0.16 | -0.61 | -0.20 | -0.23 | -0.20 | 0.24 | 0.31 | 0.18 | 0.27 | -0.14 | 0.49 | -0.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.82 | 1.21 | -5.86% | 7.46% | 59.2% |
| 2 | -1.55 | 1.28 | -2.45% | 4.22% | 33.5% |
| 5 | -0.84 | 1.23 | -1.34% | 3.07% | 24.3% |
| 10 | -0.48 | 1.10 | -0.79% | 2.36% | 18.7% |
| 20 | -0.34 | 0.75 | -0.58% | 1.61% | 12.7% |
| 40 | -0.43 | 0.40 | -0.77% | 1.23% | 9.8% |
| 60 | -0.31 | 0.36 | -0.58% | 1.01% | 8.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.04 | -0.02 | -0.07 | -0.06 | -0.04 | -0.03 | -0.01 | -0.01 | 0.01 | 0.03 | 0.03 | 0.03 | 0.05 | 0.02 | -0.00 | -0.11 | -0.18 | -0.16 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.42 | 2.25 | -1.79 | 3.11 | -4.35 | 2.64 | 1.88 |
| 2013 | -0.06 | 1.85 | -2.59 | 1.74 | -6.40 | -1.32 | -2.14 |
| 2014 | -0.25 | 0.41 | -3.77 | -0.06 | -7.16 | -0.02 | -0.89 |
| 2015 | 0.08 | 1.02 | -2.68 | 1.77 | -4.87 | -0.73 | -1.42 |
| 2016 | -0.54 | -0.13 | -3.84 | -1.24 | -8.06 | 2.04 | 1.33 |
| 2017 | 0.36 | 1.72 | -2.52 | 2.76 | -4.60 | 0.07 | -0.77 |
| 2018 | -0.09 | -0.07 | -3.93 | 0.30 | -6.25 | -0.88 | -1.63 |
| 2019 | -0.55 | 0.04 | -3.45 | -0.53 | -7.28 | 0.05 | -0.64 |
| 2020 | 0.11 | 2.49 | 1.15 | 2.42 | 0.02 | 1.32 | 0.91 |
| 2021 | -0.15 | 2.43 | -0.33 | 1.42 | -3.39 | -0.40 | -1.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.28

- Top 1% of name-days: 89% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.30 (return a year 1.99% against 2.02%).
- Against the market: long side 1.16% a year (Sharpe 1.09), short side 0.86% (Sharpe 0.90; positive = its names lagged the market); long share 57%. Raw: long 9.03%, short -7.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.55% | 0.69 | 0.31 |
| mid | 40% | 0.80% | 0.96 | 0.33 |
| high | 33% | 0.66% | 0.88 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.050% | 2.5% | 1103 |
| TLRY@2018-07-19 | TLRY | 0.032% | 1.6% | 414 |
| WLT@2004-01-02 | WLT | -0.030% | -1.5% | 627 |
| ARVN@2018-09-27 | ARVN | -0.030% | -1.5% | 202 |
| GCO@2004-01-02 | GCO | 0.029% | 1.4% | 2212 |
| ECPG@2004-01-02 | ECPG | 0.028% | 1.4% | 2174 |
| ITCI@2014-01-31 | ITCI | -0.027% | -1.3% | 736 |
| CWEI@2004-01-02 |  | -0.027% | -1.3% | 1158 |
| ENPH@2012-03-30 | ENPH | -0.026% | -1.3% | 660 |
| UAUA@2006-02-02 | UAL | 0.026% | 1.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00106 | 230.9% | 0.2441% | 1.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00151 | 130.4% | 0.1965% | 1.0% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00197 | 95.1% | -0.1871% | -0.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00157 | 112.4% | -0.1769% | -0.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00111 | 108.0% | -0.1201% | -0.6% |  |
| 2020-12-10 | SGMO@2004-01-02 | SGMO | 0.00207 | 53.0% | 0.1099% | 0.5% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | 0.00146 | -73.9% | -0.1082% | -0.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00090 | 120.1% | -0.1080% | -0.5% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00124 | -84.5% | 0.1051% | 0.5% | yes |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00141 | 74.1% | 0.1045% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.21

- Top 1% of name-days: 75% of the gross P&L (11% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.19 (return a year 1.77% against 1.85%).
- Against the market: long side 1.19% a year (Sharpe 1.15), short side 0.66% (Sharpe 0.69; positive = its names lagged the market); long share 64%. Raw: long 9.07%, short -7.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.80% | 1.03 | 0.31 |
| mid | 23% | 0.42% | 0.50 | 0.33 |
| high | 34% | 0.62% | 0.84 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.050% | 2.7% | 1067 |
| GCO@2004-01-02 | GCO | 0.033% | 1.8% | 2164 |
| GLNG@2004-01-02 | GLNG | 0.033% | 1.8% | 2111 |
| LRN@2007-12-13 | LRN | -0.032% | -1.7% | 2193 |
| CWEI@2004-01-02 |  | -0.031% | -1.7% | 1132 |
| WLT@2004-01-02 | WLT | -0.029% | -1.6% | 627 |
| BZH@2004-01-02 | BZH | 0.029% | 1.6% | 2159 |
| NVAX@2004-01-02 | NVAX | 0.029% | 1.6% | 480 |
| TLRY@2018-07-19 | TLRY | 0.028% | 1.5% | 410 |
| CATM@2007-12-11 |  | 0.026% | 1.4% | 2016 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00124 | 230.9% | 0.2856% | 1.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00123 | 130.4% | 0.1608% | 0.9% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00165 | 95.1% | -0.1565% | -0.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00078 | 168.1% | 0.1316% | 0.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00093 | 121.7% | 0.1134% | 0.6% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00172 | 65.2% | 0.1123% | 0.6% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00132 | 84.2% | 0.1113% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00090 | 119.6% | 0.1081% | 0.6% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00136 | 78.7% | -0.1068% | -0.6% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00122 | -84.5% | 0.1030% | 0.6% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | -0.13 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **12,728**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
