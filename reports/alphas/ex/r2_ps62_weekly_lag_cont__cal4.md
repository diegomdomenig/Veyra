# r2_ps62_weekly_lag_cont__cal4

Mean of z over the four newest full bars on the weekday of session t+1 (by calendar; differs from the main in holiday weeks).

Family PS, catalogue idea PS62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.06** |
| Sharpe, gross, unsmoothed | -0.01 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.29 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.06 / -0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1049% / 14% / 185% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.59 |
| IC t-stat (Newey-West, 10 lags) | 1.86 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 1.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.04 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.29 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.82 |
| annual return, net of 5 bps | -1.31% |
| daily turnover | 10.4% |
| cost-model cost a year | 3.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.35% / -0.10% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.06 | -0.03 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.01 | -0.19 |
| residual Sharpe after momentum and reversal | -0.29 | 0.00 |
| Sharpe, gross, returns clipped at ±30% | 0.06 | -0.01 |
| rank IC x 100 | 0.20 | 0.10 |
| IC t-stat | 1.86 | 0.65 |
| P&L t-stat, gross, unsmoothed | -0.04 | -0.67 |
| Sharpe, gross, best-net half-life | 0.06 | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | -0.29 |
| best-net half-life | 60 | 60 |
| style R² | 0.78 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.06 | **-0.29** | 0.86 | -0.20 | 0.78 |
| unsmoothed (h0) | -0.01 | 0.34 | 0.08 | -0.29 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.25 | 0.08 | 0.07 | -0.04 | -0.14 | 0.79 | 0.14 | 0.31 | 0.30 | -0.34 | -0.37 | -0.29 | -0.28 | 0.22 | 0.78 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.53 | -0.01 | -17.28% | 17.00% | 134.9% |
| 2 | -3.45 | -0.49 | -10.45% | 8.70% | 69.0% |
| 5 | -2.11 | -0.58 | -6.89% | 4.76% | 37.7% |
| 10 | -1.42 | -0.47 | -4.98% | 3.09% | 24.5% |
| 20 | -0.88 | -0.27 | -3.39% | 2.12% | 16.8% |
| 40 | -0.47 | -0.06 | -2.02% | 1.54% | 12.2% |
| 60 | -0.29 | 0.06 | -1.31% | 1.31% | 10.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | -0.01 | 0.02 | -0.03 | -0.13 | 0.17 | -0.09 | 0.05 | 0.04 | -0.27 | 0.11 | -0.01 | 0.19 | 0.19 | 0.01 | 0.10 | 0.02 | 0.30 | 0.29 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.70 | -1.42 | -1.90 | 1.28 | -11.56 | -1.42 | -1.90 |
| 2013 | 0.36 | 0.82 | 0.27 | 1.34 | -13.47 | 0.82 | 0.27 |
| 2014 | 0.29 | 0.71 | 0.26 | 0.79 | -8.36 | 0.71 | 0.26 |
| 2015 | 0.26 | 1.38 | 1.09 | -0.17 | -7.82 | 1.38 | 1.09 |
| 2016 | -0.00 | -1.56 | -2.03 | 0.03 | -8.81 | -1.56 | -2.03 |
| 2017 | 0.28 | 0.16 | -0.30 | 1.07 | -9.22 | 0.16 | -0.30 |
| 2018 | 0.32 | 1.07 | 0.66 | 0.80 | -9.49 | 1.07 | 0.66 |
| 2019 | 0.14 | -1.00 | -1.40 | 0.04 | -9.16 | -1.00 | -1.40 |
| 2020 | -0.23 | 0.01 | -0.18 | -1.52 | -5.43 | 0.01 | -0.18 |
| 2021 | -0.14 | 0.10 | -0.24 | -0.41 | -6.45 | 0.10 | -0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.06

- Top 1% of name-days: -1049% of the gross P&L (14% of the absolute contributions); top 10 names: 185%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.28% against 0.25%).
- Against the market: long side 0.35% a year (Sharpe 0.15), short side -0.10% (Sharpe -0.04; positive = its names lagged the market); long share 140%. Raw: long 8.20%, short -7.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -166% | -0.41% | -0.30 | 0.33 |
| mid | 210% | 0.52% | 0.29 | 0.34 |
| high | 56% | 0.14% | 0.07 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.085% | 34.1% | 2014 |
| TNDM@2013-11-14 | TNDM | 0.054% | 21.7% | 903 |
| ENPH@2012-03-30 | ENPH | 0.045% | 18.2% | 989 |
| SDRL@2010-04-15 | SDRL | 0.043% | 17.3% | 1151 |
| GME@2004-01-02 | GME | 0.041% | 16.5% | 2285 |
| SHOP@2015-05-21 | SHOP | 0.041% | 16.4% | 1407 |
| CCw@2015-06-19 | CC | 0.039% | 15.6% | 1385 |
| NVDA@2004-01-02 | NVDA | 0.038% | 15.4% | 2517 |
| AEGR@2010-10-22 | AEGR | 0.038% | 15.1% | 817 |
| MRTX@2013-07-15 | MRTX | 0.036% | 14.4% | 1112 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00245 | 281.1% | 0.6883% | 27.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00184 | 199.7% | -0.3678% | -14.8% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00246 | 109.7% | -0.2698% | -10.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00190 | 140.1% | -0.2655% | -10.7% |  |
| 2012-05-04 | BODY@2010-10-15 | BODY | 0.00501 | -48.6% | -0.2431% | -9.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00124 | 171.6% | -0.2120% | -8.5% |  |
| 2017-11-09 | OSTK@2004-01-02 | OSTK | 0.00602 | 30.7% | 0.1848% | 7.4% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00295 | 61.6% | 0.1815% | 7.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00173 | 103.9% | 0.1800% | 7.2% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00159 | 110.5% | -0.1752% | -7.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.01

- Top 1% of name-days: 917% of the gross P&L (12% of the absolute contributions); top 10 names: 168%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.10% against -0.03%).
- Against the market: long side 0.04% a year (Sharpe 0.03), short side -0.06% (Sharpe -0.05; positive = its names lagged the market); long share -157%. Raw: long 7.91%, short -7.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 859% | -0.27% | -0.26 | 0.34 |
| mid | -981% | 0.31% | 0.28 | 0.34 |
| high | 221% | -0.07% | -0.07 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGI@2004-01-02 | TGI | -0.032% | 103.2% | 2517 |
| AMC@2013-12-18 | AMC | 0.031% | -100.0% | 1491 |
| MGNX@2013-10-10 | MGNX | -0.031% | 98.2% | 1742 |
| X@2004-01-02 | X | 0.030% | -97.3% | 2517 |
| GME@2004-01-02 | GME | 0.029% | -93.7% | 2285 |
| SGMO@2004-01-02 | SGMO | -0.028% | 88.6% | 1890 |
| CD@2004-01-02 | CAR | -0.027% | 87.3% | 2517 |
| CTMX@2015-10-08 | CTMX | 0.027% | -85.6% | 946 |
| HLF@2004-12-16 | HLF | -0.027% | 85.5% | 2517 |
| KRYS@2017-09-20 | KRYS | -0.026% | 81.9% | 588 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00084 | 281.1% | 0.2372% | -76.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00099 | 230.9% | -0.2292% | 73.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00155 | 134.8% | 0.2094% | -67.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00124 | 121.7% | -0.1510% | 48.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00086 | 172.2% | 0.1473% | -47.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00136 | 103.9% | 0.1412% | -45.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00108 | 130.0% | -0.1399% | 44.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00107 | 130.4% | -0.1390% | 44.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00081 | 151.2% | 0.1230% | -39.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00057 | 193.5% | 0.1108% | -35.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.35 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **71,990**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
