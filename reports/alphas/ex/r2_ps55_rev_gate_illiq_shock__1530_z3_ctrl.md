# r2_ps55_rev_gate_illiq_shock__1530_z3_ctrl

Control: -Z_3 ending at 15:30 of t for every name (ungated).

Family PS, catalogue idea PS55; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.94** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.60 / 0.23 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.99 / 0.77 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 55% / 13% / -1% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 0.87 |
| IC t-stat (Newey-West, 10 lags) | 2.30 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0038 / 2.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.00 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.54 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -1.00 |
| annual return, net of 5 bps | 0.34% |
| daily turnover | 23.6% |
| cost-model cost a year | 7.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.02% / 1.55% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.94 | 0.68 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.72 | 0.35 |
| residual Sharpe after momentum and reversal | 0.60 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.99 | 0.71 |
| rank IC x 100 | 0.38 | 0.45 |
| IC t-stat | 2.30 | 2.24 |
| P&L t-stat, gross, unsmoothed | 2.00 | 1.13 |
| Sharpe, gross, best-net half-life | 0.85 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | 0.02 |
| best-net half-life | 10 | 20 |
| style R² | 0.71 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.94 | **0.60** | -0.03 | 1.00 | 0.85 |
| unsmoothed (h0) | 0.72 | 0.23 | 0.01 | 0.70 | 0.49 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.40 | 0.38 | 0.06 | -0.09 | 0.07 | 0.25 | -0.21 | -0.76 | -0.01 | -0.28 | 0.12 | 0.25 | 0.15 | 0.16 | 0.00 | 0.71 | -1.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.95 | 0.72 | -7.24% | 9.65% | 76.6% |
| 2 | -0.54 | 0.94 | -2.17% | 5.72% | 45.4% |
| 5 | -0.10 | 0.92 | -0.42% | 4.01% | 31.8% |
| 10 | 0.08 | 0.85 | 0.34% | 2.97% | 23.6% |
| 20 | 0.07 | 0.64 | 0.28% | 2.19% | 17.3% |
| 40 | -0.08 | 0.34 | -0.34% | 1.62% | 12.9% |
| 60 | -0.17 | 0.18 | -0.80% | 1.39% | 11.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.14 | 0.05 | -0.07 | -0.11 | -0.06 | 0.02 | -0.12 | -0.21 | -0.11 | 0.06 | 0.20 | 0.07 | -0.08 | -0.11 | -0.06 | 0.04 | 0.03 | 0.05 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.37 | 2.55 | -0.82 | 2.05 | -4.09 | 2.31 | 0.89 |
| 2013 | 0.14 | 1.81 | -2.06 | 0.61 | -5.98 | 0.92 | -0.84 |
| 2014 | 0.29 | -0.18 | -2.47 | -0.47 | -4.57 | -0.51 | -1.52 |
| 2015 | 0.59 | 0.60 | -1.56 | 0.57 | -3.47 | -0.41 | -1.36 |
| 2016 | 0.35 | 0.61 | -1.62 | 1.34 | -2.30 | 1.28 | 0.14 |
| 2017 | 0.65 | 1.15 | -1.73 | 1.16 | -4.00 | 1.14 | -0.25 |
| 2018 | 0.45 | 1.91 | -0.79 | 1.82 | -2.91 | 0.78 | -0.55 |
| 2019 | -0.19 | -0.35 | -2.60 | -0.82 | -4.84 | 1.50 | 0.26 |
| 2020 | 1.38 | 2.18 | 1.54 | 1.89 | 0.74 | 1.62 | 1.28 |
| 2021 | -0.18 | 0.24 | -0.92 | -0.45 | -2.57 | 0.76 | 0.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.94

- Top 1% of name-days: 55% of the gross P&L (13% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 3.87% against 3.80%).
- Against the market: long side 2.05% a year (Sharpe 0.94), short side 1.75% (Sharpe 0.89; positive = its names lagged the market); long share 54%. Raw: long 9.93%, short -6.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 1.38% | 0.97 | 0.33 |
| mid | 36% | 1.39% | 0.86 | 0.34 |
| high | 27% | 1.04% | 0.64 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.064% | -1.7% | 2285 |
| AMC@2013-12-18 | AMC | -0.036% | -0.9% | 1491 |
| IPOA@2017-09-29 | SPCE | -0.032% | -0.9% | 545 |
| CWEI@2004-01-02 |  | -0.032% | -0.8% | 1340 |
| GCO@2004-01-02 | GCO | 0.031% | 0.8% | 2517 |
| INSM@2004-01-02 | INSM | 0.029% | 0.8% | 2055 |
| SPPI@2004-01-02 | SPPI | 0.028% | 0.7% | 1592 |
| ICPT@2012-10-11 | ICPT | -0.027% | -0.7% | 2014 |
| HOLI@2008-08-01 | HOLI | 0.027% | 0.7% | 2390 |
| BZH@2004-01-02 | BZH | 0.026% | 0.7% | 2307 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00089 | 281.1% | -0.2504% | -0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00080 | 295.4% | 0.2368% | 0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00170 | 134.8% | -0.2297% | -0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00217 | 95.2% | -0.2063% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00117 | 145.0% | 0.1702% | 0.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00107 | 140.1% | 0.1497% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00125 | 119.6% | 0.1495% | 0.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00155 | 92.7% | -0.1436% | -0.4% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00208 | 67.9% | -0.1413% | -0.4% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00123 | 110.5% | 0.1357% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.72

- Top 1% of name-days: 19% of the gross P&L (12% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 2.75% against 2.66%).
- Against the market: long side 1.01% a year (Sharpe 0.51), short side 1.65% (Sharpe 0.90; positive = its names lagged the market); long share 38%. Raw: long 8.90%, short -6.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 70% | 1.86% | 1.37 | 0.33 |
| mid | 24% | 0.63% | 0.40 | 0.34 |
| high | 7% | 0.18% | 0.12 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.081% | -3.0% | 2285 |
| AMC@2013-12-18 | AMC | -0.036% | -1.4% | 1491 |
| ICPT@2012-10-11 | ICPT | -0.032% | -1.2% | 2013 |
| IPOA@2017-09-29 | SPCE | -0.030% | -1.1% | 545 |
| ASPS@2009-08-10 | ASPS | -0.028% | -1.1% | 2185 |
| MBI@2004-01-02 | MBI | -0.028% | -1.0% | 2517 |
| PBYI@2012-10-19 | PBYI | 0.027% | 1.0% | 1951 |
| HNI@2004-01-02 | HNI | 0.026% | 1.0% | 2517 |
| GGC@2004-01-02 |  | -0.026% | -1.0% | 1174 |
| AVAN@2008-04-07 | CLDX | -0.026% | -1.0% | 921 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00088 | 295.4% | 0.2596% | 1.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00076 | 281.1% | -0.2146% | -0.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00202 | 95.2% | -0.1923% | -0.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00082 | 230.9% | -0.1889% | -0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00130 | 134.8% | -0.1751% | -0.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00121 | 130.0% | -0.1576% | -0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00108 | 145.0% | 0.1565% | 0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00069 | 193.5% | 0.1335% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00112 | 119.6% | 0.1334% | 0.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00126 | 103.9% | -0.1306% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.48 | 0.22 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **59,950**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
