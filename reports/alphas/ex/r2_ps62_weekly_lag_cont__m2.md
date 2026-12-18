# r2_ps62_weekly_lag_cont__m2

Mean of z at lags 5 and 10.

Family PS, catalogue idea PS62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.11** |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.04 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.09 / 0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -485% / 15% / 95% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.71 |
| IC t-stat (Newey-West, 10 lags) | 2.11 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 2.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.18 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.33 |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -1.07 |
| annual return, net of 5 bps | -1.49% |
| daily turnover | 13.8% |
| cost-model cost a year | 5.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.46% / 0.05% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.11 | 0.03 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.06 | -0.03 |
| residual Sharpe after momentum and reversal | -0.04 | 0.22 |
| Sharpe, gross, returns clipped at ±30% | 0.09 | 0.04 |
| rank IC x 100 | 0.24 | 0.19 |
| IC t-stat | 2.11 | 1.11 |
| P&L t-stat, gross, unsmoothed | 0.18 | -0.09 |
| Sharpe, gross, best-net half-life | 0.11 | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 | -0.30 |
| best-net half-life | 60 | 60 |
| style R² | 0.74 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.11 | **-0.04** | 0.81 | -0.27 | 0.74 |
| unsmoothed (h0) | 0.06 | 0.55 | 0.05 | -0.34 | 0.31 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.19 | -0.28 | 0.06 | 0.08 | -0.04 | -0.16 | 0.75 | 0.19 | 0.30 | 0.31 | -0.32 | -0.38 | -0.28 | -0.29 | 0.21 | 0.74 | -0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.34 | 0.06 | -17.06% | 16.95% | 134.5% |
| 2 | -3.43 | -0.21 | -10.16% | 9.28% | 73.7% |
| 5 | -2.25 | -0.43 | -7.31% | 5.68% | 45.0% |
| 10 | -1.61 | -0.41 | -5.64% | 3.94% | 31.3% |
| 20 | -1.03 | -0.24 | -3.96% | 2.80% | 22.2% |
| 40 | -0.55 | -0.01 | -2.35% | 2.05% | 16.2% |
| 60 | -0.33 | 0.11 | -1.49% | 1.74% | 13.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.14 | -0.10 | -0.05 | -0.12 | 0.21 | 0.15 | -0.11 | -0.10 | -0.13 | 0.10 | 0.04 | 0.16 | 0.04 | -0.08 | -0.02 | 0.00 | 0.30 | 0.08 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.00 | -1.16 | -1.80 | 2.59 | -10.41 | -1.16 | -1.80 |
| 2013 | 0.07 | 0.93 | 0.20 | 0.17 | -14.91 | 0.93 | 0.20 |
| 2014 | 0.38 | 0.76 | 0.18 | 0.88 | -9.40 | 0.76 | 0.18 |
| 2015 | 0.24 | 1.55 | 1.18 | 0.18 | -7.45 | 1.55 | 1.18 |
| 2016 | 0.53 | -1.68 | -2.31 | 1.73 | -6.65 | -1.68 | -2.31 |
| 2017 | -0.11 | 0.14 | -0.47 | 0.26 | -9.93 | 0.14 | -0.47 |
| 2018 | 0.14 | 1.14 | 0.62 | 0.18 | -9.80 | 1.14 | 0.62 |
| 2019 | 0.18 | -1.16 | -1.68 | -0.04 | -9.73 | -1.16 | -1.68 |
| 2020 | -0.11 | 0.17 | -0.07 | -1.53 | -5.39 | 0.17 | -0.07 |
| 2021 | 0.11 | 0.04 | -0.37 | -0.45 | -6.01 | 0.04 | -0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.11

- Top 1% of name-days: -485% of the gross P&L (15% of the absolute contributions); top 10 names: 95%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.40% against 0.51%).
- Against the market: long side 0.46% a year (Sharpe 0.19), short side 0.05% (Sharpe 0.02; positive = its names lagged the market); long share 91%. Raw: long 8.32%, short -7.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -44% | -0.22% | -0.16 | 0.33 |
| mid | 135% | 0.68% | 0.37 | 0.34 |
| high | 9% | 0.04% | 0.02 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.123% | 24.3% | 2014 |
| MARA@2014-07-28 | MARA | 0.067% | 13.2% | 251 |
| ENPH@2012-03-30 | ENPH | 0.054% | 10.6% | 989 |
| ALLK@2018-07-19 | ALLK | 0.052% | 10.3% | 610 |
| TNDM@2013-11-14 | TNDM | 0.048% | 9.5% | 903 |
| DVAX@2004-02-19 | DVAX | 0.046% | 9.2% | 1029 |
| SDRL@2010-04-15 | SDRL | 0.044% | 8.8% | 1151 |
| APPY@2007-08-28 | RIOT | 0.043% | 8.6% | 439 |
| SHOP@2015-05-21 | SHOP | 0.043% | 8.5% | 1407 |
| IFRX@2017-11-08 | IFRX | -0.041% | -8.0% | 20 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00377 | 281.1% | 1.0597% | 21.0% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00475 | -91.8% | -0.4356% | -8.6% | yes |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00389 | 110.5% | 0.4295% | 8.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00272 | 109.7% | -0.2980% | -5.9% |  |
| 2021-01-06 | MARA@2014-07-28 | MARA | 0.01082 | 24.8% | 0.2683% | 5.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00187 | 140.1% | 0.2623% | 5.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00139 | 171.6% | -0.2390% | -4.7% |  |
| 2012-05-04 | BODY@2010-10-15 | BODY | 0.00481 | -48.6% | -0.2333% | -4.6% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00367 | 61.6% | 0.2261% | 4.5% |  |
| 2021-01-07 | MARA@2014-07-28 | MARA | 0.00704 | 31.8% | 0.2241% | 4.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.06

- Top 1% of name-days: -309% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.08% against 0.14%).
- Against the market: long side 0.13% a year (Sharpe 0.11), short side 0.02% (Sharpe 0.02; positive = its names lagged the market); long share 85%. Raw: long 8.00%, short -7.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 359% | 0.52% | 0.49 | 0.34 |
| mid | -117% | -0.17% | -0.16 | 0.34 |
| high | -142% | -0.20% | -0.19 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.042% | 29.1% | 1595 |
| SNCR@2006-06-15 | SNCR | 0.035% | 24.3% | 1610 |
| GES@2004-01-02 | GES | -0.033% | -23.2% | 2517 |
| SIG@2004-11-16 | SIG | -0.032% | -21.9% | 2517 |
| TGI@2004-01-02 | TGI | -0.031% | -21.4% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.029% | 20.2% | 2014 |
| CLW@2008-12-17 | CLW | -0.026% | -18.2% | 2517 |
| WKHS@2016-01-07 | WKHS | 0.026% | 18.1% | 379 |
| REGI@2012-01-19 | REGI | 0.026% | 17.9% | 2098 |
| MGNX@2013-10-10 | MGNX | -0.025% | -17.4% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00081 | 281.1% | 0.2281% | 15.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00094 | 230.9% | -0.2168% | -15.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00111 | 193.5% | 0.2145% | 14.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00087 | 170.8% | 0.1493% | 10.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00080 | 172.2% | 0.1375% | 9.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00096 | 130.0% | -0.1254% | -8.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00089 | 134.8% | -0.1198% | -8.3% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00134 | -84.5% | -0.1135% | -7.9% | yes |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00100 | 112.4% | 0.1123% | 7.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00056 | 199.7% | -0.1109% | -7.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.47 | 0.24 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **71,899**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
