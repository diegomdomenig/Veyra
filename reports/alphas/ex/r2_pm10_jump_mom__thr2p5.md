# r2_pm10_jump_mom__thr2p5

Lower jump threshold: 2.5 sigma.

Family PM, catalogue idea PM10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.16** |
| Sharpe, gross, unsmoothed | -0.30 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.12 / -0.15 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.06 / -0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 26% / 14% / 87% |
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.47 |
| IC t-stat (Newey-West, 10 lags) | -1.27 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 16% |
| event IC (scored names only), mean / t-stat | -0.0015 / -1.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.87 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | -0.23% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.36% / 0.09% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.16 | 0.07 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.30 | -0.34 |
| residual Sharpe after momentum and reversal | -0.12 | 0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.06 | 0.01 |
| rank IC x 100 | -0.13 | -0.08 |
| IC t-stat | -1.27 | -0.67 |
| P&L t-stat, gross, unsmoothed | -0.87 | -1.02 |
| Sharpe, gross, best-net half-life | 0.16 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | -0.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.65 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.16 | **-0.12** | 0.44 | -0.06 | 0.62 |
| unsmoothed (h0) | -0.30 | -0.15 | 0.21 | -0.28 | 0.35 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.17 | 0.18 | -0.01 | -0.01 | 0.02 | 0.74 | 0.07 | 0.20 | 0.20 | -0.25 | -0.30 | -0.32 | -0.15 | 0.17 | 0.65 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.85 | -0.30 | -2.05% | 1.07% | 8.5% |
| 2 | -0.74 | -0.31 | -1.71% | 0.75% | 6.0% |
| 5 | -0.66 | -0.27 | -1.49% | 0.63% | 5.0% |
| 10 | -0.53 | -0.17 | -1.18% | 0.55% | 4.3% |
| 20 | -0.36 | -0.05 | -0.84% | 0.47% | 3.8% |
| 40 | -0.18 | 0.10 | -0.43% | 0.41% | 3.3% |
| 60 | -0.09 | 0.16 | -0.23% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.14 | -0.14 | -0.14 | -0.15 | -0.15 | -0.13 | -0.11 | -0.12 | -0.09 | -0.08 | -0.08 | -0.08 | -0.09 | -0.10 | -0.09 | -0.07 | -0.04 | -0.00 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.12 | 0.13 | -0.14 | -0.49 | -1.18 | 0.13 | -0.14 |
| 2013 | 0.11 | 1.00 | 0.65 | 1.26 | 0.40 | 1.00 | 0.65 |
| 2014 | -0.00 | 0.57 | 0.26 | 0.70 | 0.08 | 0.57 | 0.26 |
| 2015 | 0.21 | -0.02 | -0.24 | 0.08 | -0.53 | -0.02 | -0.24 |
| 2016 | -0.62 | -2.15 | -2.46 | -1.55 | -2.29 | -2.15 | -2.46 |
| 2017 | 0.04 | 0.60 | 0.35 | 0.63 | -0.09 | 0.60 | 0.35 |
| 2018 | -0.00 | 0.51 | 0.26 | 0.08 | -0.68 | 0.51 | 0.26 |
| 2019 | -0.54 | -0.46 | -0.73 | -1.08 | -1.80 | -0.46 | -0.73 |
| 2020 | -0.33 | -0.21 | -0.41 | -1.12 | -1.44 | -0.21 | -0.41 |
| 2021 | -0.05 | 1.83 | 1.58 | -0.20 | -0.80 | 1.83 | 1.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.16

- Top 1% of name-days: 26% of the gross P&L (14% of the absolute contributions); top 10 names: 87%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.15% against 0.41%).
- Against the market: long side 0.36% a year (Sharpe 0.23), short side 0.09% (Sharpe 0.07; positive = its names lagged the market); long share 80%. Raw: long 8.16%, short -7.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.09% | 0.10 | 0.33 |
| mid | 75% | 0.30% | 0.25 | 0.34 |
| high | 2% | 0.01% | 0.01 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.130% | 31.9% | 2285 |
| PRTA@2012-12-21 | PRTA | 0.053% | 13.2% | 1932 |
| INHX@2004-06-04 |  | 0.052% | 12.7% | 40 |
| PBYI@2012-10-19 | PBYI | -0.047% | -11.6% | 1972 |
| BLNK@2018-02-14 | BLNK | 0.047% | 11.4% | 336 |
| MSTR@2004-01-02 | MSTR | 0.044% | 10.8% | 2517 |
| PLUG@2004-01-02 | PLUG | 0.040% | 9.9% | 442 |
| DVAX@2004-02-19 | DVAX | -0.038% | -9.4% | 1029 |
| OMI@2004-01-02 | OMI | 0.038% | 9.2% | 2367 |
| MAXR@2017-10-10 | MAXR | 0.038% | 9.2% | 756 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00333 | 199.7% | 0.6657% | 16.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00351 | 140.1% | 0.4914% | 12.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00209 | 134.8% | 0.2820% | 6.9% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00311 | 85.8% | 0.2670% | 6.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00238 | 103.9% | 0.2470% | 6.1% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | 0.00349 | 61.9% | 0.2158% | 5.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00072 | 295.4% | -0.2128% | -5.2% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00285 | 68.6% | 0.1959% | 4.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00208 | 92.7% | 0.1927% | 4.7% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00291 | 61.9% | 0.1803% | 4.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.30

- Top 1% of name-days: 41% of the gross P&L (14% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe -0.40 (return a year -0.93% against -0.73%).
- Against the market: long side -0.34% a year (Sharpe -0.27), short side -0.39% (Sharpe -0.27; positive = its names lagged the market); long share 47%. Raw: long 7.49%, short -8.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | -0.01% | -0.01 | 0.32 |
| mid | 27% | -0.20% | -0.19 | 0.34 |
| high | 71% | -0.52% | -0.45 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.079% | -10.8% | 2285 |
| CZR@2004-01-06 | CZR | -0.041% | 5.5% | 2162 |
| APA@2004-01-02 | APA | -0.039% | 5.3% | 2496 |
| DXPE@2004-01-02 | DXPE | -0.036% | 4.9% | 2161 |
| IRTC@2016-10-20 | IRTC | 0.035% | -4.8% | 1048 |
| FLGT@2016-09-29 | FLGT | -0.033% | 4.4% | 442 |
| MSTR@2004-01-02 | MSTR | 0.032% | -4.4% | 2517 |
| INHX@2004-06-04 |  | 0.031% | -4.3% | 40 |
| PTLA@2013-05-22 |  | 0.031% | -4.3% | 1442 |
| VSTO@2015-02-10 | VSTO | -0.030% | 4.1% | 1491 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00184 | 199.7% | 0.3683% | -5.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00213 | 140.1% | 0.2989% | -4.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00073 | 295.4% | -0.2157% | 2.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00148 | 134.8% | 0.2002% | -2.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00182 | 103.9% | 0.1896% | -2.6% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | 0.00076 | 229.0% | 0.1734% | -2.4% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00180 | -92.8% | 0.1674% | -2.3% | yes |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00188 | 85.8% | 0.1610% | -2.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00123 | 121.7% | -0.1502% | 2.0% |  |
| 2021-02-02 | GME@2004-01-02 | GME | 0.00238 | -60.0% | -0.1429% | 1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | -0.10 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **926**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
