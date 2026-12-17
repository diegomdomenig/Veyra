# r2_pa1_etf_resid_s__pcablend

Equal blend of the ranks of PA1 (ETF hedge) and the PCA s-score control (bars to t-1): two residual engines whose P&Ls correlate ~0.6.

Family PX-A, catalogue idea PA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.23** |
| Sharpe, gross, unsmoothed | 1.07 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.99 / 0.74 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.28 / 1.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 48% / 12% / 4% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.50 |
| IC t-stat (Newey-West, 10 lags) | 1.33 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 1.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.55 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.16 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | -0.51 |
| annual return, net of 5 bps | 0.58% |
| daily turnover | 8.9% |
| cost-model cost a year | 2.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.97% / 0.98% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.23 | 1.09 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 1.07 | 0.96 |
| residual Sharpe after momentum and reversal | 0.99 | 0.91 |
| Sharpe, gross, returns clipped at ±30% | 1.28 | 1.15 |
| rank IC x 100 | 0.13 | 0.16 |
| IC t-stat | 1.33 | 1.54 |
| P&L t-stat, gross, unsmoothed | 2.55 | 2.41 |
| Sharpe, gross, best-net half-life | 1.16 | 1.01 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.43 |
| best-net half-life | 10 | 20 |
| style R² | 0.27 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.23 | **0.99** | -0.01 | 0.24 | 0.27 |
| unsmoothed (h0) | 1.07 | 0.74 | 0.02 | 0.39 | 0.55 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.31 | 0.03 | -0.08 | 0.03 | 0.20 | -0.03 | -0.42 | 0.07 | -0.19 | 0.03 | 0.14 | 0.08 | 0.02 | 0.00 | 0.27 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.08 | 1.07 | -2.14% | 4.01% | 31.8% |
| 2 | 0.04 | 1.21 | 0.08% | 1.85% | 14.7% |
| 5 | 0.29 | 1.23 | 0.49% | 1.34% | 10.7% |
| 10 | 0.35 | 1.16 | 0.58% | 1.12% | 8.9% |
| 20 | 0.33 | 1.05 | 0.57% | 0.97% | 7.7% |
| 40 | 0.27 | 0.87 | 0.49% | 0.86% | 6.9% |
| 60 | 0.21 | 0.75 | 0.41% | 0.81% | 6.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.14 | 0.16 | 0.16 | 0.17 | 0.17 | 0.13 | 0.13 | 0.10 | 0.11 | 0.10 | 0.08 | 0.09 | 0.06 | 0.08 | 0.08 | 0.06 | 0.03 | 0.02 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 2.51 | 1.13 | 2.19 | -1.76 | 2.49 | 1.38 |
| 2013 | 0.12 | -0.64 | -2.25 | 0.10 | -4.19 | -0.41 | -1.77 |
| 2014 | 0.25 | -0.41 | -1.62 | 0.08 | -3.01 | -1.00 | -1.98 |
| 2015 | 0.07 | 0.27 | -1.00 | 1.34 | -2.17 | -0.51 | -1.55 |
| 2016 | 0.18 | 1.68 | 0.57 | 0.81 | -2.05 | 1.95 | 0.97 |
| 2017 | 0.16 | 1.32 | -0.10 | 0.64 | -3.26 | 1.76 | 0.56 |
| 2018 | 0.16 | 1.16 | -0.07 | 2.17 | -1.04 | 0.52 | -0.53 |
| 2019 | -0.39 | 0.86 | -0.37 | -0.75 | -3.99 | 1.22 | 0.18 |
| 2020 | 0.21 | 2.17 | 1.70 | 2.05 | 1.09 | 2.24 | 1.81 |
| 2021 | 0.22 | 2.29 | 1.49 | 1.64 | -0.24 | 2.22 | 1.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.23

- Top 1% of name-days: 48% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.28 (return a year 2.12% against 2.09%).
- Against the market: long side 1.04% a year (Sharpe 1.15), short side 1.05% (Sharpe 1.16; positive = its names lagged the market); long share 50%. Raw: long 8.88%, short -6.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.67% | 0.82 | 0.33 |
| mid | 40% | 0.83% | 1.04 | 0.33 |
| high | 28% | 0.58% | 0.64 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2004-01-02 | ICPT | -0.049% | -2.3% | 2005 |
| INSM@2004-01-02 | INSM | 0.032% | 1.6% | 2054 |
| HRTX@2014-01-23 | HRTX | 0.029% | 1.4% | 1615 |
| TGI@2004-01-02 | TGI | 0.028% | 1.4% | 2516 |
| PTCT@2013-06-20 | PTCT | 0.027% | 1.3% | 1794 |
| SEDG@2015-03-26 | SEDG | 0.026% | 1.2% | 1448 |
| SMTC@2004-01-02 | SMTC | 0.024% | 1.2% | 2512 |
| MXWL@2004-01-02 | MXWL | -0.024% | -1.2% | 883 |
| VRX@2004-01-02 | BHC | -0.024% | -1.1% | 2489 |
| HP@2004-01-02 | HP | 0.024% | 1.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00117 | 281.1% | -0.3303% | -1.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00114 | 193.5% | -0.2213% | -1.1% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00091 | 229.0% | -0.2077% | -1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00106 | 171.6% | 0.1825% | 0.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00098 | 130.4% | 0.1285% | 0.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00089 | 140.1% | 0.1245% | 0.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00107 | 112.2% | -0.1203% | -0.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00098 | 108.0% | -0.1056% | -0.5% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00110 | 92.6% | -0.1022% | -0.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00057 | 170.8% | 0.0981% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.07

- Top 1% of name-days: 60% of the gross P&L (11% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.14 (return a year 2.19% against 2.12%).
- Against the market: long side 1.18% a year (Sharpe 1.17), short side 0.95% (Sharpe 0.88; positive = its names lagged the market); long share 55%. Raw: long 9.03%, short -6.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.70% | 0.83 | 0.33 |
| mid | 34% | 0.72% | 0.80 | 0.33 |
| high | 33% | 0.70% | 0.73 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.042% | 2.0% | 2019 |
| ICPT@2004-01-02 | ICPT | -0.036% | -1.7% | 1948 |
| TK@2004-01-02 | TK | -0.030% | -1.4% | 1689 |
| HRTX@2014-01-23 | HRTX | 0.029% | 1.4% | 1605 |
| GLNG@2004-01-02 | GLNG | 0.028% | 1.3% | 2484 |
| TGI@2004-01-02 | TGI | 0.027% | 1.3% | 2461 |
| LL@2007-11-09 | LL | 0.027% | 1.3% | 1974 |
| OSTK@2004-01-02 | OSTK | -0.026% | -1.2% | 2087 |
| TDSC@2004-01-02 | DDD | -0.026% | -1.2% | 2335 |
| CSTM@2013-05-23 | CSTM | 0.026% | 1.2% | 1668 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00103 | 281.1% | -0.2896% | -1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00090 | 193.5% | -0.1736% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00090 | 171.6% | 0.1543% | 0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00090 | 170.8% | 0.1535% | 0.7% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00062 | 229.0% | -0.1416% | -0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00107 | 130.4% | 0.1400% | 0.7% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00068 | 188.8% | 0.1291% | 0.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00099 | 121.7% | 0.1206% | 0.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00106 | 112.2% | -0.1185% | -0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00096 | 119.6% | 0.1152% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.03 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **1,752**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
