# r2_pm10_jump_mom__on

Overnight residual jumps only (the paper's strongest leg).

Family PM, catalogue idea PM10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.19** |
| Sharpe, gross, unsmoothed | -0.05 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.06 / -0.12 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.16 / -0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -235% / 14% / 50% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.66 |
| IC t-stat (Newey-West, 10 lags) | 1.84 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 19% |
| event IC (scored names only), mean / t-stat | 0.0016 / 1.84 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.16 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.14 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | -0.26% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.48% / -0.08% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.19 | 0.50 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.05 | 0.12 |
| residual Sharpe after momentum and reversal | -0.06 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.16 | 0.48 |
| rank IC x 100 | 0.14 | 0.16 |
| IC t-stat | 1.84 | 1.92 |
| P&L t-stat, gross, unsmoothed | -0.16 | 0.38 |
| Sharpe, gross, best-net half-life | 0.19 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | 0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.42 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.19 | **-0.06** | 0.26 | -0.01 | 0.40 |
| unsmoothed (h0) | -0.05 | -0.12 | 0.15 | -0.06 | 0.21 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.12 | 0.13 | -0.02 | 0.02 | 0.05 | 0.61 | -0.03 | 0.17 | 0.18 | -0.17 | -0.20 | -0.21 | -0.12 | 0.15 | 0.42 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.83 | -0.05 | -1.29% | 0.96% | 7.6% |
| 2 | -0.72 | -0.12 | -1.13% | 0.70% | 5.6% |
| 5 | -0.64 | -0.11 | -1.02% | 0.60% | 4.7% |
| 10 | -0.51 | -0.03 | -0.83% | 0.52% | 4.2% |
| 20 | -0.35 | 0.07 | -0.59% | 0.46% | 3.6% |
| 40 | -0.20 | 0.16 | -0.35% | 0.40% | 3.1% |
| 60 | -0.14 | 0.19 | -0.26% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.13 | 0.13 | 0.11 | 0.11 | 0.10 | 0.12 | 0.12 | 0.10 | 0.10 | 0.10 | 0.11 | 0.12 | 0.12 | 0.13 | 0.12 | 0.13 | 0.14 | 0.16 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | -0.16 | -0.50 | 0.15 | -0.67 | -0.16 | -0.50 |
| 2013 | 0.32 | 1.38 | 0.97 | 1.66 | 0.72 | 1.38 | 0.97 |
| 2014 | 0.32 | -0.68 | -1.04 | 0.61 | -0.26 | -0.68 | -1.04 |
| 2015 | 0.50 | 0.30 | 0.01 | 0.54 | -0.25 | 0.30 | 0.01 |
| 2016 | -0.13 | -2.49 | -2.84 | -1.59 | -2.38 | -2.49 | -2.84 |
| 2017 | 0.30 | 0.98 | 0.66 | 0.89 | -0.03 | 0.98 | 0.66 |
| 2018 | -0.04 | 0.39 | 0.05 | -0.65 | -1.50 | 0.39 | 0.05 |
| 2019 | -0.34 | -0.68 | -1.00 | -1.09 | -1.85 | -0.68 | -1.00 |
| 2020 | -0.23 | -0.26 | -0.57 | -1.35 | -1.96 | -0.26 | -0.57 |
| 2021 | 0.55 | 2.97 | 2.66 | 1.24 | 0.55 | 2.97 | 2.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.19

- Top 1% of name-days: -235% of the gross P&L (14% of the absolute contributions); top 10 names: 50%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.29% against 0.35%).
- Against the market: long side 0.48% a year (Sharpe 0.41), short side -0.08% (Sharpe -0.08; positive = its names lagged the market); long share 120%. Raw: long 8.29%, short -7.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.05% | 0.05 | 0.33 |
| mid | 16% | 0.06% | 0.05 | 0.34 |
| high | 71% | 0.25% | 0.26 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.085% | 23.9% | 2285 |
| ICPT@2004-01-02 | ICPT | -0.063% | -17.9% | 2014 |
| MRNA@2018-12-07 | MRNA | 0.049% | 13.8% | 525 |
| NVAX@2004-01-02 | NVAX | 0.046% | 12.9% | 985 |
| DFNS@2020-03-23 | IRNT | -0.035% | -10.0% | 42 |
| CRC@2014-12-01 | CRC | -0.034% | -9.6% | 943 |
| OMI@2004-01-02 | OMI | 0.033% | 9.5% | 2367 |
| INHX@2004-06-04 |  | 0.033% | 9.4% | 40 |
| FLGT@2016-09-29 | FLGT | 0.033% | 9.2% | 442 |
| MSTR@2004-01-02 | MSTR | 0.031% | 8.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00207 | 281.1% | -0.5812% | -16.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00254 | 199.7% | 0.5064% | 14.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00224 | 140.1% | 0.3134% | 8.9% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | 0.00337 | 61.9% | 0.2084% | 5.9% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00255 | 76.3% | 0.1947% | 5.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00178 | 103.9% | 0.1852% | 5.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00133 | 130.0% | -0.1735% | -4.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00179 | 95.2% | 0.1705% | 4.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00111 | 145.0% | 0.1606% | 4.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00105 | 151.2% | 0.1585% | 4.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.05

- Top 1% of name-days: 937% of the gross P&L (13% of the absolute contributions); top 10 names: -97%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.17% against -0.08%).
- Against the market: long side 0.29% a year (Sharpe 0.32), short side -0.36% (Sharpe -0.36; positive = its names lagged the market); long share -403%. Raw: long 8.12%, short -8.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -333% | 0.28% | 0.36 | 0.32 |
| mid | 225% | -0.19% | -0.22 | 0.34 |
| high | 208% | -0.18% | -0.21 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.065% | -77.0% | 2285 |
| PBYI@2012-10-19 | PBYI | -0.043% | 51.2% | 1972 |
| TDSC@2004-01-02 | DDD | 0.040% | -47.0% | 2434 |
| NCLH@2013-01-18 | NCLH | 0.036% | -42.9% | 2014 |
| ICPT@2004-01-02 | ICPT | -0.036% | 42.8% | 2014 |
| APA@2004-01-02 | APA | -0.034% | 40.5% | 2496 |
| VSTO@2015-02-10 | VSTO | -0.030% | 35.8% | 1491 |
| BWS@2004-01-02 | CAL | 0.029% | -34.3% | 2517 |
| SSYS@2004-01-02 | SSYS | 0.028% | -33.2% | 2517 |
| IHP@2004-01-02 | DIN | 0.027% | -32.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00118 | 281.1% | -0.3327% | 39.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00298 | 103.9% | 0.3093% | -36.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00151 | 199.7% | 0.3007% | -35.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00088 | 295.4% | -0.2609% | 30.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00152 | 151.2% | 0.2302% | -27.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00127 | 140.1% | 0.1781% | -21.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00092 | 171.6% | 0.1577% | -18.7% |  |
| 2021-02-02 | GME@2004-01-02 | GME | 0.00259 | -60.0% | -0.1554% | 18.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00105 | 146.0% | 0.1532% | -18.2% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00167 | -85.4% | 0.1422% | -16.9% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.22 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **744**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
