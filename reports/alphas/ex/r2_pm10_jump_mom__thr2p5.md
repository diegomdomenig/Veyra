# r2_pm10_jump_mom__thr2p5

Lower jump threshold: 2.5 sigma.

Family PM, catalogue idea PM10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.17** |
| Sharpe, gross, unsmoothed | -0.36 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.10 / -0.20 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.06 / -0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 27% / 14% / 83% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.50 |
| IC t-stat (Newey-West, 10 lags) | -1.35 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 16% |
| event IC (scored names only), mean / t-stat | -0.0016 / -1.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.00 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | -0.19% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.37% / 0.12% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.17 | 0.08 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.36 | -0.37 |
| residual Sharpe after momentum and reversal | -0.10 | 0.05 |
| Sharpe, gross, returns clipped at ±30% | 0.06 | 0.02 |
| rank IC x 100 | -0.14 | -0.09 |
| IC t-stat | -1.35 | -0.75 |
| P&L t-stat, gross, unsmoothed | -1.00 | -1.12 |
| Sharpe, gross, best-net half-life | 0.17 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | -0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.65 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.17 | **-0.10** | 0.44 | -0.05 | 0.62 |
| unsmoothed (h0) | -0.36 | -0.20 | 0.21 | -0.28 | 0.35 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.16 | 0.20 | -0.00 | -0.02 | -0.00 | 0.74 | 0.06 | 0.19 | 0.21 | -0.28 | -0.31 | -0.31 | -0.28 | 0.14 | 0.65 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.90 | -0.36 | -2.17% | 1.07% | 8.5% |
| 2 | -0.79 | -0.35 | -1.81% | 0.75% | 6.0% |
| 5 | -0.70 | -0.31 | -1.57% | 0.63% | 5.0% |
| 10 | -0.56 | -0.20 | -1.25% | 0.55% | 4.3% |
| 20 | -0.38 | -0.06 | -0.86% | 0.47% | 3.8% |
| 40 | -0.17 | 0.10 | -0.42% | 0.41% | 3.3% |
| 60 | -0.08 | 0.17 | -0.19% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.15 | -0.15 | -0.14 | -0.15 | -0.15 | -0.13 | -0.11 | -0.11 | -0.09 | -0.08 | -0.08 | -0.08 | -0.09 | -0.10 | -0.09 | -0.08 | -0.05 | -0.00 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | 0.15 | -0.12 | -0.41 | -1.09 | 0.15 | -0.12 |
| 2013 | 0.12 | 1.00 | 0.66 | 1.03 | 0.19 | 1.00 | 0.66 |
| 2014 | -0.01 | 0.45 | 0.14 | 0.65 | 0.04 | 0.45 | 0.14 |
| 2015 | 0.23 | 0.20 | -0.01 | 0.25 | -0.36 | 0.20 | -0.01 |
| 2016 | -0.64 | -2.12 | -2.43 | -1.71 | -2.46 | -2.12 | -2.43 |
| 2017 | 0.01 | 0.63 | 0.37 | 0.60 | -0.11 | 0.63 | 0.37 |
| 2018 | 0.00 | 0.48 | 0.23 | 0.09 | -0.69 | 0.48 | 0.23 |
| 2019 | -0.59 | -0.43 | -0.69 | -1.32 | -2.04 | -0.43 | -0.69 |
| 2020 | -0.38 | -0.28 | -0.48 | -1.24 | -1.57 | -0.28 | -0.48 |
| 2021 | -0.05 | 1.78 | 1.54 | -0.25 | -0.84 | 1.78 | 1.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.17

- Top 1% of name-days: 27% of the gross P&L (14% of the absolute contributions); top 10 names: 83%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.16% against 0.44%).
- Against the market: long side 0.37% a year (Sharpe 0.24), short side 0.12% (Sharpe 0.09; positive = its names lagged the market); long share 76%. Raw: long 8.20%, short -7.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 0.20% | 0.22 | 0.33 |
| mid | 49% | 0.22% | 0.18 | 0.34 |
| high | 5% | 0.02% | 0.02 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.128% | 28.9% | 2285 |
| PRTA@2012-12-21 | PRTA | 0.058% | 13.0% | 1911 |
| INHX@2004-06-04 |  | 0.052% | 11.8% | 40 |
| BLNK@2018-02-14 | BLNK | 0.046% | 10.5% | 336 |
| MSTR@2004-01-02 | MSTR | 0.044% | 9.9% | 2517 |
| PLUG@2004-01-02 | PLUG | 0.040% | 9.1% | 442 |
| DVAX@2004-02-19 | DVAX | -0.039% | -8.9% | 1029 |
| MAXR@2017-10-10 | MAXR | 0.038% | 8.6% | 756 |
| AVII@2004-01-02 | SRPT | 0.037% | 8.4% | 2328 |
| PBYI@2012-10-19 | PBYI | -0.037% | -8.4% | 1951 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00327 | 199.7% | 0.6540% | 14.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00353 | 140.1% | 0.4950% | 11.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00206 | 134.8% | 0.2784% | 6.3% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00308 | 85.8% | 0.2646% | 6.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00233 | 103.9% | 0.2421% | 5.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00075 | 295.4% | -0.2226% | -5.0% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | 0.00353 | 61.9% | 0.2186% | 5.0% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00284 | 68.6% | 0.1950% | 4.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00205 | 92.7% | 0.1901% | 4.3% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00290 | 61.9% | 0.1797% | 4.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.36

- Top 1% of name-days: 43% of the gross P&L (14% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe -0.44 (return a year -1.03% against -0.85%).
- Against the market: long side -0.35% a year (Sharpe -0.28), short side -0.50% (Sharpe -0.34; positive = its names lagged the market); long share 42%. Raw: long 7.51%, short -8.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | -0.05% | -0.05 | 0.32 |
| mid | 29% | -0.25% | -0.23 | 0.34 |
| high | 65% | -0.55% | -0.47 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.077% | -9.1% | 2285 |
| DXPE@2004-01-02 | DXPE | -0.040% | 4.7% | 2161 |
| APA@2004-01-02 | APA | -0.039% | 4.6% | 2496 |
| IRTC@2016-10-20 | IRTC | 0.036% | -4.3% | 1048 |
| FLGT@2016-09-29 | FLGT | -0.033% | 3.8% | 442 |
| SYNA@2004-01-02 | SYNA | 0.032% | -3.7% | 2517 |
| MSTR@2004-01-02 | MSTR | 0.032% | -3.7% | 2517 |
| PTLA@2013-05-22 |  | 0.031% | -3.6% | 1442 |
| PRTA@2012-12-21 | PRTA | 0.031% | -3.6% | 1911 |
| INHX@2004-06-04 |  | 0.031% | -3.6% | 40 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00180 | 199.7% | 0.3588% | -4.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00209 | 140.1% | 0.2927% | -3.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00068 | 295.4% | -0.2012% | 2.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00147 | 134.8% | 0.1985% | -2.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00177 | 103.9% | 0.1839% | -2.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00177 | -92.8% | 0.1644% | -1.9% | yes |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00184 | 85.8% | 0.1581% | -1.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00122 | 121.7% | -0.1489% | 1.7% |  |
| 2021-02-02 | GME@2004-01-02 | GME | 0.00237 | -60.0% | -0.1425% | 1.7% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00160 | 87.0% | -0.1392% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | -0.11 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **6,946**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
