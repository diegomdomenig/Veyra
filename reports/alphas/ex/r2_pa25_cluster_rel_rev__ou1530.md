# r2_pa25_cluster_rel_rev__ou1530

PA25 (a) at size ~12 with the 15:30 gap of day t added to the last cumulative value (fit through t-1).

Family PX-A, catalogue idea PA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.90** |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.55 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.95 / 0.82 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 58% / 11% / 10% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.65 |
| IC t-stat (Newey-West, 10 lags) | 1.70 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 1.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.97 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.16 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | 0.49% |
| daily turnover | 9.4% |
| cost-model cost a year | 2.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.03% / 0.90% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 68% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.90 | 0.61 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.76 | 0.47 |
| residual Sharpe after momentum and reversal | 0.55 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.95 | 0.63 |
| rank IC x 100 | 0.22 | 0.15 |
| IC t-stat | 1.70 | 1.10 |
| P&L t-stat, gross, unsmoothed | 1.97 | 1.39 |
| Sharpe, gross, best-net half-life | 0.85 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.12 |
| best-net half-life | 10 | 10 |
| style R² | 0.50 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.90 | **0.55** | -0.07 | 0.53 | 0.58 |
| unsmoothed (h0) | 0.76 | 0.29 | -0.03 | 0.53 | 0.55 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.34 | 0.01 | -0.11 | 0.07 | 0.25 | -0.31 | -0.51 | -0.06 | -0.33 | 0.18 | 0.27 | 0.16 | 0.17 | -0.05 | 0.50 | -0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.66 | 0.76 | -4.40% | 6.16% | 48.9% |
| 2 | -0.16 | 0.90 | -0.41% | 2.52% | 20.0% |
| 5 | 0.07 | 0.86 | 0.17% | 1.66% | 13.2% |
| 10 | 0.22 | 0.85 | 0.49% | 1.18% | 9.4% |
| 20 | 0.10 | 0.55 | 0.24% | 0.82% | 6.5% |
| 40 | -0.06 | 0.27 | -0.17% | 0.62% | 4.9% |
| 60 | -0.16 | 0.14 | -0.43% | 0.56% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.10 | 0.06 | 0.11 | 0.03 | 0.04 | 0.06 | 0.05 | 0.01 | 0.01 | -0.01 | -0.01 | -0.04 | -0.05 | -0.09 | -0.08 | -0.07 | -0.10 | -0.10 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 2.11 | 0.16 | 1.20 | -3.30 | 2.45 | 1.54 |
| 2013 | -0.18 | -0.47 | -2.72 | -0.36 | -5.54 | -0.44 | -1.58 |
| 2014 | 0.23 | 0.57 | -1.02 | -0.04 | -3.80 | 0.45 | -0.38 |
| 2015 | 0.25 | 0.40 | -1.13 | 0.64 | -2.92 | -0.42 | -1.20 |
| 2016 | 0.53 | 1.28 | -0.16 | 1.08 | -1.98 | 1.99 | 1.21 |
| 2017 | 0.40 | 0.41 | -1.57 | 0.41 | -4.11 | 0.87 | -0.14 |
| 2018 | 0.01 | 0.38 | -1.50 | 0.64 | -3.36 | -0.26 | -1.19 |
| 2019 | 0.26 | 0.69 | -0.94 | 0.06 | -3.68 | 0.99 | 0.18 |
| 2020 | 0.63 | 1.76 | 1.31 | 1.99 | 0.92 | 1.35 | 1.05 |
| 2021 | -0.06 | 1.24 | 0.30 | 0.49 | -1.43 | 1.27 | 0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.90

- Top 1% of name-days: 58% of the gross P&L (11% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 2.41% against 2.36%).
- Against the market: long side 1.26% a year (Sharpe 0.96), short side 1.10% (Sharpe 0.76; positive = its names lagged the market); long share 53%. Raw: long 9.14%, short -6.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.71% | 0.66 | 0.33 |
| mid | 42% | 0.99% | 0.92 | 0.34 |
| high | 28% | 0.65% | 0.59 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCR@2004-01-02 | TPC | 0.035% | 1.5% | 1959 |
| GLNG@2004-01-02 | GLNG | 0.030% | 1.3% | 1957 |
| TDS@2004-01-02 | TDS | 0.030% | 1.3% | 2115 |
| LL@2007-11-09 | LL | 0.029% | 1.2% | 1512 |
| SPN@2004-01-02 | SPN | 0.028% | 1.2% | 1495 |
| LCC@2005-09-27 | AAL | 0.028% | 1.2% | 1959 |
| HP@2004-01-02 | HP | 0.027% | 1.1% | 2048 |
| VECO@2004-01-02 | VECO | 0.027% | 1.1% | 2052 |
| USM@2004-01-02 | USM | 0.026% | 1.1% | 2073 |
| AMC@2013-12-18 | AMC | -0.026% | -1.1% | 1118 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00117 | 145.0% | 0.1694% | 0.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00126 | 130.0% | 0.1639% | 0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00095 | 170.8% | 0.1628% | 0.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00141 | 112.4% | -0.1579% | -0.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00122 | 121.7% | 0.1478% | 0.6% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00147 | 96.0% | -0.1411% | -0.6% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00172 | 81.1% | -0.1397% | -0.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00129 | 99.8% | 0.1283% | 0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00120 | 95.1% | -0.1144% | -0.5% |  |
| 2020-03-17 | WVE@2015-11-11 | WVE | -0.00216 | 52.8% | -0.1139% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.76

- Top 1% of name-days: 42% of the gross P&L (12% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 2.14% against 2.02%).
- Against the market: long side 0.92% a year (Sharpe 0.69), short side 1.10% (Sharpe 0.72; positive = its names lagged the market); long share 46%. Raw: long 8.81%, short -6.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 1.15% | 1.00 | 0.33 |
| mid | 30% | 0.61% | 0.53 | 0.34 |
| high | 13% | 0.26% | 0.24 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TDS@2004-01-02 | TDS | 0.035% | 1.7% | 1908 |
| KRYS@2017-09-20 | KRYS | 0.033% | 1.6% | 407 |
| MOV@2004-01-02 | MOV | 0.033% | 1.6% | 1887 |
| PCR@2004-01-02 | TPC | 0.032% | 1.6% | 1778 |
| ITMN@2004-01-02 | ITMN | 0.029% | 1.4% | 482 |
| VECO@2004-01-02 | VECO | 0.029% | 1.4% | 1868 |
| GLNG@2004-01-02 | GLNG | 0.028% | 1.4% | 1754 |
| LL@2007-11-09 | LL | 0.028% | 1.4% | 1309 |
| CRON@2018-02-27 | CRON | 0.027% | 1.3% | 574 |
| KEY@2004-01-02 | KEY | 0.027% | 1.3% | 2117 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00163 | 145.0% | 0.2365% | 1.2% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00200 | 99.8% | 0.2001% | 1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00117 | 170.8% | 0.1999% | 1.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00131 | 121.7% | 0.1596% | 0.8% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00165 | 96.0% | -0.1584% | -0.8% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00229 | 66.2% | 0.1516% | 0.8% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00138 | 108.0% | 0.1485% | 0.7% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00178 | 81.1% | -0.1442% | -0.7% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00153 | 86.9% | 0.1325% | 0.7% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.00192 | 68.1% | -0.1309% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.14 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **46,944**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
