# r2_pm10_jump_mom

Sum of 3-sigma residual jumps over t-63..t-3, over residual vol (main).

Family PM, catalogue idea PM10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.26** |
| Sharpe, gross, unsmoothed | -0.14 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.04 / 0.02 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.15 / -0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 5% / 15% / 60% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.26 |
| IC t-stat (Newey-West, 10 lags) | -0.70 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 32% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.39 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.00 |
| Sharpe, net, traded one session later | -0.00 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | 0.00% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.41% / 0.27% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.16 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.14 | -0.24 |
| residual Sharpe after momentum and reversal | 0.04 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.15 | 0.09 |
| rank IC x 100 | -0.07 | -0.03 |
| IC t-stat | -0.70 | -0.25 |
| P&L t-stat, gross, unsmoothed | -0.39 | -0.71 |
| Sharpe, gross, best-net half-life | 0.26 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 | -0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.63 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.26 | **0.04** | 0.41 | -0.05 | 0.60 |
| unsmoothed (h0) | -0.14 | 0.02 | 0.21 | -0.25 | 0.34 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.16 | 0.19 | -0.01 | -0.01 | 0.02 | 0.74 | 0.06 | 0.21 | 0.18 | -0.24 | -0.30 | -0.32 | -0.15 | 0.17 | 0.63 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.68 | -0.14 | -1.55% | 0.99% | 7.8% |
| 2 | -0.59 | -0.15 | -1.31% | 0.72% | 5.7% |
| 5 | -0.53 | -0.13 | -1.13% | 0.61% | 4.8% |
| 10 | -0.40 | -0.03 | -0.86% | 0.54% | 4.3% |
| 20 | -0.24 | 0.08 | -0.54% | 0.47% | 3.7% |
| 40 | -0.07 | 0.22 | -0.16% | 0.41% | 3.3% |
| 60 | 0.00 | 0.26 | 0.00% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.07 | -0.08 | -0.08 | -0.09 | -0.09 | -0.08 | -0.05 | -0.07 | -0.05 | -0.04 | -0.04 | -0.04 | -0.05 | -0.05 | -0.05 | -0.04 | -0.01 | 0.02 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | 0.36 | 0.09 | -0.28 | -0.94 | 0.36 | 0.09 |
| 2013 | 0.22 | 1.24 | 0.88 | 1.40 | 0.59 | 1.24 | 0.88 |
| 2014 | 0.01 | 0.55 | 0.23 | 0.61 | 0.02 | 0.55 | 0.23 |
| 2015 | 0.20 | -0.02 | -0.25 | 0.36 | -0.24 | -0.02 | -0.25 |
| 2016 | -0.43 | -2.00 | -2.31 | -1.17 | -1.87 | -2.00 | -2.31 |
| 2017 | 0.04 | 0.89 | 0.63 | 0.91 | 0.20 | 0.89 | 0.63 |
| 2018 | 0.05 | 0.65 | 0.39 | 0.18 | -0.52 | 0.65 | 0.39 |
| 2019 | -0.53 | -0.61 | -0.88 | -0.95 | -1.65 | -0.61 | -0.88 |
| 2020 | -0.31 | -0.01 | -0.22 | -1.00 | -1.33 | -0.01 | -0.22 |
| 2021 | 0.13 | 1.69 | 1.44 | 0.04 | -0.51 | 1.69 | 1.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.26

- Top 1% of name-days: 5% of the gross P&L (15% of the absolute contributions); top 10 names: 60%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.36% against 0.63%).
- Against the market: long side 0.41% a year (Sharpe 0.27), short side 0.27% (Sharpe 0.21; positive = its names lagged the market); long share 60%. Raw: long 8.21%, short -7.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.12% | 0.13 | 0.33 |
| mid | 52% | 0.33% | 0.27 | 0.34 |
| high | 29% | 0.19% | 0.14 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.128% | 20.3% | 2285 |
| PRTA@2012-12-21 | PRTA | 0.062% | 9.7% | 1932 |
| INHX@2004-06-04 |  | 0.060% | 9.5% | 40 |
| AVII@2004-01-02 | SRPT | 0.047% | 7.5% | 2328 |
| OMI@2004-01-02 | OMI | 0.045% | 7.1% | 2367 |
| PBYI@2012-10-19 | PBYI | -0.044% | -6.9% | 1972 |
| MSTR@2004-01-02 | MSTR | 0.043% | 6.8% | 2517 |
| DFNS@2020-03-23 | IRNT | -0.040% | -6.3% | 42 |
| MARA@2014-07-28 | MARA | 0.040% | 6.3% | 251 |
| MAXR@2017-10-10 | MAXR | 0.038% | 6.1% | 756 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00356 | 199.7% | 0.7108% | 11.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00408 | 140.1% | 0.5721% | 9.0% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00378 | 85.8% | 0.3245% | 5.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00248 | 103.9% | 0.2580% | 4.1% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | 0.00396 | 61.9% | 0.2451% | 3.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00174 | 134.8% | 0.2342% | 3.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00072 | 295.4% | -0.2120% | -3.4% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00306 | 61.9% | 0.1893% | 3.0% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00217 | 86.9% | 0.1883% | 3.0% |  |
| 2021-03-25 | GME@2004-01-02 | GME | 0.00330 | 52.7% | 0.1738% | 2.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.14

- Top 1% of name-days: 55% of the gross P&L (14% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe -0.24 (return a year -0.53% against -0.32%).
- Against the market: long side -0.08% a year (Sharpe -0.06), short side -0.23% (Sharpe -0.16; positive = its names lagged the market); long share 26%. Raw: long 7.75%, short -8.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -42% | 0.13% | 0.14 | 0.32 |
| mid | 25% | -0.08% | -0.08 | 0.34 |
| high | 117% | -0.37% | -0.33 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.083% | -26.2% | 2285 |
| CD@2004-01-02 | CAR | -0.039% | 12.4% | 2517 |
| IRTC@2016-10-20 | IRTC | 0.039% | -12.3% | 1048 |
| INHX@2004-06-04 |  | 0.039% | -12.2% | 40 |
| APA@2004-01-02 | APA | -0.039% | 12.1% | 2496 |
| FLGT@2016-09-29 | FLGT | -0.038% | 12.0% | 442 |
| CZR@2004-01-06 | CZR | -0.037% | 11.8% | 2162 |
| DXPE@2004-01-02 | DXPE | -0.033% | 10.4% | 2161 |
| PTCT@2013-06-20 | PTCT | -0.032% | 10.2% | 1826 |
| PTLA@2013-05-22 |  | 0.032% | -10.1% | 1442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00199 | 199.7% | 0.3983% | -12.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00263 | 140.1% | 0.3692% | -11.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00295 | 103.9% | 0.3064% | -9.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00079 | 295.4% | -0.2322% | 7.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00124 | 170.8% | -0.2110% | 6.6% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00243 | 85.8% | 0.2087% | -6.6% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | 0.00085 | 229.0% | 0.1948% | -6.1% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00196 | -92.8% | 0.1814% | -5.7% | yes |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00120 | 134.8% | 0.1613% | -5.1% |  |
| 2021-02-02 | GME@2004-01-02 | GME | 0.00256 | -60.0% | -0.1535% | 4.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | -0.02 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **590**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
