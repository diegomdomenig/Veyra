# r2_pa3_voltime_resid_s__dflip

PA3 (trading time, cap 3) after calm sessions, its mirror (heavy days count more) after above-norm residual dispersion (PA83).

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.16** |
| Sharpe, gross, unsmoothed | 1.08 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.91 / 0.79 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.22 / 1.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 69% / 12% / 12% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.40 |
| IC t-stat (Newey-West, 10 lags) | 1.13 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0009 / 1.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.98 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.94 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.47 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | 0.36% |
| daily turnover | 6.8% |
| cost-model cost a year | 2.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.79% / 0.69% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.16 | 0.78 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.08 | 0.76 |
| residual Sharpe after momentum and reversal | 0.91 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 1.22 | 0.83 |
| rank IC x 100 | 0.09 | 0.05 |
| IC t-stat | 1.13 | 0.54 |
| P&L t-stat, gross, unsmoothed | 2.98 | 2.16 |
| Sharpe, gross, best-net half-life | 0.94 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.11 |
| best-net half-life | 40 | 60 |
| style R² | 0.13 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.16 | **0.91** | 0.01 | 0.18 | 0.21 |
| unsmoothed (h0) | 1.08 | 0.79 | 0.01 | 0.22 | 0.27 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.20 | 0.02 | -0.03 | 0.01 | 0.15 | -0.13 | -0.20 | 0.02 | -0.22 | 0.08 | 0.09 | 0.07 | 0.03 | -0.01 | 0.13 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.98 | 1.08 | -3.08% | 4.52% | 35.8% |
| 2 | -0.47 | 1.16 | -0.68% | 2.14% | 17.0% |
| 5 | -0.08 | 1.15 | -0.12% | 1.51% | 12.0% |
| 10 | 0.07 | 1.09 | 0.10% | 1.21% | 9.6% |
| 20 | 0.18 | 1.04 | 0.26% | 1.01% | 8.0% |
| 40 | 0.23 | 0.94 | 0.36% | 0.86% | 6.8% |
| 60 | 0.23 | 0.85 | 0.38% | 0.78% | 6.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.08 | 0.08 | 0.09 | 0.09 | 0.09 | 0.11 | 0.10 | 0.08 | 0.09 | 0.12 | 0.07 | 0.10 | 0.04 | 0.04 | 0.06 | 0.03 | -0.02 | 0.01 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 1.01 | -1.29 | 1.09 | -3.55 | 2.01 | 1.21 |
| 2013 | 0.08 | -0.06 | -2.81 | 0.42 | -5.14 | -0.17 | -1.13 |
| 2014 | 0.19 | 0.50 | -1.38 | 0.82 | -2.84 | -1.13 | -1.79 |
| 2015 | 0.18 | 0.68 | -1.28 | 0.98 | -3.00 | -0.47 | -1.27 |
| 2016 | -0.26 | -0.35 | -2.02 | -0.85 | -4.18 | 1.32 | 0.50 |
| 2017 | 0.39 | 1.62 | -0.66 | 1.47 | -3.26 | 2.69 | 1.73 |
| 2018 | 0.19 | 2.04 | 0.11 | 2.34 | -1.45 | -0.84 | -1.62 |
| 2019 | -0.41 | -0.52 | -2.69 | -0.76 | -4.93 | 1.30 | 0.53 |
| 2020 | 0.29 | 2.02 | 1.14 | 1.90 | 0.38 | 2.25 | 1.74 |
| 2021 | 0.18 | 3.24 | 1.96 | 2.57 | 0.12 | 2.02 | 1.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.16

- Top 1% of name-days: 69% of the gross P&L (12% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 1.22 (return a year 1.75% against 1.71%).
- Against the market: long side 0.92% a year (Sharpe 1.14), short side 0.80% (Sharpe 1.01; positive = its names lagged the market); long share 53%. Raw: long 8.76%, short -7.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.53% | 0.67 | 0.34 |
| mid | 36% | 0.61% | 0.78 | 0.33 |
| high | 33% | 0.56% | 0.76 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.047% | 2.7% | 2051 |
| NVAX@2004-01-02 | NVAX | 0.035% | 2.1% | 985 |
| SMTC@2004-01-02 | SMTC | 0.031% | 1.8% | 2502 |
| VECO@2004-01-02 | VECO | 0.030% | 1.8% | 2517 |
| TEX@2004-01-02 | TEX | 0.029% | 1.7% | 2513 |
| SPWRA@2008-09-30 | SPWR | 0.028% | 1.6% | 2324 |
| VRX@2004-01-02 | BHC | -0.028% | -1.6% | 2492 |
| ASF@2004-01-02 | NSP | -0.028% | -1.6% | 2517 |
| HRTX@2014-01-23 | HRTX | 0.027% | 1.6% | 1616 |
| MOV@2004-01-02 | MOV | 0.027% | 1.6% | 2507 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00099 | 281.1% | -0.2794% | -1.6% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00075 | 229.0% | -0.1712% | -1.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00100 | 151.2% | -0.1516% | -0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00085 | 171.6% | 0.1456% | 0.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00106 | 119.6% | 0.1274% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00097 | 130.4% | 0.1266% | 0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00071 | 170.8% | 0.1218% | 0.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00103 | 112.2% | -0.1156% | -0.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00099 | 108.0% | -0.1066% | -0.6% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00111 | 92.6% | -0.1027% | -0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.08

- Top 1% of name-days: 68% of the gross P&L (11% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 1.14 (return a year 1.73% against 1.68%).
- Against the market: long side 0.90% a year (Sharpe 1.08), short side 0.79% (Sharpe 0.93; positive = its names lagged the market); long share 53%. Raw: long 8.75%, short -7.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.66% | 0.82 | 0.34 |
| mid | 24% | 0.40% | 0.49 | 0.33 |
| high | 37% | 0.62% | 0.82 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.046% | 2.7% | 2035 |
| VECO@2004-01-02 | VECO | 0.035% | 2.1% | 2496 |
| TEX@2004-01-02 | TEX | 0.034% | 2.0% | 2489 |
| NVAX@2004-01-02 | NVAX | 0.033% | 2.0% | 976 |
| ADS@2004-01-02 | ADS | -0.032% | -1.9% | 2508 |
| MOV@2004-01-02 | MOV | 0.032% | 1.9% | 2491 |
| ASF@2004-01-02 | NSP | -0.030% | -1.8% | 2500 |
| SPWRA@2008-09-30 | SPWR | 0.029% | 1.7% | 2305 |
| HRTX@2014-01-23 | HRTX | 0.028% | 1.7% | 1605 |
| BTE@2006-03-27 | BTE | -0.027% | -1.6% | 940 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00094 | 281.1% | -0.2634% | -1.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00059 | 295.4% | 0.1730% | 1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00092 | 170.8% | 0.1571% | 0.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00093 | 168.1% | 0.1565% | 0.9% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00063 | 229.0% | -0.1435% | -0.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00098 | 130.4% | 0.1273% | 0.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00103 | 119.6% | 0.1227% | 0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00083 | 145.0% | 0.1199% | 0.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00079 | 151.2% | -0.1196% | -0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00066 | 171.6% | 0.1134% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.04 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **3,278**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
