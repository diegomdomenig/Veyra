# r2_pa1_etf_resid_s__vw

PA1 on VWAP-to-VWAP returns of stocks and ETFs (e).

Family PX-A, catalogue idea PA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.21** |
| Sharpe, gross, unsmoothed | 1.02 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.95 / 0.66 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.25 / 1.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 12% / 6% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.65 |
| IC t-stat (Newey-West, 10 lags) | 1.73 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 1.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.42 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.16 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.39 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | 0.82% |
| daily turnover | 8.6% |
| cost-model cost a year | 2.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.09% / 1.07% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.21 | 0.99 |
| best-gross half-life | 5 | 10 |
| Sharpe, gross, unsmoothed | 1.02 | 0.86 |
| residual Sharpe after momentum and reversal | 0.95 | 0.80 |
| Sharpe, gross, returns clipped at ±30% | 1.25 | 1.03 |
| rank IC x 100 | 0.19 | 0.23 |
| IC t-stat | 1.73 | 1.95 |
| P&L t-stat, gross, unsmoothed | 2.42 | 2.24 |
| Sharpe, gross, best-net half-life | 1.16 | 0.95 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 | 0.46 |
| best-net half-life | 10 | 20 |
| style R² | 0.28 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.21 | **0.95** | 0.00 | 0.28 | 0.30 |
| unsmoothed (h0) | 1.02 | 0.66 | 0.04 | 0.48 | 0.59 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.30 | 0.06 | -0.11 | 0.04 | 0.21 | -0.00 | -0.43 | 0.10 | -0.18 | 0.01 | 0.13 | 0.07 | 0.02 | 0.03 | 0.28 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.61 | 1.02 | -1.43% | 3.60% | 28.6% |
| 2 | 0.19 | 1.17 | 0.40% | 1.79% | 14.2% |
| 5 | 0.39 | 1.21 | 0.75% | 1.31% | 10.4% |
| 10 | 0.44 | 1.16 | 0.82% | 1.09% | 8.6% |
| 20 | 0.41 | 1.05 | 0.78% | 0.94% | 7.4% |
| 40 | 0.33 | 0.87 | 0.65% | 0.83% | 6.6% |
| 60 | 0.29 | 0.78 | 0.60% | 0.77% | 6.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.19 | 0.20 | 0.20 | 0.22 | 0.20 | 0.18 | 0.15 | 0.13 | 0.13 | 0.12 | 0.10 | 0.11 | 0.11 | 0.11 | 0.11 | 0.09 | 0.08 | 0.06 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | 2.03 | 0.77 | 2.02 | -1.18 | 2.23 | 1.22 |
| 2013 | 0.09 | -0.79 | -2.29 | -0.28 | -3.95 | -0.60 | -1.86 |
| 2014 | 0.28 | -0.31 | -1.40 | -0.21 | -2.79 | -0.75 | -1.63 |
| 2015 | 0.13 | -0.31 | -1.43 | 1.00 | -1.80 | -0.65 | -1.57 |
| 2016 | 0.31 | 1.90 | 0.88 | 1.27 | -1.16 | 2.02 | 1.13 |
| 2017 | 0.15 | 1.05 | -0.28 | 0.28 | -2.93 | 1.26 | 0.15 |
| 2018 | 0.05 | 1.04 | -0.11 | 1.55 | -1.24 | 0.50 | -0.48 |
| 2019 | -0.20 | 1.38 | 0.35 | -0.19 | -2.73 | 1.68 | 0.78 |
| 2020 | 0.43 | 2.39 | 1.99 | 2.14 | 1.43 | 2.43 | 2.05 |
| 2021 | 0.37 | 2.12 | 1.43 | 1.64 | 0.15 | 1.99 | 1.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.21

- Top 1% of name-days: 51% of the gross P&L (12% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.25 (return a year 2.35% against 2.31%).
- Against the market: long side 1.12% a year (Sharpe 1.14), short side 1.18% (Sharpe 1.15; positive = its names lagged the market); long share 49%. Raw: long 8.97%, short -6.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.70% | 0.83 | 0.33 |
| mid | 38% | 0.88% | 1.01 | 0.33 |
| high | 32% | 0.73% | 0.73 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2004-01-02 | ICPT | -0.038% | -1.6% | 1988 |
| TGI@2004-01-02 | TGI | 0.035% | 1.5% | 2502 |
| GKOS@2015-06-25 | GKOS | 0.026% | 1.1% | 1333 |
| FOSL@2004-01-02 | FOSL | -0.025% | -1.1% | 2049 |
| UCO@2004-01-02 | AROC | 0.025% | 1.1% | 2007 |
| LL@2007-11-09 | LL | 0.025% | 1.1% | 2024 |
| SEDG@2015-03-26 | SEDG | 0.024% | 1.0% | 1440 |
| HRTX@2014-01-23 | HRTX | 0.024% | 1.0% | 1616 |
| PTCT@2013-06-20 | PTCT | 0.024% | 1.0% | 1796 |
| VPRT@2005-09-30 | CMPR | 0.023% | 1.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00119 | 281.1% | -0.3341% | -1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00107 | 193.5% | -0.2078% | -0.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00119 | 130.4% | 0.1555% | 0.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00102 | 151.2% | -0.1549% | -0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00090 | 171.6% | 0.1545% | 0.7% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00061 | 229.0% | -0.1396% | -0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00117 | 109.7% | 0.1285% | 0.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00087 | 140.1% | 0.1222% | 0.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00070 | 170.8% | 0.1190% | 0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00098 | 112.2% | -0.1098% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.02

- Top 1% of name-days: 46% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.08 (return a year 2.49% against 2.42%).
- Against the market: long side 1.36% a year (Sharpe 1.16), short side 1.06% (Sharpe 0.82; positive = its names lagged the market); long share 56%. Raw: long 9.21%, short -6.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.71% | 0.75 | 0.33 |
| mid | 38% | 0.92% | 0.90 | 0.33 |
| high | 33% | 0.79% | 0.74 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGI@2004-01-02 | TGI | 0.031% | 1.3% | 2459 |
| ITCI@2014-01-31 | ITCI | -0.030% | -1.2% | 1530 |
| LL@2007-11-09 | LL | 0.029% | 1.2% | 1972 |
| OAS@2010-06-17 | OAS | -0.026% | -1.1% | 1807 |
| CSTM@2013-05-23 | CSTM | 0.026% | 1.1% | 1677 |
| SEDG@2015-03-26 | SEDG | 0.026% | 1.1% | 1419 |
| GBX@2004-01-02 | GBX | 0.025% | 1.0% | 2501 |
| HRTX@2014-01-23 | HRTX | 0.025% | 1.0% | 1613 |
| GKOS@2015-06-25 | GKOS | 0.024% | 1.0% | 1317 |
| ICPT@2004-01-02 | ICPT | -0.024% | -1.0% | 1926 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00092 | 281.1% | -0.2597% | -1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00085 | 193.5% | -0.1645% | -0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00092 | 171.6% | 0.1583% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00115 | 130.4% | 0.1504% | 0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00087 | 170.8% | 0.1482% | 0.6% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00062 | 229.0% | -0.1430% | -0.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00111 | 121.7% | 0.1347% | 0.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00088 | 151.2% | -0.1334% | -0.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00106 | 112.2% | -0.1192% | -0.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00107 | 108.0% | -0.1156% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.10 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **1,332**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
