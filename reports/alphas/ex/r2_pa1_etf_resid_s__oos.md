# r2_pa1_etf_resid_s__oos

OU s-score (60 sessions) of the out-of-sample hedged residual: each day's residual under coefficients fitted the day before.

Family PX-A, catalogue idea PA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.99** |
| Sharpe, gross, unsmoothed | 0.86 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.58 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.04 / 0.93 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 55% / 11% / 12% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.48 |
| IC t-stat (Newey-West, 10 lags) | 1.40 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 1.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.21 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.21 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | -0.46 |
| annual return, net of 5 bps | 0.35% |
| daily turnover | 5.3% |
| cost-model cost a year | 1.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.71% / 0.56% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.99 | 0.81 |
| best-gross half-life | 2 | 60 |
| Sharpe, gross, unsmoothed | 0.86 | 0.66 |
| residual Sharpe after momentum and reversal | 0.58 | 0.69 |
| Sharpe, gross, returns clipped at ±30% | 1.04 | 0.79 |
| rank IC x 100 | 0.13 | 0.14 |
| IC t-stat | 1.40 | 1.45 |
| P&L t-stat, gross, unsmoothed | 2.21 | 1.97 |
| Sharpe, gross, best-net half-life | 0.86 | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.99 | **0.58** | 0.06 | 0.32 | 0.47 |
| unsmoothed (h0) | 0.86 | 0.36 | 0.07 | 0.39 | 0.59 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.19 | 0.08 | -0.06 | 0.01 | 0.17 | -0.03 | -0.21 | 0.08 | -0.12 | -0.02 | 0.07 | 0.01 | -0.02 | 0.05 | 0.10 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.41 | 0.86 | -2.75% | 4.19% | 33.2% |
| 2 | -0.21 | 0.99 | -0.39% | 1.92% | 15.2% |
| 5 | 0.01 | 0.98 | 0.01% | 1.34% | 10.6% |
| 10 | 0.07 | 0.91 | 0.11% | 1.05% | 8.3% |
| 20 | 0.11 | 0.85 | 0.17% | 0.86% | 6.8% |
| 40 | 0.17 | 0.84 | 0.25% | 0.73% | 5.8% |
| 60 | 0.24 | 0.86 | 0.35% | 0.67% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.14 | 0.16 | 0.14 | 0.13 | 0.13 | 0.13 | 0.10 | 0.09 | 0.10 | 0.06 | 0.03 | 0.03 | 0.00 | -0.00 | 0.02 | -0.01 | -0.01 | -0.00 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | 0.55 | -1.55 | 0.64 | -3.51 | 3.15 | 2.35 |
| 2013 | 0.03 | 0.37 | -1.84 | 0.71 | -3.66 | -0.35 | -1.19 |
| 2014 | 0.14 | 1.17 | -0.60 | -0.01 | -3.47 | -0.17 | -0.81 |
| 2015 | 0.14 | 0.81 | -0.98 | 1.16 | -2.34 | -0.47 | -1.17 |
| 2016 | 0.31 | 1.65 | 0.10 | 1.23 | -1.90 | 1.67 | 1.01 |
| 2017 | 0.00 | 0.27 | -1.69 | -0.10 | -3.96 | 1.05 | 0.31 |
| 2018 | 0.16 | 1.52 | -0.20 | 2.07 | -1.17 | -0.79 | -1.54 |
| 2019 | -0.27 | -0.15 | -1.67 | -0.78 | -3.68 | 1.49 | 0.81 |
| 2020 | 0.34 | 1.58 | 1.00 | 1.71 | 0.62 | 0.73 | 0.29 |
| 2021 | 0.37 | 1.65 | 0.74 | 1.25 | -0.49 | 2.00 | 1.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.99

- Top 1% of name-days: 55% of the gross P&L (11% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 1.04 (return a year 1.87% against 1.78%).
- Against the market: long side 0.76% a year (Sharpe 0.88), short side 1.02% (Sharpe 0.87; positive = its names lagged the market); long share 43%. Raw: long 8.61%, short -6.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.51% | 0.58 | 0.33 |
| mid | 37% | 0.66% | 0.79 | 0.33 |
| high | 34% | 0.61% | 0.69 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LL@2007-11-09 | LL | 0.035% | 1.9% | 1959 |
| INSM@2004-01-02 | INSM | 0.035% | 1.9% | 1847 |
| KMRT@2004-01-02 | SHLD | -0.030% | -1.7% | 1311 |
| SPN@2004-01-02 | SPN | 0.027% | 1.5% | 1675 |
| DSW@2005-06-29 | DBI | 0.025% | 1.4% | 2040 |
| GBX@2004-01-02 | GBX | 0.025% | 1.4% | 2382 |
| CRMT@2004-01-02 | CRMT | 0.025% | 1.4% | 1134 |
| CLW@2008-12-17 | CLW | 0.025% | 1.4% | 2336 |
| PTCT@2013-06-20 | PTCT | 0.024% | 1.4% | 1615 |
| LOGM@2009-07-01 |  | 0.024% | 1.3% | 2055 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00086 | 193.5% | -0.1665% | -0.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00115 | 130.4% | 0.1504% | 0.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00120 | 112.2% | -0.1348% | -0.8% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00111 | 108.0% | -0.1204% | -0.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00119 | 95.1% | -0.1128% | -0.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00092 | 120.1% | -0.1103% | -0.6% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00095 | 106.0% | 0.1010% | 0.6% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00124 | 77.5% | 0.0959% | 0.5% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00168 | 55.7% | -0.0933% | -0.5% |  |
| 2020-03-19 | NMRK@2017-12-15 | NMRK | -0.00137 | 66.0% | -0.0901% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.86

- Top 1% of name-days: 60% of the gross P&L (11% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 1.77% against 1.69%).
- Against the market: long side 0.66% a year (Sharpe 0.72), short side 1.04% (Sharpe 0.76; positive = its names lagged the market); long share 39%. Raw: long 8.51%, short -6.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.65% | 0.69 | 0.33 |
| mid | 31% | 0.52% | 0.56 | 0.33 |
| high | 31% | 0.52% | 0.58 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LL@2007-11-09 | LL | 0.035% | 2.1% | 1888 |
| PETD@2004-01-02 | PDCE | 0.031% | 1.8% | 2230 |
| VECO@2004-01-02 | VECO | 0.030% | 1.8% | 2122 |
| KMRT@2004-01-02 | SHLD | -0.029% | -1.7% | 1206 |
| DSW@2005-06-29 | DBI | 0.027% | 1.6% | 1977 |
| CSTM@2013-05-23 | CSTM | 0.027% | 1.6% | 1460 |
| GKOS@2015-06-25 | GKOS | 0.027% | 1.6% | 1170 |
| SPN@2004-01-02 | SPN | 0.026% | 1.6% | 1597 |
| CPS@2013-10-17 | CPS | 0.026% | 1.5% | 1214 |
| ITCI@2014-01-31 | ITCI | -0.025% | -1.5% | 1316 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00126 | 145.0% | 0.1821% | 1.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00119 | 130.4% | 0.1551% | 0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00114 | 121.7% | 0.1387% | 0.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00122 | 112.2% | -0.1370% | -0.8% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00125 | 108.0% | -0.1347% | -0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00059 | 193.5% | -0.1150% | -0.7% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00060 | 188.8% | 0.1129% | 0.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00116 | 95.1% | -0.1104% | -0.7% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00138 | 77.5% | 0.1067% | 0.6% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | -0.00143 | -73.9% | 0.1057% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.03 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **1,150**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
