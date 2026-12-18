# r2_pm10_jump_mom

Sum of 3-sigma residual jumps over t-63..t-3, over residual vol (main).

Family PM, catalogue idea PM10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.27** |
| Sharpe, gross, unsmoothed | -0.20 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.06 / -0.04 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.16 / -0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 14% / 15% / 68% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.30 |
| IC t-stat (Newey-West, 10 lags) | -0.82 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 32% |
| event IC (scored names only), mean / t-stat | -0.0008 / -0.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.56 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | 0.03% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.42% / 0.29% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.27 | 0.17 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.20 | -0.28 |
| residual Sharpe after momentum and reversal | 0.06 | 0.22 |
| Sharpe, gross, returns clipped at ±30% | 0.16 | 0.10 |
| rank IC x 100 | -0.08 | -0.04 |
| IC t-stat | -0.82 | -0.32 |
| P&L t-stat, gross, unsmoothed | -0.56 | -0.83 |
| Sharpe, gross, best-net half-life | 0.27 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | -0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.63 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.27 | **0.06** | 0.41 | -0.05 | 0.60 |
| unsmoothed (h0) | -0.20 | -0.04 | 0.21 | -0.25 | 0.34 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.15 | 0.20 | -0.00 | -0.02 | -0.01 | 0.73 | 0.06 | 0.20 | 0.19 | -0.27 | -0.30 | -0.31 | -0.29 | 0.14 | 0.63 | 0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.74 | -0.20 | -1.69% | 0.98% | 7.8% |
| 2 | -0.65 | -0.21 | -1.43% | 0.72% | 5.7% |
| 5 | -0.58 | -0.18 | -1.24% | 0.61% | 4.8% |
| 10 | -0.44 | -0.07 | -0.95% | 0.54% | 4.3% |
| 20 | -0.26 | 0.07 | -0.58% | 0.47% | 3.7% |
| 40 | -0.07 | 0.21 | -0.16% | 0.41% | 3.3% |
| 60 | 0.01 | 0.27 | 0.03% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.08 | -0.09 | -0.09 | -0.10 | -0.10 | -0.08 | -0.06 | -0.08 | -0.06 | -0.05 | -0.05 | -0.05 | -0.06 | -0.07 | -0.06 | -0.05 | -0.03 | 0.02 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | 0.40 | 0.12 | -0.24 | -0.89 | 0.40 | 0.12 |
| 2013 | 0.24 | 1.22 | 0.87 | 1.24 | 0.44 | 1.22 | 0.87 |
| 2014 | 0.03 | 0.40 | 0.08 | 0.55 | -0.04 | 0.40 | 0.08 |
| 2015 | 0.19 | 0.08 | -0.14 | 0.40 | -0.19 | 0.08 | -0.14 |
| 2016 | -0.45 | -1.96 | -2.28 | -1.24 | -1.96 | -1.96 | -2.28 |
| 2017 | 0.02 | 0.87 | 0.61 | 0.79 | 0.08 | 0.87 | 0.61 |
| 2018 | 0.08 | 0.75 | 0.49 | 0.31 | -0.41 | 0.75 | 0.49 |
| 2019 | -0.57 | -0.63 | -0.90 | -1.32 | -2.02 | -0.63 | -0.90 |
| 2020 | -0.37 | -0.05 | -0.27 | -1.13 | -1.47 | -0.05 | -0.27 |
| 2021 | 0.12 | 1.70 | 1.45 | 0.03 | -0.53 | 1.70 | 1.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.27

- Top 1% of name-days: 14% of the gross P&L (15% of the absolute contributions); top 10 names: 68%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.37% against 0.66%).
- Against the market: long side 0.42% a year (Sharpe 0.27), short side 0.29% (Sharpe 0.22; positive = its names lagged the market); long share 59%. Raw: long 8.25%, short -7.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.22% | 0.25 | 0.33 |
| mid | 41% | 0.27% | 0.22 | 0.34 |
| high | 26% | 0.17% | 0.13 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.125% | 18.9% | 2285 |
| PRTA@2012-12-21 | PRTA | 0.062% | 9.4% | 1911 |
| INHX@2004-06-04 |  | 0.060% | 9.1% | 40 |
| AVII@2004-01-02 | SRPT | 0.046% | 7.0% | 2328 |
| OMI@2004-01-02 | OMI | 0.045% | 6.7% | 2367 |
| MSTR@2004-01-02 | MSTR | 0.043% | 6.5% | 2517 |
| DFNS@2020-03-23 | IRNT | -0.041% | -6.2% | 42 |
| MARA@2014-07-28 | MARA | 0.039% | 5.9% | 251 |
| MAXR@2017-10-10 | MAXR | 0.038% | 5.7% | 756 |
| PLUG@2004-01-02 | PLUG | 0.035% | 5.3% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00341 | 199.7% | 0.6815% | 10.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00407 | 140.1% | 0.5696% | 8.6% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00375 | 85.8% | 0.3217% | 4.9% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | 0.00401 | 61.9% | 0.2482% | 3.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00239 | 103.9% | 0.2479% | 3.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00170 | 134.8% | 0.2293% | 3.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00074 | 295.4% | -0.2185% | -3.3% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00303 | 61.9% | 0.1876% | 2.8% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00216 | 86.9% | 0.1873% | 2.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00179 | 95.2% | 0.1705% | 2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.20

- Top 1% of name-days: 61% of the gross P&L (14% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe -0.29 (return a year -0.64% against -0.46%).
- Against the market: long side -0.15% a year (Sharpe -0.12), short side -0.30% (Sharpe -0.21; positive = its names lagged the market); long share 34%. Raw: long 7.71%, short -8.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -17% | 0.08% | 0.09 | 0.33 |
| mid | 35% | -0.16% | -0.15 | 0.34 |
| high | 83% | -0.38% | -0.34 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.079% | -17.3% | 2285 |
| CD@2004-01-02 | CAR | -0.042% | 9.3% | 2517 |
| APA@2004-01-02 | APA | -0.040% | 8.7% | 2496 |
| IRTC@2016-10-20 | IRTC | 0.039% | -8.6% | 1048 |
| FLGT@2016-09-29 | FLGT | -0.038% | 8.3% | 442 |
| INHX@2004-06-04 |  | 0.037% | -8.1% | 40 |
| DXPE@2004-01-02 | DXPE | -0.033% | 7.2% | 2161 |
| SYNA@2004-01-02 | SYNA | 0.032% | -7.0% | 2517 |
| PTCT@2013-06-20 | PTCT | -0.032% | 7.0% | 1826 |
| PTLA@2013-05-22 |  | 0.032% | -6.9% | 1442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00189 | 199.7% | 0.3773% | -8.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00251 | 140.1% | 0.3521% | -7.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00276 | 103.9% | 0.2870% | -6.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00072 | 295.4% | -0.2136% | 4.7% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00238 | 85.8% | 0.2045% | -4.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00119 | 170.8% | -0.2037% | 4.5% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00193 | -92.8% | 0.1792% | -3.9% | yes |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00116 | 134.8% | 0.1570% | -3.4% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00174 | 87.0% | -0.1515% | 3.3% |  |
| 2021-02-02 | GME@2004-01-02 | GME | 0.00252 | -60.0% | -0.1515% | 3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | -0.03 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **6,232**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
