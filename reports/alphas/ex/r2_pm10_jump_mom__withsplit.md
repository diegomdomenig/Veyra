# r2_pm10_jump_mom__withsplit

Main, but split-adjacent days may count as jumps (data check).

Family PM, catalogue idea PM10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.26** |
| Sharpe, gross, unsmoothed | -0.14 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.05 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.15 / -0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 2% / 15% / 60% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.26 |
| IC t-stat (Newey-West, 10 lags) | -0.71 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 32% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.40 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.00 |
| Sharpe, net, traded one session later | 0.00 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | 0.00% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.41% / 0.28% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.16 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.14 | -0.24 |
| residual Sharpe after momentum and reversal | 0.05 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.15 | 0.09 |
| rank IC x 100 | -0.07 | -0.03 |
| IC t-stat | -0.71 | -0.26 |
| P&L t-stat, gross, unsmoothed | -0.40 | -0.72 |
| Sharpe, gross, best-net half-life | 0.26 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 | -0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.63 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.26 | **0.05** | 0.41 | -0.05 | 0.60 |
| unsmoothed (h0) | -0.14 | 0.01 | 0.21 | -0.25 | 0.34 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.16 | 0.19 | -0.01 | -0.01 | 0.02 | 0.74 | 0.06 | 0.21 | 0.18 | -0.24 | -0.30 | -0.32 | -0.15 | 0.17 | 0.63 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.68 | -0.14 | -1.57% | 0.99% | 7.8% |
| 2 | -0.60 | -0.16 | -1.32% | 0.72% | 5.7% |
| 5 | -0.53 | -0.13 | -1.14% | 0.61% | 4.8% |
| 10 | -0.40 | -0.04 | -0.87% | 0.54% | 4.3% |
| 20 | -0.24 | 0.08 | -0.54% | 0.47% | 3.7% |
| 40 | -0.07 | 0.22 | -0.16% | 0.41% | 3.3% |
| 60 | 0.00 | 0.26 | 0.00% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.07 | -0.08 | -0.08 | -0.10 | -0.09 | -0.08 | -0.05 | -0.07 | -0.05 | -0.04 | -0.04 | -0.04 | -0.05 | -0.06 | -0.05 | -0.04 | -0.02 | 0.02 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | 0.36 | 0.09 | -0.32 | -0.98 | 0.36 | 0.09 |
| 2013 | 0.23 | 1.23 | 0.87 | 1.38 | 0.58 | 1.23 | 0.87 |
| 2014 | 0.01 | 0.55 | 0.23 | 0.60 | 0.00 | 0.55 | 0.23 |
| 2015 | 0.21 | -0.01 | -0.24 | 0.37 | -0.23 | -0.01 | -0.24 |
| 2016 | -0.43 | -1.99 | -2.31 | -1.17 | -1.87 | -1.99 | -2.31 |
| 2017 | 0.04 | 0.89 | 0.64 | 0.92 | 0.20 | 0.89 | 0.64 |
| 2018 | 0.05 | 0.65 | 0.39 | 0.18 | -0.52 | 0.65 | 0.39 |
| 2019 | -0.53 | -0.62 | -0.89 | -0.96 | -1.66 | -0.62 | -0.89 |
| 2020 | -0.31 | -0.01 | -0.21 | -1.00 | -1.33 | -0.01 | -0.21 |
| 2021 | 0.13 | 1.69 | 1.43 | 0.04 | -0.52 | 1.69 | 1.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.26

- Top 1% of name-days: 2% of the gross P&L (15% of the absolute contributions); top 10 names: 60%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.36% against 0.63%).
- Against the market: long side 0.41% a year (Sharpe 0.26), short side 0.28% (Sharpe 0.21; positive = its names lagged the market); long share 60%. Raw: long 8.21%, short -7.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.11% | 0.13 | 0.33 |
| mid | 52% | 0.33% | 0.27 | 0.34 |
| high | 30% | 0.19% | 0.15 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.128% | 20.2% | 2285 |
| PRTA@2012-12-21 | PRTA | 0.062% | 9.7% | 1932 |
| INHX@2004-06-04 |  | 0.060% | 9.5% | 40 |
| AVII@2004-01-02 | SRPT | 0.047% | 7.4% | 2328 |
| OMI@2004-01-02 | OMI | 0.045% | 7.1% | 2367 |
| PBYI@2012-10-19 | PBYI | -0.044% | -6.9% | 1972 |
| MSTR@2004-01-02 | MSTR | 0.043% | 6.8% | 2517 |
| DFNS@2020-03-23 | IRNT | -0.040% | -6.3% | 42 |
| MARA@2014-07-28 | MARA | 0.040% | 6.3% | 251 |
| MAXR@2017-10-10 | MAXR | 0.038% | 6.0% | 756 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00355 | 199.7% | 0.7089% | 11.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00408 | 140.1% | 0.5713% | 9.0% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00378 | 85.8% | 0.3245% | 5.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00248 | 103.9% | 0.2580% | 4.1% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | 0.00396 | 61.9% | 0.2452% | 3.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00174 | 134.8% | 0.2341% | 3.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00072 | 295.4% | -0.2123% | -3.3% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00306 | 61.9% | 0.1892% | 3.0% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00217 | 86.9% | 0.1881% | 3.0% |  |
| 2021-03-25 | GME@2004-01-02 | GME | 0.00330 | 52.7% | 0.1738% | 2.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.14

- Top 1% of name-days: 54% of the gross P&L (14% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe -0.24 (return a year -0.54% against -0.33%).
- Against the market: long side -0.10% a year (Sharpe -0.08), short side -0.23% (Sharpe -0.16; positive = its names lagged the market); long share 29%. Raw: long 7.74%, short -8.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -38% | 0.12% | 0.13 | 0.32 |
| mid | 25% | -0.08% | -0.08 | 0.34 |
| high | 113% | -0.37% | -0.33 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.083% | -25.3% | 2285 |
| CD@2004-01-02 | CAR | -0.039% | 12.0% | 2517 |
| IRTC@2016-10-20 | IRTC | 0.039% | -11.9% | 1048 |
| INHX@2004-06-04 |  | 0.039% | -11.8% | 40 |
| APA@2004-01-02 | APA | -0.039% | 11.7% | 2496 |
| FLGT@2016-09-29 | FLGT | -0.038% | 11.6% | 442 |
| CZR@2004-01-06 | CZR | -0.037% | 11.3% | 2162 |
| DXPE@2004-01-02 | DXPE | -0.033% | 10.1% | 2161 |
| PTCT@2013-06-20 | PTCT | -0.032% | 9.8% | 1826 |
| PTLA@2013-05-22 |  | 0.032% | -9.7% | 1442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00199 | 199.7% | 0.3979% | -12.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00263 | 140.1% | 0.3686% | -11.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00295 | 103.9% | 0.3063% | -9.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00079 | 295.4% | -0.2322% | 7.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00124 | 170.8% | -0.2110% | 6.4% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00243 | 85.8% | 0.2087% | -6.3% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | 0.00085 | 229.0% | 0.1948% | -5.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00196 | -92.8% | 0.1814% | -5.5% | yes |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00120 | 134.8% | 0.1612% | -4.9% |  |
| 2021-02-02 | GME@2004-01-02 | GME | 0.00256 | -60.0% | -0.1535% | 4.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | -0.01 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **1,024**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
