# r2_pa3_voltime_resid_s__sum5

Minus the last 5 in-window trading-time PCA residuals over sd x sqrt 5 (catalogue variant: 5-session sum, no OU).

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **1.13** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.84 / 0.20 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.19 / 0.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 57% / 13% / 2% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.60 |
| IC t-stat (Newey-West, 10 lags) | -1.57 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0014 / -1.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.58 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.98 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.15 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -1.13 |
| annual return, net of 5 bps | 0.19% |
| daily turnover | 12.8% |
| cost-model cost a year | 4.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.13% / 0.94% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.13 | 0.92 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | 0.72 | 0.56 |
| residual Sharpe after momentum and reversal | 0.84 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 1.19 | 0.99 |
| rank IC x 100 | -0.14 | -0.15 |
| IC t-stat | -1.57 | -1.56 |
| P&L t-stat, gross, unsmoothed | 1.58 | 1.33 |
| Sharpe, gross, best-net half-life | 0.98 | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | 0.14 |
| best-net half-life | 40 | 40 |
| style R² | 0.34 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 1.13 | **0.84** | 0.00 | 0.36 | 0.42 |
| unsmoothed (h0) | 0.72 | 0.20 | 0.04 | 0.38 | 0.54 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.29 | -0.01 | -0.06 | 0.01 | 0.16 | -0.17 | -0.49 | -0.01 | -0.15 | 0.07 | 0.20 | 0.17 | 0.07 | -0.02 | 0.34 | -0.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.38 | 0.72 | -6.62% | 7.78% | 61.7% |
| 2 | -1.30 | 0.95 | -2.59% | 4.23% | 33.6% |
| 5 | -0.57 | 1.05 | -1.15% | 3.05% | 24.2% |
| 10 | -0.15 | 1.13 | -0.31% | 2.38% | 18.9% |
| 20 | 0.05 | 1.11 | 0.11% | 1.92% | 15.2% |
| 40 | 0.09 | 0.98 | 0.19% | 1.61% | 12.8% |
| 60 | 0.07 | 0.87 | 0.16% | 1.48% | 11.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.08 | 0.06 | 0.08 | 0.05 | 0.02 | 0.06 | 0.05 | 0.08 | 0.07 | 0.16 | 0.11 | 0.15 | 0.07 | 0.09 | 0.12 | 0.02 | -0.07 | -0.04 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.25 | 0.64 | -1.40 | 0.95 | -6.58 | 1.61 | 0.44 |
| 2013 | -0.18 | 0.43 | -2.10 | 0.67 | -7.61 | -0.48 | -2.00 |
| 2014 | -0.18 | 0.91 | -0.92 | 0.35 | -6.03 | 0.04 | -1.04 |
| 2015 | 0.08 | 1.90 | -0.14 | 0.73 | -5.97 | -0.14 | -1.29 |
| 2016 | -0.74 | 0.39 | -1.43 | -1.72 | -7.44 | 1.15 | -0.05 |
| 2017 | 0.24 | 2.38 | -0.02 | 1.90 | -5.88 | 3.17 | 1.57 |
| 2018 | 0.26 | 1.38 | -0.55 | 2.47 | -3.96 | -0.22 | -1.43 |
| 2019 | -0.74 | 1.26 | -0.71 | -1.51 | -7.56 | 2.13 | 0.78 |
| 2020 | 0.22 | 1.33 | 0.79 | 1.69 | -0.00 | 1.36 | 0.94 |
| 2021 | -0.16 | 2.22 | 1.02 | 1.25 | -2.96 | 1.80 | 1.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 1.13

- Top 1% of name-days: 57% of the gross P&L (13% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.19 (return a year 2.38% against 2.32%).
- Against the market: long side 1.16% a year (Sharpe 1.00), short side 1.16% (Sharpe 1.12; positive = its names lagged the market); long share 50%. Raw: long 9.00%, short -6.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.50% | 0.52 | 0.34 |
| mid | 46% | 1.07% | 1.13 | 0.34 |
| high | 32% | 0.75% | 0.75 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.039% | -1.7% | 565 |
| WRLD@2004-01-02 | WRLD | 0.032% | 1.4% | 2475 |
| ARVN@2018-09-27 | ARVN | -0.032% | -1.4% | 483 |
| TGI@2004-01-02 | TGI | 0.029% | 1.3% | 2517 |
| BTE@2006-03-27 | BTE | -0.029% | -1.3% | 984 |
| INSM@2004-01-02 | INSM | 0.027% | 1.2% | 2055 |
| SNTA@2007-02-06 | MDGL | 0.026% | 1.1% | 1319 |
| GLNG@2004-01-02 | GLNG | 0.025% | 1.1% | 2517 |
| CRBP@2015-04-16 | CRBP | 0.025% | 1.1% | 859 |
| ITCI@2014-01-31 | ITCI | -0.024% | -1.1% | 1595 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00154 | 151.2% | -0.2322% | -1.0% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00063 | 281.1% | -0.1757% | -0.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00083 | 199.7% | -0.1656% | -0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00126 | 130.4% | 0.1649% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00080 | 193.5% | -0.1553% | -0.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00151 | 95.1% | -0.1431% | -0.6% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00144 | -91.8% | 0.1325% | 0.6% | yes |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00090 | 146.0% | 0.1313% | 0.6% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | 0.00274 | 47.2% | 0.1293% | 0.6% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00149 | -86.4% | 0.1284% | 0.6% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.72

- Top 1% of name-days: 96% of the gross P&L (11% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 1.32% against 1.41%).
- Against the market: long side 0.78% a year (Sharpe 0.71), short side 0.63% (Sharpe 0.65; positive = its names lagged the market); long share 55%. Raw: long 8.64%, short -7.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.36% | 0.41 | 0.34 |
| mid | 33% | 0.46% | 0.50 | 0.33 |
| high | 41% | 0.58% | 0.66 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TDSC@2004-01-02 | DDD | -0.035% | -2.5% | 2434 |
| CLVS@2011-11-16 | CLVS | 0.031% | 2.2% | 1913 |
| CWEI@2004-01-02 |  | -0.030% | -2.2% | 1338 |
| SAGE@2014-07-18 | SAGE | 0.029% | 2.1% | 1633 |
| ITCI@2014-01-31 | ITCI | -0.029% | -2.0% | 1595 |
| MGNX@2013-10-10 | MGNX | 0.027% | 1.9% | 1503 |
| NTNX@2016-09-30 | NTNX | -0.024% | -1.7% | 1070 |
| MDRX@2004-01-02 | MDRX | -0.024% | -1.7% | 2517 |
| SCTY@2012-12-13 |  | -0.023% | -1.7% | 751 |
| TRIL@2014-12-19 | TRIL | -0.023% | -1.7% | 215 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00079 | 230.9% | 0.1835% | 1.3% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | -0.00085 | 188.8% | -0.1606% | -1.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00100 | 146.0% | 0.1467% | 1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00082 | 170.8% | 0.1392% | 1.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00064 | 168.1% | 0.1074% | 0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00079 | 130.4% | 0.1037% | 0.7% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00101 | 89.7% | -0.0907% | -0.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00060 | 151.2% | -0.0905% | -0.6% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | 0.00032 | 281.1% | 0.0887% | 0.6% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00101 | -84.5% | 0.0858% | 0.6% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.29 | -0.22 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **2,886**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
