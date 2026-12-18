# r2_pa3_voltime_resid_s__dflip

PA3 (trading time, cap 3) after calm sessions, its mirror (heavy days count more) after above-norm residual dispersion (PA83).

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.21** |
| Sharpe, gross, unsmoothed | 1.13 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.96 / 0.83 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.26 / 1.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 67% / 11% / 11% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.39 |
| IC t-stat (Newey-West, 10 lags) | 1.10 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 1.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.98 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.40 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.65 |
| annual return, net of 5 bps | 0.26% |
| daily turnover | 6.8% |
| cost-model cost a year | 2.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.67% / 0.70% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.21 | 0.86 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.13 | 0.85 |
| residual Sharpe after momentum and reversal | 0.96 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 1.26 | 0.91 |
| rank IC x 100 | 0.08 | 0.05 |
| IC t-stat | 1.10 | 0.57 |
| P&L t-stat, gross, unsmoothed | 2.98 | 2.30 |
| Sharpe, gross, best-net half-life | 0.86 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.09 |
| best-net half-life | 40 | 60 |
| style R² | 0.12 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.21 | **0.96** | 0.01 | 0.18 | 0.20 |
| unsmoothed (h0) | 1.13 | 0.83 | 0.01 | 0.23 | 0.31 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.19 | 0.01 | -0.03 | 0.03 | 0.16 | -0.12 | -0.19 | 0.05 | -0.22 | 0.08 | 0.09 | 0.07 | 0.06 | -0.01 | 0.12 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.92 | 1.13 | -2.98% | 4.50% | 35.7% |
| 2 | -0.40 | 1.21 | -0.59% | 2.13% | 16.9% |
| 5 | -0.08 | 1.14 | -0.12% | 1.50% | 11.9% |
| 10 | 0.04 | 1.06 | 0.05% | 1.21% | 9.6% |
| 20 | 0.12 | 0.98 | 0.18% | 1.01% | 8.0% |
| 40 | 0.16 | 0.86 | 0.26% | 0.86% | 6.8% |
| 60 | 0.16 | 0.78 | 0.27% | 0.78% | 6.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.09 | 0.07 | 0.08 | 0.10 | 0.08 | 0.10 | 0.10 | 0.06 | 0.07 | 0.10 | 0.07 | 0.09 | 0.03 | 0.03 | 0.04 | 0.03 | -0.02 | -0.01 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 1.11 | -1.19 | 1.10 | -3.47 | 2.14 | 1.39 |
| 2013 | 0.16 | 0.42 | -2.38 | 0.94 | -4.74 | -0.15 | -1.12 |
| 2014 | 0.14 | 0.13 | -1.78 | 0.55 | -3.16 | -1.06 | -1.73 |
| 2015 | 0.14 | 0.63 | -1.33 | 0.85 | -3.15 | -0.81 | -1.59 |
| 2016 | -0.26 | -0.26 | -2.00 | -0.67 | -4.13 | 1.00 | 0.17 |
| 2017 | 0.40 | 1.88 | -0.41 | 1.72 | -3.05 | 2.74 | 1.77 |
| 2018 | 0.22 | 1.95 | 0.06 | 2.32 | -1.40 | -0.61 | -1.37 |
| 2019 | -0.45 | -0.52 | -2.66 | -0.84 | -4.99 | 1.13 | 0.36 |
| 2020 | 0.31 | 2.28 | 1.42 | 2.17 | 0.70 | 2.01 | 1.51 |
| 2021 | 0.14 | 3.06 | 1.76 | 2.34 | -0.23 | 1.80 | 1.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.21

- Top 1% of name-days: 67% of the gross P&L (11% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 1.26 (return a year 1.82% against 1.78%).
- Against the market: long side 0.92% a year (Sharpe 1.16), short side 0.87% (Sharpe 1.08; positive = its names lagged the market); long share 52%. Raw: long 8.80%, short -7.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.59% | 0.73 | 0.34 |
| mid | 30% | 0.53% | 0.69 | 0.33 |
| high | 37% | 0.66% | 0.93 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.046% | 2.6% | 2054 |
| NVAX@2004-01-02 | NVAX | 0.032% | 1.8% | 983 |
| TEX@2004-01-02 | TEX | 0.030% | 1.7% | 2510 |
| SPWRA@2008-09-30 | SPWR | 0.030% | 1.7% | 2320 |
| VECO@2004-01-02 | VECO | 0.029% | 1.6% | 2517 |
| ASF@2004-01-02 | NSP | -0.028% | -1.6% | 2517 |
| SMTC@2004-01-02 | SMTC | 0.028% | 1.6% | 2512 |
| ICPT@2012-10-11 | ICPT | -0.028% | -1.6% | 2013 |
| GLNG@2004-01-02 | GLNG | 0.026% | 1.5% | 2517 |
| HRTX@2014-01-23 | HRTX | 0.026% | 1.5% | 1616 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00102 | 281.1% | -0.2871% | -1.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00096 | 151.2% | -0.1452% | -0.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00102 | 140.1% | 0.1433% | 0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00082 | 171.6% | 0.1406% | 0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00096 | 130.4% | 0.1252% | 0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00105 | 119.6% | 0.1252% | 0.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00059 | 199.7% | -0.1179% | -0.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00104 | 112.2% | -0.1167% | -0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00062 | 170.8% | 0.1061% | 0.6% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00110 | 92.6% | -0.1021% | -0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.13

- Top 1% of name-days: 66% of the gross P&L (11% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 1.19 (return a year 1.81% against 1.76%).
- Against the market: long side 0.95% a year (Sharpe 1.14), short side 0.82% (Sharpe 0.97; positive = its names lagged the market); long share 54%. Raw: long 8.83%, short -7.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.63% | 0.76 | 0.34 |
| mid | 22% | 0.38% | 0.48 | 0.33 |
| high | 43% | 0.76% | 1.02 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.046% | 2.6% | 2040 |
| TEX@2004-01-02 | TEX | 0.036% | 2.1% | 2491 |
| VECO@2004-01-02 | VECO | 0.033% | 1.9% | 2499 |
| NVAX@2004-01-02 | NVAX | 0.031% | 1.8% | 971 |
| ASF@2004-01-02 | NSP | -0.030% | -1.7% | 2493 |
| SPWRA@2008-09-30 | SPWR | 0.029% | 1.6% | 2296 |
| HRTX@2014-01-23 | HRTX | 0.028% | 1.6% | 1602 |
| MOV@2004-01-02 | MOV | 0.028% | 1.6% | 2491 |
| HZNP@2011-07-28 | HZNP | 0.027% | 1.5% | 1973 |
| TK@2004-01-02 | TK | -0.027% | -1.5% | 1702 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00096 | 281.1% | -0.2702% | -1.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00096 | 168.1% | 0.1621% | 0.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00089 | 170.8% | 0.1523% | 0.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00063 | 199.7% | -0.1261% | -0.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00083 | 151.2% | -0.1253% | -0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00095 | 130.4% | 0.1244% | 0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00103 | 119.6% | 0.1234% | 0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00081 | 134.8% | -0.1096% | -0.6% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00111 | 96.0% | -0.1069% | -0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00062 | 171.6% | 0.1062% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.02 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **9,676**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
