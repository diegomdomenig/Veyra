# r2_pa3_voltime_resid_s__sum5

Minus the last 5 in-window trading-time PCA residuals over sd x sqrt 5 (catalogue variant: 5-session sum, no OU).

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **1.13** |
| Sharpe, gross, unsmoothed | 0.71 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.82 / 0.16 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.18 / 0.69 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 13% / 4% |
| rank IC (1 session ahead), mean | -0.0015 |
| IC information ratio, annualised | -0.63 |
| IC t-stat (Newey-West, 10 lags) | -1.68 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0015 / -1.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.63 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.16 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -1.13 |
| annual return, net of 5 bps | 0.17% |
| daily turnover | 11.7% |
| cost-model cost a year | 4.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.99% / 0.92% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.13 | 0.87 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | 0.71 | 0.58 |
| residual Sharpe after momentum and reversal | 0.82 | 0.66 |
| Sharpe, gross, returns clipped at ±30% | 1.18 | 0.93 |
| rank IC x 100 | -0.15 | -0.14 |
| IC t-stat | -1.68 | -1.50 |
| P&L t-stat, gross, unsmoothed | 1.63 | 1.42 |
| Sharpe, gross, best-net half-life | 0.88 | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | 0.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.31 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 1.13 | **0.82** | 0.00 | 0.35 | 0.41 |
| unsmoothed (h0) | 0.71 | 0.16 | 0.04 | 0.39 | 0.55 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.26 | 0.27 | -0.03 | -0.04 | 0.03 | 0.14 | -0.23 | -0.44 | -0.02 | -0.18 | 0.10 | 0.21 | 0.18 | 0.18 | -0.02 | 0.31 | -0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.35 | 0.71 | -6.61% | 7.77% | 61.7% |
| 2 | -1.25 | 1.00 | -2.48% | 4.23% | 33.5% |
| 5 | -0.56 | 1.09 | -1.12% | 3.05% | 24.2% |
| 10 | -0.16 | 1.13 | -0.33% | 2.37% | 18.8% |
| 20 | 0.03 | 1.08 | 0.05% | 1.91% | 15.2% |
| 40 | 0.07 | 0.96 | 0.15% | 1.61% | 12.7% |
| 60 | 0.08 | 0.88 | 0.17% | 1.47% | 11.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.15 | -0.07 | 0.05 | 0.06 | 0.04 | 0.01 | 0.05 | 0.05 | 0.07 | 0.07 | 0.15 | 0.12 | 0.14 | 0.06 | 0.04 | 0.08 | 0.00 | -0.06 | -0.03 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.20 | 1.05 | -1.04 | 1.19 | -6.40 | 2.12 | 1.18 |
| 2013 | -0.21 | 0.57 | -2.04 | 0.53 | -7.74 | -0.86 | -2.16 |
| 2014 | -0.17 | 0.88 | -0.96 | 0.50 | -5.86 | 0.34 | -0.65 |
| 2015 | 0.04 | 1.75 | -0.29 | 0.80 | -6.09 | -0.83 | -1.79 |
| 2016 | -0.70 | 0.45 | -1.42 | -1.23 | -6.71 | 1.16 | 0.12 |
| 2017 | 0.25 | 2.41 | 0.07 | 2.15 | -5.80 | 3.12 | 1.75 |
| 2018 | 0.29 | 1.47 | -0.44 | 2.66 | -3.68 | -0.20 | -1.22 |
| 2019 | -0.74 | 1.19 | -0.75 | -1.55 | -7.63 | 1.89 | 0.77 |
| 2020 | 0.11 | 1.22 | 0.67 | 1.37 | -0.31 | 1.22 | 0.81 |
| 2021 | -0.15 | 2.17 | 0.96 | 1.28 | -2.99 | 1.25 | 0.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 1.13

- Top 1% of name-days: 63% of the gross P&L (13% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.18 (return a year 2.30% against 2.29%).
- Against the market: long side 1.17% a year (Sharpe 1.04), short side 1.13% (Sharpe 1.10; positive = its names lagged the market); long share 51%. Raw: long 9.04%, short -6.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.40% | 0.39 | 0.34 |
| mid | 46% | 1.05% | 1.13 | 0.34 |
| high | 37% | 0.84% | 0.90 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.038% | -1.7% | 565 |
| ARVN@2018-09-27 | ARVN | -0.034% | -1.5% | 525 |
| WRLD@2004-01-02 | WRLD | 0.032% | 1.4% | 2517 |
| TGI@2004-01-02 | TGI | 0.030% | 1.3% | 2517 |
| BTE@2006-03-27 | BTE | -0.028% | -1.2% | 984 |
| INSM@2004-01-02 | INSM | 0.028% | 1.2% | 2055 |
| FOE@2004-01-02 | FOE | 0.026% | 1.1% | 2181 |
| SNTA@2007-02-06 | MDGL | 0.025% | 1.1% | 1319 |
| IDIX@2004-07-22 | IDIX | 0.025% | 1.1% | 208 |
| GLNG@2004-01-02 | GLNG | 0.025% | 1.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00153 | 151.2% | -0.2311% | -1.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00067 | 281.1% | -0.1889% | -0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00134 | 130.4% | 0.1748% | 0.8% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00165 | -91.8% | 0.1518% | 0.7% | yes |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00158 | 95.1% | -0.1498% | -0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00070 | 193.5% | -0.1356% | -0.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00117 | 112.4% | -0.1311% | -0.6% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | 0.00277 | 47.2% | 0.1306% | 0.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00103 | 124.5% | 0.1283% | 0.6% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00146 | -86.4% | 0.1259% | 0.5% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.71

- Top 1% of name-days: 103% of the gross P&L (11% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 1.30% against 1.41%).
- Against the market: long side 0.81% a year (Sharpe 0.73), short side 0.61% (Sharpe 0.61; positive = its names lagged the market); long share 57%. Raw: long 8.69%, short -7.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.16% | 0.17 | 0.34 |
| mid | 39% | 0.55% | 0.59 | 0.33 |
| high | 50% | 0.70% | 0.80 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TDSC@2004-01-02 | DDD | -0.035% | -2.5% | 2434 |
| CWEI@2004-01-02 |  | -0.031% | -2.2% | 1338 |
| CLVS@2011-11-16 | CLVS | 0.030% | 2.1% | 1913 |
| ITCI@2014-01-31 | ITCI | -0.029% | -2.1% | 1595 |
| MGNX@2013-10-10 | MGNX | 0.029% | 2.0% | 1503 |
| SAGE@2014-07-18 | SAGE | 0.027% | 1.9% | 1633 |
| SSYS@2004-01-02 | SSYS | -0.025% | -1.8% | 2517 |
| TDCw@2007-09-12 | TDC | -0.024% | -1.7% | 2517 |
| NTNX@2016-09-30 | NTNX | -0.024% | -1.7% | 1070 |
| CVM@2004-01-02 | CVM | 0.023% | 1.6% | 588 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00079 | 230.9% | 0.1819% | 1.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00085 | 170.8% | 0.1447% | 1.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00089 | 146.0% | 0.1297% | 0.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00067 | 168.1% | 0.1126% | 0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00083 | 130.4% | 0.1089% | 0.8% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00103 | 103.9% | 0.1069% | 0.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00076 | 140.1% | 0.1061% | 0.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00034 | 281.1% | 0.0959% | 0.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00062 | 151.2% | -0.0940% | -0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00053 | 171.6% | -0.0904% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.37 | -0.20 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **11,146**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
