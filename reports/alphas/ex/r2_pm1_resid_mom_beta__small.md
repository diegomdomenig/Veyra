# r2_pm1_resid_mom_beta__small

Main, only the less liquid half of the universe.

Family PM, catalogue idea PM1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.37** |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.10 / -0.14 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.37 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -46% / 15% / 34% |
| rank IC (1 session ahead), mean | 0.0045 |
| IC information ratio, annualised | 1.20 |
| IC t-stat (Newey-West, 10 lags) | 3.86 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0063 / 3.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.02 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.22 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | -0.01 |
| annual return, net of 5 bps | 0.85% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.85% / 0.58% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 0.19 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.31 | 0.14 |
| residual Sharpe after momentum and reversal | 0.10 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.20 |
| rank IC x 100 | 0.45 | 0.60 |
| IC t-stat | 3.86 | 4.00 |
| P&L t-stat, gross, unsmoothed | 1.02 | 0.42 |
| Sharpe, gross, best-net half-life | 0.37 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.80 | 0.79 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.37 | **0.10** | 0.77 | -0.02 | 0.82 |
| unsmoothed (h0) | 0.31 | -0.14 | 0.85 | 0.00 | 0.88 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.14 | 0.14 | -0.02 | 0.01 | 0.02 | 0.88 | 0.02 | 0.41 | 0.11 | -0.25 | -0.37 | -0.24 | -0.19 | 0.28 | 0.80 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.31 | -0.35% | 1.37% | 10.9% |
| 2 | 0.09 | 0.32 | 0.38% | 0.69% | 5.4% |
| 5 | 0.15 | 0.34 | 0.60% | 0.51% | 4.1% |
| 10 | 0.17 | 0.34 | 0.67% | 0.43% | 3.4% |
| 20 | 0.17 | 0.33 | 0.66% | 0.37% | 3.0% |
| 40 | 0.19 | 0.34 | 0.72% | 0.34% | 2.7% |
| 60 | 0.22 | 0.37 | 0.85% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.45 | 0.47 | 0.44 | 0.44 | 0.46 | 0.47 | 0.46 | 0.46 | 0.44 | 0.45 | 0.44 | 0.43 | 0.42 | 0.41 | 0.40 | 0.40 | 0.40 | 0.40 | 0.40 | 0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 0.14 | -0.08 | 0.01 | -0.56 | 0.14 | -0.08 |
| 2013 | 0.22 | 1.19 | 0.98 | 0.59 | 0.01 | 1.19 | 0.98 |
| 2014 | 0.36 | 0.35 | 0.13 | 0.62 | 0.04 | 0.35 | 0.13 |
| 2015 | 1.22 | 1.41 | 1.29 | 1.58 | 1.28 | 1.41 | 1.29 |
| 2016 | -0.06 | -1.68 | -1.83 | -1.48 | -1.94 | -1.68 | -1.83 |
| 2017 | 0.69 | 0.49 | 0.31 | 0.78 | 0.31 | 0.49 | 0.31 |
| 2018 | 0.66 | 0.76 | 0.59 | 0.92 | 0.48 | 0.76 | 0.59 |
| 2019 | 0.02 | -0.19 | -0.34 | -0.70 | -1.10 | -0.19 | -0.34 |
| 2020 | 0.38 | 0.19 | 0.07 | -0.20 | -0.44 | 0.19 | 0.07 |
| 2021 | 0.79 | 1.42 | 1.27 | 1.29 | 0.83 | 1.42 | 1.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.37

- Top 1% of name-days: -46% of the gross P&L (15% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 1.41% against 1.42%).
- Against the market: long side 0.85% a year (Sharpe 0.35), short side 0.58% (Sharpe 0.23; positive = its names lagged the market); long share 59%. Raw: long 8.69%, short -7.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.73% | 0.30 | 0.63 |
| mid | 44% | 0.62% | 0.33 | 0.36 |
| high | 5% | 0.08% | 0.41 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.078% | 5.5% | 694 |
| OMI@2004-01-02 | OMI | 0.067% | 4.7% | 2366 |
| FLGT@2016-09-29 | FLGT | 0.062% | 4.3% | 441 |
| BCEI@2011-12-15 |  | 0.059% | 4.1% | 1588 |
| TROX@2012-06-18 | TROX | 0.056% | 3.9% | 1655 |
| STRP@2013-08-01 |  | 0.056% | 3.9% | 564 |
| SGRY@2015-10-01 | SGRY | 0.053% | 3.7% | 463 |
| PDC@2004-01-05 | PES | -0.052% | -3.7% | 816 |
| UCTT@2004-03-25 | UCTT | 0.051% | 3.6% | 1195 |
| PRPL@2018-02-05 | PRPL | 0.050% | 3.5% | 441 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00227 | 145.0% | 0.3288% | 2.3% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00387 | -81.2% | -0.3139% | -2.2% | yes |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00128 | 230.9% | -0.2951% | -2.1% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.00360 | 75.0% | -0.2701% | -1.9% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00262 | 101.1% | 0.2646% | 1.9% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00364 | 70.5% | 0.2568% | 1.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00150 | 170.8% | -0.2559% | -1.8% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | 0.00319 | -78.8% | -0.2511% | -1.8% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00096 | 229.0% | -0.2193% | -1.5% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00238 | 87.7% | -0.2086% | -1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.31

- Top 1% of name-days: -117% of the gross P&L (13% of the absolute contributions); top 10 names: 36%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 1.32% against 1.27%).
- Against the market: long side 0.72% a year (Sharpe 0.30), short side 0.55% (Sharpe 0.19; positive = its names lagged the market); long share 57%. Raw: long 8.57%, short -7.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.54% | 0.21 | 0.65 |
| mid | 58% | 0.73% | 0.37 | 0.35 |
| high | -0% | -0.00% | -0.31 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TROX@2012-06-18 | TROX | 0.068% | 5.4% | 1487 |
| MAXR@2017-10-10 | MAXR | 0.062% | 4.9% | 525 |
| UCTT@2004-03-25 | UCTT | 0.060% | 4.7% | 1094 |
| MED@2004-01-02 | MED | 0.055% | 4.3% | 2058 |
| OYOG@2004-01-02 | GEOS | 0.053% | 4.1% | 1238 |
| ADPT@2014-06-25 | ADPT | 0.052% | 4.1% | 226 |
| OMI@2004-01-02 | OMI | 0.051% | 4.0% | 2150 |
| BCEI@2011-12-15 |  | 0.051% | 4.0% | 1123 |
| ABFS@2004-01-02 | ARCB | 0.050% | 4.0% | 2515 |
| PTLA@2013-05-22 | PTLA | -0.050% | -4.0% | 675 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00180 | 230.9% | -0.4159% | -3.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00267 | 145.0% | 0.3865% | 3.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00289 | 130.0% | -0.3760% | -3.0% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00379 | -81.2% | -0.3079% | -2.4% | yes |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | 0.00377 | 69.6% | 0.2624% | 2.1% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00316 | 83.0% | -0.2623% | -2.1% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00271 | 87.3% | 0.2367% | 1.9% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00098 | 229.0% | -0.2254% | -1.8% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00230 | 95.1% | -0.2190% | -1.7% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.00292 | 75.0% | -0.2187% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.56 | 0.54 | -2.13 |

## Trials

Trials in this window, every evaluation counted: **1,738**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
