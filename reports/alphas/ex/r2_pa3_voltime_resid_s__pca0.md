# r2_pa3_voltime_resid_s__pca0

Control: the same frozen-PCA OU s-score on plain returns (no volume weighting).

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.36** |
| Sharpe, gross, unsmoothed | 1.22 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.11 / 0.92 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.41 / 1.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 57% / 11% / 11% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.49 |
| IC t-stat (Newey-West, 10 lags) | 1.30 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.90 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.19 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.00 |
| Sharpe, net, traded one session later | 0.38 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | 0.68% |
| daily turnover | 7.8% |
| cost-model cost a year | 2.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / 1.12% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.36 | 1.33 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.22 | 1.23 |
| residual Sharpe after momentum and reversal | 1.11 | 1.17 |
| Sharpe, gross, returns clipped at ±30% | 1.41 | 1.40 |
| rank IC x 100 | 0.11 | 0.12 |
| IC t-stat | 1.30 | 1.35 |
| P&L t-stat, gross, unsmoothed | 2.90 | 2.90 |
| Sharpe, gross, best-net half-life | 1.19 | 1.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 | 0.49 |
| best-net half-life | 20 | 20 |
| style R² | 0.25 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.36 | **1.11** | -0.00 | 0.24 | 0.30 |
| unsmoothed (h0) | 1.22 | 0.92 | 0.01 | 0.30 | 0.40 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.31 | 0.00 | -0.08 | 0.05 | 0.19 | -0.10 | -0.36 | 0.01 | -0.22 | 0.10 | 0.17 | 0.13 | 0.12 | -0.05 | 0.25 | -0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.26 | 1.22 | -2.22% | 4.12% | 32.7% |
| 2 | 0.00 | 1.36 | 0.00% | 1.93% | 15.3% |
| 5 | 0.27 | 1.33 | 0.41% | 1.39% | 11.0% |
| 10 | 0.37 | 1.28 | 0.57% | 1.15% | 9.1% |
| 20 | 0.42 | 1.19 | 0.68% | 0.99% | 7.8% |
| 40 | 0.41 | 1.05 | 0.72% | 0.86% | 6.8% |
| 60 | 0.40 | 0.97 | 0.73% | 0.80% | 6.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.13 | 0.14 | 0.14 | 0.14 | 0.13 | 0.10 | 0.10 | 0.07 | 0.09 | 0.10 | 0.08 | 0.06 | 0.02 | 0.02 | 0.03 | 0.04 | -0.00 | -0.01 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 2.41 | 0.29 | 2.56 | -1.76 | 2.62 | 1.63 |
| 2013 | 0.22 | 0.89 | -1.44 | 1.16 | -3.48 | 0.18 | -1.11 |
| 2014 | 0.21 | 0.60 | -1.20 | 0.63 | -2.73 | -0.86 | -1.74 |
| 2015 | 0.06 | 1.03 | -0.85 | 1.33 | -2.44 | -1.18 | -2.11 |
| 2016 | 0.02 | 0.84 | -0.79 | 0.49 | -2.81 | 1.53 | 0.60 |
| 2017 | 0.33 | 1.55 | -0.50 | 1.16 | -3.03 | 3.01 | 1.90 |
| 2018 | 0.27 | 2.03 | 0.32 | 2.83 | -0.54 | 0.33 | -0.58 |
| 2019 | -0.46 | -0.24 | -2.09 | -0.72 | -4.46 | 1.50 | 0.56 |
| 2020 | 0.16 | 2.09 | 1.43 | 1.93 | 0.80 | 1.97 | 1.57 |
| 2021 | 0.07 | 2.32 | 1.16 | 1.52 | -0.68 | 2.54 | 1.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.36

- Top 1% of name-days: 57% of the gross P&L (11% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 1.41 (return a year 2.20% against 2.18%).
- Against the market: long side 1.09% a year (Sharpe 1.29), short side 1.09% (Sharpe 1.25; positive = its names lagged the market); long share 50%. Raw: long 8.97%, short -6.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.65% | 0.77 | 0.34 |
| mid | 34% | 0.75% | 0.94 | 0.33 |
| high | 36% | 0.78% | 1.02 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.042% | 1.9% | 2051 |
| ICPT@2012-10-11 | ICPT | -0.035% | -1.6% | 2013 |
| TGI@2004-01-02 | TGI | 0.034% | 1.6% | 2516 |
| SPWRA@2008-09-30 | SPWR | 0.031% | 1.4% | 2331 |
| HRTX@2014-01-23 | HRTX | 0.030% | 1.4% | 1616 |
| NVAX@2004-01-02 | NVAX | 0.027% | 1.2% | 969 |
| SMTC@2004-01-02 | SMTC | 0.026% | 1.2% | 2483 |
| LL@2007-11-09 | LL | 0.026% | 1.2% | 2067 |
| SPLK@2012-04-19 | SPLK | 0.024% | 1.1% | 2184 |
| TLRY@2018-07-19 | TLRY | 0.024% | 1.1% | 588 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00092 | 281.1% | -0.2579% | -1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00095 | 193.5% | -0.1839% | -0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00100 | 130.4% | 0.1302% | 0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00074 | 171.6% | 0.1273% | 0.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00107 | 112.2% | -0.1202% | -0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00091 | 119.6% | 0.1087% | 0.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00061 | 170.8% | 0.1045% | 0.5% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00100 | 95.9% | 0.0963% | 0.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00068 | 140.1% | 0.0953% | 0.4% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00095 | 92.6% | -0.0879% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.22

- Top 1% of name-days: 65% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.29 (return a year 2.20% against 2.15%).
- Against the market: long side 1.14% a year (Sharpe 1.23), short side 1.02% (Sharpe 1.09; positive = its names lagged the market); long share 53%. Raw: long 9.02%, short -6.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.70% | 0.80 | 0.34 |
| mid | 30% | 0.64% | 0.77 | 0.33 |
| high | 37% | 0.81% | 0.98 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.042% | 2.0% | 2037 |
| NVAX@2004-01-02 | NVAX | 0.034% | 1.6% | 951 |
| SPWRA@2008-09-30 | SPWR | 0.033% | 1.5% | 2325 |
| TGI@2004-01-02 | TGI | 0.032% | 1.5% | 2482 |
| ICPT@2012-10-11 | ICPT | -0.029% | -1.3% | 2000 |
| HRTX@2014-01-23 | HRTX | 0.027% | 1.2% | 1611 |
| TDSC@2004-01-02 | DDD | -0.027% | -1.2% | 2392 |
| TEX@2004-01-02 | TEX | 0.027% | 1.2% | 2485 |
| SMTC@2004-01-02 | SMTC | 0.026% | 1.2% | 2434 |
| TK@2004-01-02 | TK | -0.026% | -1.2% | 1696 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00089 | 281.1% | -0.2500% | -1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00078 | 193.5% | -0.1511% | -0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00084 | 170.8% | 0.1433% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00108 | 130.4% | 0.1410% | 0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00096 | 145.0% | 0.1392% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00104 | 119.6% | 0.1243% | 0.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00094 | 112.2% | -0.1060% | -0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00059 | 171.6% | 0.1013% | 0.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00079 | 121.7% | 0.0965% | 0.4% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00092 | 103.9% | 0.0953% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.03 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **10,544**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
