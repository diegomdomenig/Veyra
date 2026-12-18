# r2_ps56_rev_gate_ac_lag__1530_z1_ctrl

Control: -z of close(t-1) -> 15:30(t), ungated, on the names with rho_1.

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.40 / 0.26 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.91 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 59% / 14% / -1% |
| rank IC (1 session ahead), mean | 0.0056 |
| IC information ratio, annualised | 1.30 |
| IC t-stat (Newey-West, 10 lags) | 3.26 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0056 / 3.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.44 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.81 |
| Sharpe, net, traded one session later | -0.50 |
| Sharpe, net of the cost model ($100M) | -1.75 |
| annual return, net of 5 bps | -1.31% |
| daily turnover | 28.7% |
| cost-model cost a year | 9.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.61% / 0.94% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.52 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.51 | 0.15 |
| residual Sharpe after momentum and reversal | 0.40 | -0.05 |
| Sharpe, gross, returns clipped at ±30% | 0.91 | 0.56 |
| rank IC x 100 | 0.56 | 0.58 |
| IC t-stat | 3.26 | 2.83 |
| P&L t-stat, gross, unsmoothed | 1.44 | 0.51 |
| Sharpe, gross, best-net half-life | 0.59 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 | -0.25 |
| best-net half-life | 20 | 40 |
| style R² | 0.71 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.85 | **0.40** | -0.06 | 0.96 | 0.71 |
| unsmoothed (h0) | 0.51 | 0.26 | 0.04 | 0.28 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.38 | 0.38 | 0.07 | -0.11 | 0.08 | 0.23 | -0.34 | -0.70 | -0.07 | -0.32 | 0.17 | 0.28 | 0.17 | 0.19 | -0.04 | 0.71 | -1.86 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.74 | 0.51 | -15.42% | 16.84% | 133.6% |
| 2 | -1.71 | 0.82 | -6.95% | 10.04% | 79.7% |
| 5 | -0.81 | 0.85 | -3.48% | 6.85% | 54.4% |
| 10 | -0.44 | 0.79 | -1.87% | 4.99% | 39.6% |
| 20 | -0.31 | 0.59 | -1.31% | 3.61% | 28.7% |
| 40 | -0.33 | 0.33 | -1.44% | 2.64% | 20.9% |
| 60 | -0.38 | 0.18 | -1.69% | 2.23% | 17.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.56 | -0.04 | -0.04 | 0.09 | -0.18 | -0.15 | -0.04 | -0.02 | -0.05 | -0.23 | -0.12 | 0.05 | 0.09 | 0.12 | -0.14 | -0.14 | 0.02 | 0.03 | -0.02 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.19 | 2.08 | -1.68 | -0.24 | -10.73 | 2.31 | 0.73 |
| 2013 | 0.34 | 1.24 | -2.97 | 0.24 | -10.85 | 0.40 | -1.47 |
| 2014 | 0.60 | -0.31 | -2.67 | 0.01 | -7.71 | -0.78 | -1.89 |
| 2015 | 0.83 | 0.39 | -1.91 | 0.74 | -6.23 | -0.63 | -1.67 |
| 2016 | 1.29 | 1.57 | -0.85 | 2.29 | -3.74 | 1.71 | 0.42 |
| 2017 | 0.91 | 1.16 | -2.22 | 1.33 | -7.55 | 0.58 | -1.02 |
| 2018 | 0.34 | 1.88 | -1.25 | 1.36 | -7.12 | 0.37 | -1.06 |
| 2019 | 0.22 | 0.10 | -2.51 | -0.65 | -8.18 | 1.43 | 0.02 |
| 2020 | 0.55 | 1.64 | 0.91 | 0.27 | -2.14 | 1.07 | 0.66 |
| 2021 | 0.69 | 0.34 | -0.91 | 0.61 | -3.44 | 0.40 | -0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.85

- Top 1% of name-days: 59% of the gross P&L (14% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 3.72% against 3.62%).
- Against the market: long side 1.89% a year (Sharpe 0.81), short side 1.74% (Sharpe 0.84; positive = its names lagged the market); long share 52%. Raw: long 9.75%, short -6.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 1.29% | 0.84 | 0.33 |
| mid | 36% | 1.31% | 0.80 | 0.34 |
| high | 28% | 1.02% | 0.59 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.054% | -1.5% | 2285 |
| ICPT@2012-10-11 | ICPT | -0.042% | -1.2% | 2014 |
| AMC@2013-12-18 | AMC | -0.040% | -1.1% | 1491 |
| IPOA@2017-09-29 | SPCE | -0.034% | -0.9% | 545 |
| INSM@2004-01-02 | INSM | 0.033% | 0.9% | 2055 |
| BZH@2004-01-02 | BZH | 0.031% | 0.9% | 2307 |
| SUPN@2012-05-01 | SUPN | 0.029% | 0.8% | 1638 |
| MBI@2004-01-02 | MBI | -0.028% | -0.8% | 2517 |
| ALLK@2018-07-19 | ALLK | 0.026% | 0.7% | 610 |
| GCO@2004-01-02 | GCO | 0.026% | 0.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00131 | 281.1% | -0.3672% | -1.0% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00296 | 110.5% | 0.3276% | 0.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00227 | 134.8% | -0.3066% | -0.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00241 | 95.2% | -0.2292% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00139 | 130.4% | 0.1818% | 0.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00188 | 92.7% | -0.1743% | -0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00136 | 119.6% | 0.1625% | 0.4% |  |
| 2019-12-03 | CLVS@2011-11-16 | CLVS | -0.00532 | -29.0% | 0.1542% | 0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00136 | 112.4% | -0.1525% | -0.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00098 | 151.2% | -0.1489% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.51

- Top 1% of name-days: -30% of the gross P&L (12% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.80% against 1.67%).
- Against the market: long side 0.41% a year (Sharpe 0.23), short side 1.26% (Sharpe 0.78; positive = its names lagged the market); long share 24%. Raw: long 8.29%, short -6.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 104% | 1.73% | 1.33 | 0.33 |
| mid | 7% | 0.11% | 0.08 | 0.34 |
| high | -11% | -0.18% | -0.14 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASPS@2009-08-10 | ASPS | -0.042% | -2.5% | 2185 |
| BAS@2005-12-09 | BAS | -0.041% | -2.5% | 1383 |
| GES@2004-01-02 | GES | 0.033% | 2.0% | 2517 |
| Z@2011-07-20 | Z | -0.033% | -2.0% | 2391 |
| HNI@2004-01-02 | HNI | 0.030% | 1.8% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.028% | -1.7% | 2013 |
| AMC@2013-12-18 | AMC | -0.028% | -1.7% | 1491 |
| PTEN@2004-01-02 | PTEN | -0.027% | -1.6% | 2096 |
| GDOT@2010-07-22 | GDOT | 0.027% | 1.6% | 2517 |
| MBI@2004-01-02 | MBI | -0.026% | -1.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00149 | 134.8% | -0.2006% | -1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00085 | 230.9% | -0.1953% | -1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00111 | 171.6% | -0.1912% | -1.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00065 | 281.1% | -0.1821% | -1.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00182 | 95.2% | -0.1734% | -1.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00150 | 108.0% | 0.1625% | 1.0% |  |
| 2018-12-27 | WATT@2014-03-28 | WATT | 0.00249 | 53.7% | 0.1336% | 0.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00066 | 199.7% | 0.1319% | 0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00099 | 130.0% | -0.1291% | -0.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00084 | 151.2% | -0.1270% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.74 | 0.30 | 0.65 |

## Trials

Trials in this window, every evaluation counted: **66,873**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
