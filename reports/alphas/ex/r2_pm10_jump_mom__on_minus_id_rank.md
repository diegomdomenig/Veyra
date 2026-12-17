# r2_pm10_jump_mom__on_minus_id_rank

Overnight jump sum minus open-to-close jump sum, ranked.

Family PM, catalogue idea PM10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.20** |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.02 / -0.09 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.25 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -329% / 12% / 1% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 1.32 |
| IC t-stat (Newey-West, 10 lags) | 4.01 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 10% |
| event IC (scored names only), mean / t-stat | 0.0025 / 4.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.63 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.26 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.65 |
| annual return, net of 5 bps | -0.34% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.36% / -0.05% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.20 | 0.61 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | 0.20 | 0.32 |
| residual Sharpe after momentum and reversal | 0.02 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.25 | 0.64 |
| rank IC x 100 | 0.24 | 0.25 |
| IC t-stat | 4.01 | 3.54 |
| P&L t-stat, gross, unsmoothed | 0.63 | 1.09 |
| Sharpe, gross, best-net half-life | 0.19 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 | 0.29 |
| best-net half-life | 60 | 60 |
| style R² | 0.17 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.20 | **0.02** | 0.11 | 0.03 | 0.13 |
| unsmoothed (h0) | 0.20 | -0.09 | 0.08 | 0.09 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.04 | 0.01 | -0.03 | 0.04 | 0.04 | 0.36 | -0.12 | 0.13 | 0.12 | -0.06 | -0.06 | -0.03 | -0.05 | 0.11 | 0.17 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.71 | 0.20 | -0.94% | 0.96% | 7.7% |
| 2 | -0.60 | 0.11 | -0.79% | 0.69% | 5.5% |
| 5 | -0.55 | 0.08 | -0.73% | 0.58% | 4.6% |
| 10 | -0.46 | 0.11 | -0.62% | 0.51% | 4.1% |
| 20 | -0.35 | 0.17 | -0.47% | 0.45% | 3.6% |
| 40 | -0.26 | 0.20 | -0.36% | 0.39% | 3.1% |
| 60 | -0.24 | 0.19 | -0.34% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.22 | 0.22 | 0.20 | 0.20 | 0.19 | 0.19 | 0.18 | 0.17 | 0.16 | 0.16 | 0.18 | 0.18 | 0.18 | 0.20 | 0.19 | 0.19 | 0.19 | 0.19 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | -0.37 | -0.89 | 0.77 | -0.40 | -0.48 | -0.96 |
| 2013 | 0.25 | 0.87 | 0.28 | 1.06 | -0.24 | 0.87 | 0.32 |
| 2014 | 0.34 | -0.95 | -1.50 | 0.43 | -0.74 | -0.96 | -1.46 |
| 2015 | 0.54 | 0.49 | 0.01 | 1.01 | -0.12 | 0.56 | 0.12 |
| 2016 | 0.20 | -1.37 | -1.82 | -0.72 | -1.66 | -1.60 | -2.02 |
| 2017 | 0.36 | 1.11 | 0.65 | 0.62 | -0.46 | 1.14 | 0.72 |
| 2018 | -0.04 | 0.04 | -0.50 | -0.89 | -1.98 | 0.24 | -0.26 |
| 2019 | -0.16 | -0.68 | -1.14 | -0.94 | -1.93 | -0.59 | -1.02 |
| 2020 | 0.02 | -0.12 | -0.47 | -0.05 | -0.61 | -0.25 | -0.59 |
| 2021 | 0.65 | 3.12 | 2.65 | 1.52 | 0.56 | 3.07 | 2.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.20

- Top 1% of name-days: -329% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.34% against 0.28%).
- Against the market: long side 0.36% a year (Sharpe 0.45), short side -0.05% (Sharpe -0.06; positive = its names lagged the market); long share 116%. Raw: long 8.18%, short -7.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 0.16% | 0.21 | 0.33 |
| mid | -20% | -0.06% | -0.07 | 0.34 |
| high | 62% | 0.17% | 0.24 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.037% | 13.0% | 985 |
| ICPT@2004-01-02 | ICPT | -0.036% | -12.8% | 2014 |
| MRNA@2018-12-07 | MRNA | 0.035% | 12.5% | 525 |
| CRC@2014-12-01 | CRC | -0.032% | -11.3% | 943 |
| BE@2018-07-25 | BE | -0.031% | -11.1% | 547 |
| TDSC@2004-01-02 | DDD | 0.030% | 10.8% | 2434 |
| REGI@2012-01-19 | REGI | -0.027% | -9.7% | 2120 |
| SKYW@2004-01-02 | SKYW | 0.027% | 9.4% | 2517 |
| FOSL@2004-01-02 | FOSL | 0.026% | 9.2% | 2053 |
| BLNK@2018-02-14 | BLNK | -0.026% | -9.1% | 336 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00120 | 281.1% | -0.3359% | -11.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00137 | 199.7% | 0.2738% | 9.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00103 | 151.2% | 0.1554% | 5.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00064 | 230.9% | -0.1481% | -5.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00109 | 130.0% | -0.1421% | -5.0% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00140 | -91.8% | -0.1289% | -4.6% | yes |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00091 | 140.1% | 0.1274% | 4.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00086 | 146.0% | 0.1258% | 4.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00066 | 170.8% | -0.1126% | -4.0% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00130 | 85.8% | -0.1115% | -4.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.20

- Top 1% of name-days: -312% of the gross P&L (11% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.29% against 0.27%).
- Against the market: long side 0.23% a year (Sharpe 0.29), short side 0.05% (Sharpe 0.07; positive = its names lagged the market); long share 81%. Raw: long 8.06%, short -7.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 111% | 0.30% | 0.38 | 0.33 |
| mid | -16% | -0.04% | -0.06 | 0.34 |
| high | 5% | 0.01% | 0.02 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.038% | -13.9% | 1972 |
| TDSC@2004-01-02 | DDD | 0.033% | 12.1% | 2434 |
| ICPT@2004-01-02 | ICPT | -0.031% | -11.4% | 2014 |
| CLB@2004-01-02 | CLB | 0.029% | 10.6% | 2517 |
| GME@2004-01-02 | GME | 0.028% | 10.3% | 2285 |
| SPR@2006-11-21 | SPR | 0.027% | 9.9% | 2517 |
| PETD@2004-01-02 | PDCE | -0.026% | -9.6% | 2517 |
| MELI@2007-08-10 | MELI | 0.026% | 9.4% | 2517 |
| NCLH@2013-01-18 | NCLH | 0.024% | 8.8% | 2014 |
| MGNX@2013-10-10 | MGNX | -0.024% | -8.7% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00078 | 295.4% | -0.2306% | -8.5% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00074 | 281.1% | -0.2084% | -7.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00090 | 199.7% | 0.1800% | 6.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00152 | 103.9% | 0.1578% | 5.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00101 | 151.2% | 0.1532% | 5.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00083 | 171.6% | 0.1424% | 5.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00060 | 230.9% | -0.1393% | -5.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00073 | 168.1% | -0.1222% | -4.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00090 | 121.7% | 0.1099% | 4.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00077 | 130.4% | -0.0998% | -3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.31 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **772**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
