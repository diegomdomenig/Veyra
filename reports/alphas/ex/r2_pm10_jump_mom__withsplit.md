# r2_pm10_jump_mom__withsplit

Main, but split-adjacent days may count as jumps (data check).

Family PM, catalogue idea PM10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.27** |
| Sharpe, gross, unsmoothed | -0.21 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.07 / -0.05 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.16 / -0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 12% / 15% / 68% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.30 |
| IC t-stat (Newey-West, 10 lags) | -0.83 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 32% |
| event IC (scored names only), mean / t-stat | -0.0008 / -0.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.57 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | 0.03% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.41% / 0.30% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.27 | 0.17 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.21 | -0.29 |
| residual Sharpe after momentum and reversal | 0.07 | 0.22 |
| Sharpe, gross, returns clipped at ±30% | 0.16 | 0.10 |
| rank IC x 100 | -0.08 | -0.04 |
| IC t-stat | -0.83 | -0.33 |
| P&L t-stat, gross, unsmoothed | -0.57 | -0.84 |
| Sharpe, gross, best-net half-life | 0.27 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | -0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.63 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.27 | **0.07** | 0.41 | -0.05 | 0.60 |
| unsmoothed (h0) | -0.21 | -0.05 | 0.21 | -0.25 | 0.34 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.15 | 0.20 | -0.00 | -0.02 | -0.01 | 0.73 | 0.06 | 0.20 | 0.19 | -0.27 | -0.30 | -0.31 | -0.29 | 0.14 | 0.63 | 0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.75 | -0.21 | -1.70% | 0.98% | 7.8% |
| 2 | -0.66 | -0.22 | -1.44% | 0.72% | 5.7% |
| 5 | -0.59 | -0.18 | -1.25% | 0.61% | 4.8% |
| 10 | -0.45 | -0.08 | -0.95% | 0.54% | 4.3% |
| 20 | -0.26 | 0.07 | -0.58% | 0.47% | 3.7% |
| 40 | -0.07 | 0.21 | -0.16% | 0.41% | 3.3% |
| 60 | 0.01 | 0.27 | 0.03% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.08 | -0.09 | -0.09 | -0.10 | -0.10 | -0.09 | -0.06 | -0.08 | -0.06 | -0.05 | -0.05 | -0.05 | -0.06 | -0.07 | -0.06 | -0.06 | -0.03 | 0.01 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 0.39 | 0.12 | -0.28 | -0.93 | 0.39 | 0.12 |
| 2013 | 0.24 | 1.21 | 0.87 | 1.23 | 0.43 | 1.21 | 0.87 |
| 2014 | 0.03 | 0.40 | 0.08 | 0.53 | -0.06 | 0.40 | 0.08 |
| 2015 | 0.19 | 0.09 | -0.13 | 0.41 | -0.18 | 0.09 | -0.13 |
| 2016 | -0.45 | -1.96 | -2.28 | -1.25 | -1.96 | -1.96 | -2.28 |
| 2017 | 0.02 | 0.87 | 0.62 | 0.79 | 0.09 | 0.87 | 0.62 |
| 2018 | 0.08 | 0.75 | 0.48 | 0.30 | -0.41 | 0.75 | 0.48 |
| 2019 | -0.57 | -0.64 | -0.92 | -1.32 | -2.03 | -0.64 | -0.92 |
| 2020 | -0.37 | -0.05 | -0.26 | -1.13 | -1.47 | -0.05 | -0.26 |
| 2021 | 0.12 | 1.70 | 1.45 | 0.02 | -0.53 | 1.70 | 1.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.27

- Top 1% of name-days: 12% of the gross P&L (15% of the absolute contributions); top 10 names: 68%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.37% against 0.66%).
- Against the market: long side 0.41% a year (Sharpe 0.27), short side 0.30% (Sharpe 0.23; positive = its names lagged the market); long share 58%. Raw: long 8.24%, short -7.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.22% | 0.24 | 0.33 |
| mid | 41% | 0.27% | 0.23 | 0.34 |
| high | 26% | 0.17% | 0.14 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.125% | 18.8% | 2285 |
| PRTA@2012-12-21 | PRTA | 0.062% | 9.4% | 1911 |
| INHX@2004-06-04 |  | 0.060% | 9.0% | 40 |
| AVII@2004-01-02 | SRPT | 0.046% | 7.0% | 2328 |
| OMI@2004-01-02 | OMI | 0.045% | 6.7% | 2367 |
| MSTR@2004-01-02 | MSTR | 0.043% | 6.5% | 2517 |
| DFNS@2020-03-23 | IRNT | -0.041% | -6.2% | 42 |
| MARA@2014-07-28 | MARA | 0.039% | 5.9% | 251 |
| MAXR@2017-10-10 | MAXR | 0.038% | 5.7% | 756 |
| PLUG@2004-01-02 | PLUG | 0.035% | 5.3% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00340 | 199.7% | 0.6799% | 10.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00405 | 140.1% | 0.5680% | 8.6% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00375 | 85.8% | 0.3218% | 4.9% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | 0.00401 | 61.9% | 0.2483% | 3.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00239 | 103.9% | 0.2479% | 3.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00170 | 134.8% | 0.2293% | 3.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00074 | 295.4% | -0.2186% | -3.3% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00303 | 61.9% | 0.1875% | 2.8% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00215 | 86.9% | 0.1872% | 2.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00179 | 95.2% | 0.1706% | 2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.21

- Top 1% of name-days: 61% of the gross P&L (14% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe -0.29 (return a year -0.65% against -0.47%).
- Against the market: long side -0.17% a year (Sharpe -0.13), short side -0.30% (Sharpe -0.21; positive = its names lagged the market); long share 36%. Raw: long 7.69%, short -8.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -15% | 0.07% | 0.08 | 0.33 |
| mid | 35% | -0.16% | -0.16 | 0.34 |
| high | 80% | -0.38% | -0.34 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.079% | -16.9% | 2285 |
| CD@2004-01-02 | CAR | -0.042% | 9.1% | 2517 |
| APA@2004-01-02 | APA | -0.040% | 8.5% | 2496 |
| IRTC@2016-10-20 | IRTC | 0.039% | -8.4% | 1048 |
| FLGT@2016-09-29 | FLGT | -0.038% | 8.1% | 442 |
| INHX@2004-06-04 |  | 0.037% | -7.9% | 40 |
| DXPE@2004-01-02 | DXPE | -0.033% | 7.0% | 2161 |
| SYNA@2004-01-02 | SYNA | 0.032% | -6.8% | 2517 |
| PTCT@2013-06-20 | PTCT | -0.032% | 6.8% | 1826 |
| PTLA@2013-05-22 |  | 0.032% | -6.7% | 1442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00189 | 199.7% | 0.3769% | -8.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00251 | 140.1% | 0.3512% | -7.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00276 | 103.9% | 0.2868% | -6.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00072 | 295.4% | -0.2136% | 4.6% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00238 | 85.8% | 0.2045% | -4.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00119 | 170.8% | -0.2037% | 4.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00193 | -92.8% | 0.1791% | -3.8% | yes |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00116 | 134.8% | 0.1570% | -3.4% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00174 | 87.0% | -0.1515% | 3.2% |  |
| 2021-02-02 | GME@2004-01-02 | GME | 0.00252 | -60.0% | -0.1514% | 3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | -0.03 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **7,226**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
