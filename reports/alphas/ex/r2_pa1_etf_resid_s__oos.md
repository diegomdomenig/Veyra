# r2_pa1_etf_resid_s__oos

OU s-score (60 sessions) of the out-of-sample hedged residual: each day's residual under coefficients fitted the day before.

Family PX-A, catalogue idea PA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.99** |
| Sharpe, gross, unsmoothed | 0.86 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.62 / 0.32 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.04 / 0.93 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 46% / 11% / 4% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.48 |
| IC t-stat (Newey-West, 10 lags) | 1.40 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 1.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.19 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.92 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.02 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | 0.45% |
| daily turnover | 5.3% |
| cost-model cost a year | 1.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.73% / 0.64% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.99 | 0.83 |
| best-gross half-life | 5 | 60 |
| Sharpe, gross, unsmoothed | 0.86 | 0.64 |
| residual Sharpe after momentum and reversal | 0.62 | 0.70 |
| Sharpe, gross, returns clipped at ±30% | 1.04 | 0.83 |
| rank IC x 100 | 0.13 | 0.14 |
| IC t-stat | 1.40 | 1.38 |
| P&L t-stat, gross, unsmoothed | 2.19 | 1.90 |
| Sharpe, gross, best-net half-life | 0.92 | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.31 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.99 | **0.62** | 0.05 | 0.24 | 0.32 |
| unsmoothed (h0) | 0.86 | 0.32 | 0.08 | 0.39 | 0.59 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.19 | 0.06 | -0.07 | 0.03 | 0.18 | -0.03 | -0.22 | 0.08 | -0.14 | -0.03 | 0.08 | 0.02 | 0.04 | 0.05 | 0.11 | -0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.40 | 0.86 | -2.75% | 4.19% | 33.2% |
| 2 | -0.20 | 0.99 | -0.36% | 1.92% | 15.2% |
| 5 | 0.02 | 0.99 | 0.04% | 1.34% | 10.6% |
| 10 | 0.09 | 0.93 | 0.14% | 1.05% | 8.3% |
| 20 | 0.15 | 0.88 | 0.22% | 0.86% | 6.8% |
| 40 | 0.23 | 0.89 | 0.34% | 0.73% | 5.8% |
| 60 | 0.30 | 0.92 | 0.45% | 0.67% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.15 | 0.17 | 0.13 | 0.12 | 0.12 | 0.12 | 0.09 | 0.08 | 0.09 | 0.06 | 0.02 | 0.03 | -0.00 | -0.01 | 0.01 | -0.01 | -0.00 | -0.01 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 1.69 | 0.16 | 0.76 | -3.37 | 3.08 | 2.30 |
| 2013 | 0.01 | -0.15 | -1.82 | 0.70 | -3.64 | 0.08 | -0.77 |
| 2014 | 0.17 | 0.84 | -0.52 | 0.02 | -3.36 | -0.14 | -0.80 |
| 2015 | 0.18 | 0.20 | -1.15 | 1.25 | -2.30 | -0.40 | -1.10 |
| 2016 | 0.31 | 1.89 | 0.73 | 1.31 | -1.77 | 1.69 | 1.04 |
| 2017 | -0.00 | 0.16 | -1.32 | -0.14 | -4.02 | 0.88 | 0.17 |
| 2018 | 0.18 | 1.06 | -0.27 | 1.98 | -1.24 | -0.60 | -1.37 |
| 2019 | -0.29 | 0.52 | -0.66 | -0.68 | -3.54 | 1.75 | 1.07 |
| 2020 | 0.34 | 1.55 | 1.06 | 1.69 | 0.61 | 0.72 | 0.29 |
| 2021 | 0.31 | 1.62 | 0.89 | 1.12 | -0.63 | 1.96 | 1.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.99

- Top 1% of name-days: 46% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.04 (return a year 1.69% against 1.63%).
- Against the market: long side 0.77% a year (Sharpe 0.93), short side 0.86% (Sharpe 0.87; positive = its names lagged the market); long share 47%. Raw: long 8.64%, short -7.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.36% | 0.43 | 0.33 |
| mid | 37% | 0.60% | 0.78 | 0.33 |
| high | 41% | 0.67% | 0.78 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPN@2004-01-02 | SPN | 0.030% | 1.8% | 1715 |
| LL@2007-11-09 | LL | 0.029% | 1.8% | 1997 |
| INSM@2004-01-02 | INSM | 0.027% | 1.7% | 1905 |
| FOSL@2004-01-02 | FOSL | -0.027% | -1.7% | 1962 |
| KMRT@2004-01-02 | SHLD | -0.027% | -1.7% | 1380 |
| PTCT@2013-06-20 | PTCT | 0.027% | 1.6% | 1686 |
| TK@2004-01-02 | TK | -0.026% | -1.6% | 1601 |
| GBX@2004-01-02 | GBX | 0.026% | 1.6% | 2440 |
| VIA.B@2004-01-02 | VIAC | -0.025% | -1.5% | 2351 |
| ASPS@2009-08-10 | ASPS | 0.024% | 1.5% | 1989 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00115 | 130.4% | 0.1498% | 0.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00069 | 193.5% | -0.1343% | -0.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00113 | 112.2% | -0.1265% | -0.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00096 | 120.1% | -0.1152% | -0.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00114 | 95.1% | -0.1082% | -0.7% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00099 | 106.0% | 0.1047% | 0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00093 | 109.7% | 0.1020% | 0.6% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | -0.00108 | 85.2% | -0.0921% | -0.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00051 | 172.2% | -0.0876% | -0.5% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00093 | 92.5% | 0.0861% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.86

- Top 1% of name-days: 60% of the gross P&L (11% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 1.78% against 1.68%).
- Against the market: long side 0.66% a year (Sharpe 0.72), short side 1.03% (Sharpe 0.75; positive = its names lagged the market); long share 39%. Raw: long 8.54%, short -6.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.53% | 0.57 | 0.33 |
| mid | 33% | 0.56% | 0.60 | 0.33 |
| high | 35% | 0.59% | 0.67 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LL@2007-11-09 | LL | 0.035% | 2.1% | 1890 |
| PETD@2004-01-02 | PDCE | 0.030% | 1.8% | 2229 |
| VECO@2004-01-02 | VECO | 0.030% | 1.8% | 2119 |
| KMRT@2004-01-02 | SHLD | -0.028% | -1.7% | 1206 |
| DSW@2005-06-29 | DBI | 0.027% | 1.6% | 1976 |
| SPN@2004-01-02 | SPN | 0.027% | 1.6% | 1597 |
| GKOS@2015-06-25 | GKOS | 0.027% | 1.6% | 1170 |
| CSTM@2013-05-23 | CSTM | 0.027% | 1.6% | 1458 |
| LOGM@2009-07-01 |  | 0.026% | 1.5% | 1978 |
| CPS@2013-10-17 | CPS | 0.025% | 1.5% | 1215 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00126 | 145.0% | 0.1831% | 1.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00117 | 130.4% | 0.1524% | 0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00114 | 121.7% | 0.1383% | 0.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00121 | 112.2% | -0.1355% | -0.8% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00123 | 108.0% | -0.1331% | -0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00058 | 193.5% | -0.1123% | -0.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00116 | 95.1% | -0.1103% | -0.7% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | -0.00142 | -73.9% | 0.1048% | 0.6% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00131 | 77.5% | 0.1017% | 0.6% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00094 | 106.0% | 0.0996% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.03 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **7,324**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
