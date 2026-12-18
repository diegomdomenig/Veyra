# r2_pa5_two_level_resid__1530

PA5 with the sums over the last 4 full sessions plus the partial day t to 15:30 (residual of the 15:30 return on the same loadings).

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.25** |
| Sharpe, gross, unsmoothed | 1.22 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.14 / 0.97 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.31 / 1.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 81% / 12% / 4% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 1.67 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 1.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.08 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.00 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.72 |
| annual return, net of 5 bps | 0.51% |
| daily turnover | 13.3% |
| cost-model cost a year | 3.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.45% / 0.98% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.25 | 1.05 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 1.22 | 1.05 |
| residual Sharpe after momentum and reversal | 1.14 | 0.86 |
| Sharpe, gross, returns clipped at ±30% | 1.31 | 1.11 |
| rank IC x 100 | 0.18 | 0.17 |
| IC t-stat | 1.67 | 1.47 |
| P&L t-stat, gross, unsmoothed | 3.08 | 2.73 |
| Sharpe, gross, best-net half-life | 1.00 | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.22 |
| best-net half-life | 20 | 20 |
| style R² | 0.60 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.25 | **1.14** | -0.09 | 0.48 | 0.59 |
| unsmoothed (h0) | 1.22 | 0.97 | -0.00 | 0.49 | 0.60 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.36 | -0.01 | -0.10 | 0.06 | 0.24 | -0.42 | -0.54 | -0.09 | -0.30 | 0.19 | 0.29 | 0.19 | 0.20 | -0.06 | 0.60 | -0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.11 | 1.22 | -4.95% | 7.56% | 60.0% |
| 2 | -0.67 | 1.18 | -1.61% | 4.20% | 33.4% |
| 5 | -0.10 | 1.25 | -0.25% | 3.01% | 23.9% |
| 10 | 0.18 | 1.23 | 0.43% | 2.27% | 18.0% |
| 20 | 0.21 | 1.00 | 0.51% | 1.67% | 13.3% |
| 40 | 0.13 | 0.73 | 0.33% | 1.26% | 10.0% |
| 60 | 0.09 | 0.60 | 0.23% | 1.08% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | -0.12 | -0.10 | -0.06 | -0.03 | -0.06 | -0.07 | 0.01 | 0.03 | 0.06 | 0.09 | 0.10 | 0.08 | 0.05 | 0.02 | -0.04 | -0.03 | -0.13 | -0.22 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.42 | 2.59 | 0.24 | 2.49 | -3.74 | 3.02 | 1.96 |
| 2013 | 0.17 | 0.93 | -1.84 | 1.03 | -6.76 | 0.13 | -1.11 |
| 2014 | 0.38 | 1.70 | -0.57 | 1.32 | -4.31 | 1.30 | -0.03 |
| 2015 | 0.26 | 0.31 | -1.77 | 1.64 | -4.01 | -0.78 | -1.73 |
| 2016 | -0.15 | 1.81 | -0.25 | 0.88 | -4.36 | 2.56 | 1.54 |
| 2017 | 0.47 | 0.99 | -1.75 | 1.89 | -5.06 | 0.53 | -0.77 |
| 2018 | 0.12 | 0.52 | -1.71 | 1.86 | -3.78 | -0.79 | -1.81 |
| 2019 | -0.24 | 0.52 | -1.59 | -0.52 | -6.12 | 1.22 | 0.21 |
| 2020 | 0.39 | 2.00 | 1.44 | 1.90 | 0.52 | 1.73 | 1.36 |
| 2021 | -0.01 | 1.97 | 0.70 | 1.49 | -1.44 | 1.08 | 0.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.25

- Top 1% of name-days: 81% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.31 (return a year 3.03% against 3.01%).
- Against the market: long side 1.68% a year (Sharpe 1.23), short side 1.33% (Sharpe 1.12; positive = its names lagged the market); long share 56%. Raw: long 9.55%, short -6.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.73% | 0.74 | 0.32 |
| mid | 40% | 1.20% | 1.16 | 0.34 |
| high | 36% | 1.08% | 1.05 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BTE@2006-03-27 | BTE | -0.033% | -1.1% | 943 |
| GLNG@2004-01-02 | GLNG | 0.031% | 1.0% | 2502 |
| INSM@2004-01-02 | INSM | 0.030% | 1.0% | 1932 |
| MGNX@2013-10-10 | MGNX | 0.028% | 0.9% | 1409 |
| UAUA@2006-02-02 | UAL | 0.027% | 0.9% | 2517 |
| NSI@2004-05-11 | NTRI | -0.026% | -0.9% | 1754 |
| PCR@2004-01-02 | TPC | 0.026% | 0.8% | 2517 |
| GCO@2004-01-02 | GCO | 0.025% | 0.8% | 2472 |
| WWE@2004-01-02 | WWE | -0.025% | -0.8% | 2330 |
| VECO@2004-01-02 | VECO | 0.025% | 0.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00114 | 170.8% | 0.1941% | 0.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00169 | 112.4% | -0.1904% | -0.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00127 | 124.5% | 0.1585% | 0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00151 | 95.1% | -0.1435% | -0.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00116 | 121.7% | 0.1412% | 0.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00091 | 146.0% | 0.1336% | 0.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00085 | 151.2% | -0.1281% | -0.4% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00167 | 74.6% | 0.1245% | 0.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00063 | 193.5% | -0.1216% | -0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00089 | 130.4% | 0.1158% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.22

- Top 1% of name-days: 48% of the gross P&L (11% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 1.27 (return a year 2.85% against 2.86%).
- Against the market: long side 1.45% a year (Sharpe 1.11), short side 1.42% (Sharpe 1.18; positive = its names lagged the market); long share 51%. Raw: long 9.33%, short -6.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 1.34% | 1.33 | 0.32 |
| mid | 29% | 0.82% | 0.79 | 0.34 |
| high | 24% | 0.70% | 0.75 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GLNG@2004-01-02 | GLNG | 0.037% | 1.3% | 2492 |
| CWEI@2004-01-02 |  | -0.032% | -1.1% | 1336 |
| ASPS@2009-08-10 | ASPS | -0.031% | -1.1% | 2063 |
| GCA@2005-09-23 | EVRI | 0.027% | 1.0% | 841 |
| KOP@2006-02-01 | KOP | 0.027% | 0.9% | 2501 |
| BTE@2006-03-27 | BTE | -0.026% | -0.9% | 943 |
| GIII@2004-01-02 | GIII | 0.026% | 0.9% | 2446 |
| LRN@2007-12-13 | LRN | -0.026% | -0.9% | 2427 |
| IGT@2004-01-02 | IGT | 0.026% | 0.9% | 2517 |
| CD@2004-01-02 | CAR | -0.026% | -0.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00106 | 168.1% | 0.1790% | 0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00073 | 193.5% | 0.1415% | 0.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00077 | 170.8% | 0.1311% | 0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00127 | 95.1% | -0.1210% | -0.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00097 | 121.7% | 0.1185% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00098 | 119.6% | 0.1175% | 0.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00039 | 295.4% | 0.1155% | 0.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00107 | 99.8% | 0.1064% | 0.4% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00111 | 89.7% | -0.1000% | -0.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00065 | 151.2% | -0.0988% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.10 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **6,008**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
