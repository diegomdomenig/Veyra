# r2_pa25_cluster_rel_rev__sum5

Variant (b): minus the 5-session sum of the gap to the cluster (~12) over its 63-session sd x sqrt 5; bars to t-1.

Family PX-A, catalogue idea PA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.82** |
| Sharpe, gross, unsmoothed | 0.78 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.47 / 0.09 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.87 / 0.80 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 94% / 12% / 1% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.09 |
| IC t-stat (Newey-West, 10 lags) | -0.25 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.82 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.27 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -1.13 |
| annual return, net of 5 bps | -0.17% |
| daily turnover | 18.0% |
| cost-model cost a year | 5.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.29% / 1.06% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.82 | 0.66 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 0.78 | 0.66 |
| residual Sharpe after momentum and reversal | 0.47 | 0.11 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.68 |
| rank IC x 100 | -0.03 | -0.03 |
| IC t-stat | -0.25 | -0.16 |
| P&L t-stat, gross, unsmoothed | 1.82 | 1.59 |
| Sharpe, gross, best-net half-life | 0.77 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | -0.02 |
| best-net half-life | 10 | 20 |
| style R² | 0.59 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.82 | **0.47** | -0.12 | 0.63 | 0.66 |
| unsmoothed (h0) | 0.78 | 0.09 | -0.01 | 0.75 | 0.93 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.37 | 0.37 | 0.02 | -0.12 | 0.07 | 0.25 | -0.28 | -0.61 | -0.06 | -0.30 | 0.16 | 0.28 | 0.18 | 0.20 | -0.03 | 0.59 | -1.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.92 | 0.78 | -5.55% | 7.54% | 59.8% |
| 2 | -0.71 | 0.80 | -2.09% | 4.21% | 33.4% |
| 5 | -0.27 | 0.82 | -0.81% | 3.01% | 23.9% |
| 10 | -0.05 | 0.77 | -0.17% | 2.27% | 18.0% |
| 20 | -0.08 | 0.51 | -0.25% | 1.68% | 13.3% |
| 40 | -0.18 | 0.24 | -0.64% | 1.26% | 10.0% |
| 60 | -0.25 | 0.11 | -0.93% | 1.09% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.01 | -0.04 | -0.06 | -0.06 | -0.07 | -0.04 | -0.00 | 0.03 | 0.07 | 0.07 | 0.03 | -0.00 | -0.05 | -0.00 | 0.03 | -0.06 | -0.13 | -0.13 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 1.58 | -0.39 | 2.33 | -3.39 | 1.99 | 0.67 |
| 2013 | 0.17 | 0.63 | -1.66 | 1.89 | -4.44 | 0.16 | -1.42 |
| 2014 | -0.23 | -0.05 | -1.51 | -0.54 | -4.57 | -0.36 | -1.38 |
| 2015 | -0.14 | -0.29 | -1.70 | 0.47 | -3.55 | -0.65 | -1.62 |
| 2016 | -0.54 | 1.13 | -0.41 | -0.93 | -5.04 | 1.71 | 0.59 |
| 2017 | 0.06 | 0.97 | -1.01 | 0.53 | -4.72 | 0.88 | -0.50 |
| 2018 | 0.19 | 0.34 | -1.52 | 1.45 | -3.07 | -0.26 | -1.53 |
| 2019 | -0.44 | 1.13 | -0.50 | -0.63 | -4.98 | 1.65 | 0.50 |
| 2020 | 0.43 | 1.45 | 0.97 | 1.90 | 0.78 | 1.26 | 0.88 |
| 2021 | -0.06 | 1.48 | 0.48 | 0.98 | -1.49 | 1.45 | 0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.82

- Top 1% of name-days: 94% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 2.53% against 2.45%).
- Against the market: long side 1.33% a year (Sharpe 0.85), short side 1.12% (Sharpe 0.74; positive = its names lagged the market); long share 54%. Raw: long 9.21%, short -6.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.24% | 0.21 | 0.33 |
| mid | 51% | 1.24% | 1.03 | 0.34 |
| high | 40% | 0.97% | 0.77 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.053% | -2.2% | 2013 |
| MGNX@2013-10-10 | MGNX | 0.033% | 1.3% | 1511 |
| GLNG@2004-01-02 | GLNG | 0.026% | 1.1% | 2506 |
| PCR@2004-01-02 | TPC | 0.025% | 1.0% | 2517 |
| ARVN@2018-09-27 | ARVN | -0.024% | -1.0% | 500 |
| VECO@2004-01-02 | VECO | 0.024% | 1.0% | 2517 |
| MXWL@2004-01-02 | MXWL | -0.024% | -1.0% | 890 |
| INSM@2004-01-02 | INSM | 0.023% | 1.0% | 2034 |
| ASPS@2009-08-10 | ASPS | 0.023% | 0.9% | 2203 |
| STRP@2013-08-01 |  | -0.023% | -0.9% | 563 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00177 | 281.1% | -0.4963% | -2.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00112 | 193.5% | -0.2175% | -0.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00153 | 112.4% | -0.1723% | -0.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00126 | 124.5% | 0.1571% | 0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00131 | 109.7% | 0.1440% | 0.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00107 | 130.0% | 0.1385% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00101 | 130.4% | 0.1322% | 0.5% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00177 | 74.6% | 0.1318% | 0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00056 | 230.9% | 0.1284% | 0.5% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00166 | -75.9% | 0.1263% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.78

- Top 1% of name-days: 83% of the gross P&L (11% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 2.25% against 2.24%).
- Against the market: long side 1.16% a year (Sharpe 0.77), short side 1.09% (Sharpe 0.74; positive = its names lagged the market); long share 52%. Raw: long 9.04%, short -6.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.47% | 0.42 | 0.33 |
| mid | 40% | 0.90% | 0.75 | 0.33 |
| high | 39% | 0.87% | 0.74 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.034% | -1.5% | 2279 |
| ICPT@2012-10-11 | ICPT | -0.031% | -1.4% | 2008 |
| HOLI@2008-08-01 | HOLI | 0.029% | 1.3% | 2369 |
| MGNX@2013-10-10 | MGNX | 0.029% | 1.3% | 1501 |
| MXWL@2004-01-02 | MXWL | -0.028% | -1.3% | 880 |
| CWEI@2004-01-02 |  | -0.028% | -1.2% | 1338 |
| BAS@2005-12-09 | BAS | 0.024% | 1.1% | 1381 |
| EBIX@2004-01-02 | EBIX | -0.022% | -1.0% | 2496 |
| TEX@2004-01-02 | TEX | 0.022% | 1.0% | 2517 |
| GIII@2004-01-02 | GIII | 0.022% | 1.0% | 2475 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00088 | 281.1% | -0.2480% | -1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00066 | 230.9% | 0.1521% | 0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00083 | 170.8% | 0.1416% | 0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00096 | 145.0% | 0.1392% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00104 | 119.6% | 0.1239% | 0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00110 | 109.7% | 0.1206% | 0.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00092 | 112.4% | -0.1039% | -0.5% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00128 | 81.1% | -0.1037% | -0.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00085 | 121.7% | 0.1030% | 0.5% |  |
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.00122 | 82.0% | 0.1004% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | -0.03 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **45,544**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
