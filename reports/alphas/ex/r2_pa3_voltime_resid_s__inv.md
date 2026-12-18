# r2_pa3_voltime_resid_s__inv

Mirror of PA3: returns x min(dv / Vbar10, 3), heavy days count more (high-volume moves revert more, PS3).

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **1.26** |
| Sharpe, gross, unsmoothed | 1.02 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 1.08 / 0.69 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 1.31 / 1.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 70% / 13% / -3% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.43 |
| IC t-stat (Newey-West, 10 lags) | 1.17 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0009 / 1.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.58 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.16 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.38 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | 0.63% |
| daily turnover | 6.7% |
| cost-model cost a year | 2.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.89% / 0.83% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.26 | 1.04 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 1.02 | 0.89 |
| residual Sharpe after momentum and reversal | 1.08 | 0.90 |
| Sharpe, gross, returns clipped at ±30% | 1.31 | 1.08 |
| rank IC x 100 | 0.09 | 0.08 |
| IC t-stat | 1.17 | 0.95 |
| P&L t-stat, gross, unsmoothed | 2.58 | 2.29 |
| Sharpe, gross, best-net half-life | 1.16 | 0.97 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 | 0.39 |
| best-net half-life | 40 | 40 |
| style R² | 0.14 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 1.26 | **1.08** | -0.01 | 0.11 | 0.09 |
| unsmoothed (h0) | 1.02 | 0.69 | 0.02 | 0.23 | 0.31 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.24 | 0.00 | -0.04 | 0.03 | 0.17 | -0.07 | -0.24 | -0.01 | -0.19 | 0.09 | 0.14 | 0.08 | 0.09 | -0.05 | 0.14 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.58 | 1.02 | -2.42% | 3.74% | 29.7% |
| 2 | -0.33 | 1.11 | -0.47% | 1.81% | 14.4% |
| 5 | -0.02 | 1.13 | -0.02% | 1.34% | 10.7% |
| 10 | 0.20 | 1.20 | 0.27% | 1.12% | 8.9% |
| 20 | 0.38 | 1.26 | 0.53% | 0.97% | 7.7% |
| 40 | 0.42 | 1.16 | 0.63% | 0.85% | 6.7% |
| 60 | 0.42 | 1.07 | 0.66% | 0.79% | 6.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.10 | 0.09 | 0.10 | 0.09 | 0.09 | 0.08 | 0.07 | 0.03 | 0.03 | 0.05 | 0.04 | 0.04 | 0.00 | 0.01 | 0.00 | 0.03 | 0.01 | 0.00 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.46 | 2.83 | 1.73 | 3.72 | -0.58 | 2.80 | 1.90 |
| 2013 | 0.12 | 0.14 | -1.12 | 0.38 | -3.90 | 0.17 | -0.84 |
| 2014 | 0.10 | -0.99 | -1.93 | 0.64 | -2.70 | -0.91 | -1.65 |
| 2015 | -0.07 | -1.17 | -2.09 | 0.51 | -3.04 | -1.02 | -1.77 |
| 2016 | 0.12 | 0.87 | -0.10 | 0.19 | -2.93 | 1.11 | 0.23 |
| 2017 | 0.17 | 2.49 | 1.39 | 0.25 | -3.50 | 2.81 | 1.85 |
| 2018 | 0.17 | 0.65 | -0.34 | 2.07 | -1.26 | 0.11 | -0.71 |
| 2019 | -0.49 | 1.92 | 0.89 | -1.46 | -4.98 | 2.28 | 1.42 |
| 2020 | 0.18 | 2.61 | 2.06 | 2.14 | 0.82 | 2.26 | 1.78 |
| 2021 | 0.17 | 2.52 | 1.77 | 1.32 | -0.81 | 1.96 | 1.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 1.26

- Top 1% of name-days: 70% of the gross P&L (13% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 1.31 (return a year 1.76% against 1.75%).
- Against the market: long side 0.86% a year (Sharpe 1.06), short side 0.90% (Sharpe 1.15; positive = its names lagged the market); long share 49%. Raw: long 8.72%, short -6.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 0.84% | 1.02 | 0.34 |
| mid | 32% | 0.55% | 0.72 | 0.34 |
| high | 21% | 0.36% | 0.49 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.070% | -4.0% | 2014 |
| AG@2010-12-15 | AG | -0.034% | -1.9% | 2240 |
| AVII@2004-01-02 | SRPT | 0.033% | 1.9% | 2328 |
| ONCE@2015-01-30 |  | -0.030% | -1.7% | 966 |
| PTLA@2013-05-22 |  | -0.026% | -1.5% | 1437 |
| TGI@2004-01-02 | TGI | 0.025% | 1.4% | 2517 |
| INCY@2004-01-02 | INCY | -0.025% | -1.4% | 2517 |
| CODX@2017-07-12 | CODX | 0.025% | 1.4% | 442 |
| MAXR@2017-10-10 | MAXR | 0.024% | 1.4% | 756 |
| CCXI@2012-02-08 | CCXI | 0.024% | 1.4% | 483 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00181 | 281.1% | -0.5099% | -2.9% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00229 | 86.9% | 0.1989% | 1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00103 | 193.5% | -0.1983% | -1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00083 | 230.9% | -0.1918% | -1.1% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00144 | 110.5% | 0.1597% | 0.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00121 | 120.1% | -0.1459% | -0.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00096 | 151.2% | 0.1451% | 0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00073 | 171.6% | 0.1245% | 0.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00087 | 140.1% | 0.1218% | 0.7% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00135 | 89.7% | -0.1208% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.02

- Top 1% of name-days: 70% of the gross P&L (11% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.08 (return a year 1.62% against 1.57%).
- Against the market: long side 0.90% a year (Sharpe 1.10), short side 0.67% (Sharpe 0.80; positive = its names lagged the market); long share 57%. Raw: long 8.78%, short -7.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.79% | 0.98 | 0.33 |
| mid | 14% | 0.22% | 0.28 | 0.33 |
| high | 35% | 0.56% | 0.76 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.037% | 2.4% | 2035 |
| NVAX@2004-01-02 | NVAX | 0.032% | 2.0% | 959 |
| VECO@2004-01-02 | VECO | 0.031% | 2.0% | 2491 |
| TK@2004-01-02 | TK | -0.029% | -1.8% | 1690 |
| GLNG@2004-01-02 | GLNG | 0.028% | 1.8% | 2497 |
| OSTK@2004-01-02 | OSTK | -0.028% | -1.8% | 2153 |
| SPWRA@2008-09-30 | SPWR | 0.028% | 1.8% | 2309 |
| ANGI@2011-11-17 | ANGI | -0.026% | -1.7% | 1978 |
| ICPT@2012-10-11 | ICPT | -0.026% | -1.7% | 1986 |
| LL@2007-11-09 | LL | 0.025% | 1.6% | 2022 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00080 | 281.1% | -0.2254% | -1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00092 | 193.5% | -0.1772% | -1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00089 | 170.8% | 0.1523% | 1.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00105 | 119.6% | 0.1251% | 0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00072 | 171.6% | 0.1228% | 0.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00077 | 151.2% | 0.1163% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00088 | 130.4% | 0.1152% | 0.7% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00101 | 103.9% | 0.1052% | 0.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00088 | 112.2% | -0.0986% | -0.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00075 | 121.7% | 0.0917% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | -0.04 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **10,306**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
