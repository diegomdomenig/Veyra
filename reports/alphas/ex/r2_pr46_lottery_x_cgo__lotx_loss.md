# r2_pr46_lottery_x_cgo__lotx_loss

Minus (Lot ⟂ 5- and 21-session returns) among CGO below the median.

Family PX-R, catalogue idea PR46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.32** |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.45 / -0.14 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.28 / -0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -43% / 15% / 58% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 1.43 |
| IC t-stat (Newey-West, 10 lags) | 4.56 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 4.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.13 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.11 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.52 |
| annual return, net of 5 bps | -0.15% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.30% / 0.15% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.29.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.03 |
| best-gross half-life | 60 | 20 |
| Sharpe, gross, unsmoothed | -0.04 | -0.13 |
| residual Sharpe after momentum and reversal | 0.45 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.12 |
| rank IC x 100 | 0.26 | 0.49 |
| IC t-stat | 4.56 | 4.56 |
| P&L t-stat, gross, unsmoothed | -0.13 | -0.38 |
| Sharpe, gross, best-net half-life | 0.32 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | -0.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.17 | 0.82 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.32 | **0.45** | -0.10 | 0.01 | 0.10 |
| unsmoothed (h0) | -0.04 | -0.14 | -0.06 | 0.10 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.06 | -0.11 | 0.02 | -0.03 | -0.05 | -0.29 | -0.01 | -0.03 | 0.02 | 0.21 | 0.11 | 0.21 | 0.10 | -0.19 | 0.17 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.68 | -0.04 | -3.13% | 2.81% | 22.3% |
| 2 | -0.91 | 0.03 | -1.59% | 1.40% | 11.1% |
| 5 | -0.61 | 0.14 | -0.99% | 0.97% | 7.7% |
| 10 | -0.38 | 0.23 | -0.60% | 0.71% | 5.7% |
| 20 | -0.23 | 0.29 | -0.34% | 0.53% | 4.2% |
| 40 | -0.13 | 0.32 | -0.19% | 0.41% | 3.2% |
| 60 | -0.11 | 0.32 | -0.15% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.24 | 0.26 | 0.28 | 0.26 | 0.25 | 0.25 | 0.23 | 0.26 | 0.25 | 0.25 | 0.21 | 0.21 | 0.20 | 0.21 | 0.23 | 0.24 | 0.25 | 0.24 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | -0.47 | -1.04 | -0.42 | -2.68 | -0.47 | -1.04 |
| 2013 | 0.12 | -2.37 | -2.94 | -1.32 | -3.45 | -2.37 | -2.94 |
| 2014 | 0.40 | 0.73 | 0.19 | -0.25 | -2.43 | 0.73 | 0.19 |
| 2015 | 0.27 | 1.50 | 1.11 | 0.32 | -1.37 | 1.50 | 1.11 |
| 2016 | 0.68 | 2.23 | 1.75 | 2.24 | 0.20 | 2.23 | 1.75 |
| 2017 | 0.16 | 1.00 | 0.51 | -0.80 | -2.99 | 1.00 | 0.51 |
| 2018 | -0.11 | 1.20 | 0.79 | -0.97 | -2.82 | 1.20 | 0.79 |
| 2019 | 0.47 | -0.59 | -1.01 | 0.65 | -1.23 | -0.59 | -1.01 |
| 2020 | 0.17 | -0.56 | -0.90 | 0.18 | -0.74 | -0.56 | -0.90 |
| 2021 | 0.17 | 0.38 | 0.02 | -0.50 | -2.05 | 0.38 | 0.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.32

- Top 1% of name-days: -43% of the gross P&L (15% of the absolute contributions); top 10 names: 58%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.39% against 0.46%).
- Against the market: long side 0.30% a year (Sharpe 0.15), short side 0.15% (Sharpe 0.09; positive = its names lagged the market); long share 67%. Raw: long 8.17%, short -7.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 63% | 0.29% | 0.32 | 0.34 |
| mid | -10% | -0.05% | -0.05 | 0.33 |
| high | 47% | 0.22% | 0.28 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.133% | 28.6% | 2285 |
| UNFI@2004-01-02 | UNFI | 0.064% | 13.9% | 2517 |
| AVII@2004-01-02 | SRPT | 0.050% | 10.7% | 2150 |
| NFLX@2004-01-02 | NFLX | -0.048% | -10.3% | 2517 |
| OMI@2004-01-02 | OMI | -0.041% | -8.8% | 2354 |
| CLVS@2011-11-16 | CLVS | 0.040% | 8.5% | 1729 |
| ANGI@2011-11-17 | ANGI | -0.038% | -8.3% | 1809 |
| ABMD@2004-01-02 | ABMD | 0.037% | 8.0% | 2411 |
| RRC@2004-01-02 | RRC | 0.037% | 7.9% | 2313 |
| ASPS@2009-08-10 | ASPS | 0.036% | 7.8% | 1978 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | GME@2004-01-02 | GME | 0.00285 | 103.9% | 0.2963% | 6.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00215 | 134.8% | 0.2900% | 6.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00172 | 121.7% | -0.2097% | -4.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00206 | 92.7% | 0.1912% | 4.1% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00209 | -87.3% | 0.1826% | 3.9% | yes |
| 2021-06-02 | PETS@2004-01-23 | PETS | 0.00282 | 58.4% | 0.1645% | 3.5% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00187 | 87.7% | 0.1639% | 3.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00169 | 95.2% | 0.1614% | 3.5% |  |
| 2013-01-31 | WMS@2004-01-02 | WMS | 0.00311 | 51.2% | 0.1591% | 3.4% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | 0.00382 | -41.2% | -0.1573% | -3.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.04

- Top 1% of name-days: 803% of the gross P&L (12% of the absolute contributions); top 10 names: 239%.
- Returns clipped at ±30%: gross Sharpe -0.05 (return a year -0.09% against -0.07%).
- Against the market: long side 0.26% a year (Sharpe 0.10), short side -0.34% (Sharpe -0.15; positive = its names lagged the market); long share -306%. Raw: long 8.14%, short -8.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | -0.01% | -0.01 | 0.34 |
| mid | -224% | 0.16% | 0.14 | 0.33 |
| high | 309% | -0.21% | -0.22 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.088% | -127.9% | 1910 |
| WFR@2004-01-02 | SUNE | -0.060% | 86.5% | 483 |
| NFLX@2004-01-02 | NFLX | -0.055% | 80.1% | 1604 |
| MGNX@2013-10-10 | MGNX | -0.054% | 78.5% | 1342 |
| ASPS@2009-08-10 | ASPS | 0.048% | -68.8% | 1455 |
| MU@2004-01-02 | MU | -0.044% | 63.6% | 1686 |
| OAS@2010-06-17 | OAS | -0.044% | 63.0% | 1579 |
| MTDR@2012-02-02 | MTDR | -0.043% | 62.3% | 1265 |
| ANGI@2011-11-17 | ANGI | -0.042% | 61.0% | 1223 |
| PTCT@2013-06-20 | PTCT | 0.041% | -58.9% | 1077 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00391 | 134.8% | 0.5275% | -76.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00396 | 92.7% | 0.3672% | -53.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00356 | 95.2% | 0.3389% | -49.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00237 | 112.2% | 0.2662% | -38.5% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00356 | 67.9% | 0.2417% | -35.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00098 | 230.9% | -0.2271% | 32.9% |  |
| 2021-01-22 | GME@2004-01-02 | GME | 0.00424 | 51.1% | 0.2166% | -31.3% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | 0.00424 | -49.7% | -0.2106% | 30.5% |  |
| 2021-02-10 | TLRY@2018-07-19 | TLRY | 0.00394 | 50.9% | 0.2007% | -29.1% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00213 | 92.4% | 0.1971% | -28.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.30 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **28,492**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
