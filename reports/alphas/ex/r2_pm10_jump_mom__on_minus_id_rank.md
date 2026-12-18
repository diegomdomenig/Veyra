# r2_pm10_jump_mom__on_minus_id_rank

Overnight jump sum minus open-to-close jump sum, ranked.

Family PM, catalogue idea PM10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.25** |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.04 / -0.13 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.29 / 0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -261% / 12% / 0% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 1.28 |
| IC t-stat (Newey-West, 10 lags) | 3.84 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 10% |
| event IC (scored names only), mean / t-stat | 0.0024 / 3.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.55 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.63 |
| annual return, net of 5 bps | -0.29% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / -0.05% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.25 | 0.64 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | 0.18 | 0.30 |
| residual Sharpe after momentum and reversal | 0.04 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | 0.66 |
| rank IC x 100 | 0.23 | 0.24 |
| IC t-stat | 3.84 | 3.35 |
| P&L t-stat, gross, unsmoothed | 0.55 | 1.01 |
| Sharpe, gross, best-net half-life | 0.23 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | 0.31 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.25 | **0.04** | 0.11 | 0.03 | 0.14 |
| unsmoothed (h0) | 0.18 | -0.13 | 0.08 | 0.09 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.05 | 0.04 | -0.03 | 0.03 | 0.04 | 0.38 | -0.12 | 0.13 | 0.13 | -0.09 | -0.08 | -0.03 | -0.02 | 0.12 | 0.19 | -0.63 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.75 | 0.18 | -0.98% | 0.96% | 7.7% |
| 2 | -0.63 | 0.10 | -0.81% | 0.69% | 5.5% |
| 5 | -0.56 | 0.08 | -0.73% | 0.58% | 4.6% |
| 10 | -0.45 | 0.13 | -0.60% | 0.51% | 4.1% |
| 20 | -0.32 | 0.20 | -0.43% | 0.45% | 3.6% |
| 40 | -0.22 | 0.25 | -0.30% | 0.39% | 3.1% |
| 60 | -0.20 | 0.23 | -0.29% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.21 | 0.22 | 0.19 | 0.19 | 0.18 | 0.18 | 0.17 | 0.16 | 0.16 | 0.16 | 0.17 | 0.18 | 0.18 | 0.19 | 0.19 | 0.19 | 0.19 | 0.20 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | -0.26 | -0.78 | 0.88 | -0.29 | -0.35 | -0.82 |
| 2013 | 0.20 | 0.65 | 0.04 | 0.60 | -0.70 | 0.68 | 0.12 |
| 2014 | 0.31 | -1.09 | -1.67 | 0.15 | -1.04 | -1.11 | -1.63 |
| 2015 | 0.53 | 0.63 | 0.15 | 0.93 | -0.19 | 0.68 | 0.25 |
| 2016 | 0.21 | -1.28 | -1.74 | -0.65 | -1.60 | -1.54 | -1.96 |
| 2017 | 0.37 | 1.15 | 0.68 | 0.65 | -0.46 | 1.15 | 0.73 |
| 2018 | -0.03 | 0.14 | -0.39 | -0.74 | -1.81 | 0.33 | -0.16 |
| 2019 | -0.18 | -0.69 | -1.15 | -1.00 | -1.99 | -0.57 | -1.00 |
| 2020 | 0.03 | 0.04 | -0.31 | 0.03 | -0.56 | -0.12 | -0.47 |
| 2021 | 0.58 | 3.20 | 2.71 | 1.49 | 0.51 | 3.20 | 2.75 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.25

- Top 1% of name-days: -261% of the gross P&L (12% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.38% against 0.34%).
- Against the market: long side 0.40% a year (Sharpe 0.49), short side -0.03% (Sharpe -0.04; positive = its names lagged the market); long share 109%. Raw: long 8.25%, short -7.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.11% | 0.14 | 0.33 |
| mid | 28% | 0.09% | 0.12 | 0.34 |
| high | 41% | 0.14% | 0.19 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.038% | 11.2% | 985 |
| ICPT@2012-10-11 | ICPT | -0.037% | -10.9% | 2014 |
| MRNA@2018-12-07 | MRNA | 0.036% | 10.6% | 525 |
| CRC@2014-12-01 | CRC | -0.032% | -9.6% | 943 |
| TDSC@2004-01-02 | DDD | 0.031% | 9.2% | 2434 |
| PBYI@2012-10-19 | PBYI | -0.031% | -9.1% | 1951 |
| BE@2018-07-25 | BE | -0.030% | -8.9% | 547 |
| REGI@2012-01-19 | REGI | -0.027% | -8.1% | 2098 |
| SKYW@2004-01-02 | SKYW | 0.026% | 7.8% | 2517 |
| BCEI@2011-12-15 |  | 0.026% | 7.7% | 1590 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00121 | 281.1% | -0.3413% | -10.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00125 | 199.7% | 0.2494% | 7.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00102 | 151.2% | 0.1548% | 4.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00064 | 230.9% | -0.1488% | -4.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00109 | 130.0% | -0.1414% | -4.2% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00141 | -91.8% | -0.1292% | -3.8% | yes |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00086 | 146.0% | 0.1260% | 3.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00080 | 140.1% | 0.1116% | 3.3% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00128 | 85.8% | -0.1098% | -3.3% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00114 | 95.9% | 0.1095% | 3.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.18

- Top 1% of name-days: -362% of the gross P&L (11% of the absolute contributions); top 10 names: 39%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.26% against 0.24%).
- Against the market: long side 0.19% a year (Sharpe 0.25), short side 0.06% (Sharpe 0.07; positive = its names lagged the market); long share 78%. Raw: long 8.06%, short -7.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 91% | 0.21% | 0.29 | 0.33 |
| mid | -4% | -0.01% | -0.01 | 0.34 |
| high | 13% | 0.03% | 0.05 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.045% | -19.1% | 1951 |
| TDSC@2004-01-02 | DDD | 0.034% | 14.5% | 2434 |
| ICPT@2012-10-11 | ICPT | -0.031% | -13.0% | 2014 |
| CLB@2004-01-02 | CLB | 0.030% | 12.5% | 2517 |
| GME@2004-01-02 | GME | 0.028% | 12.0% | 2285 |
| SPR@2006-11-21 | SPR | 0.027% | 11.3% | 2517 |
| MELI@2007-08-10 | MELI | 0.025% | 10.7% | 2517 |
| NCLH@2013-01-18 | NCLH | 0.024% | 10.3% | 2014 |
| BOOT@2014-10-30 | BOOT | 0.024% | 10.0% | 1471 |
| PETD@2004-01-02 | PDCE | -0.023% | -9.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00077 | 295.4% | -0.2269% | -9.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00074 | 281.1% | -0.2093% | -8.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00083 | 199.7% | 0.1659% | 7.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00151 | 103.9% | 0.1572% | 6.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00097 | 151.2% | 0.1467% | 6.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00082 | 171.6% | 0.1406% | 5.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00061 | 230.9% | -0.1400% | -5.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00070 | 168.1% | -0.1174% | -5.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00092 | 121.7% | 0.1114% | 4.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00076 | 130.4% | -0.0986% | -4.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.31 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **6,610**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
