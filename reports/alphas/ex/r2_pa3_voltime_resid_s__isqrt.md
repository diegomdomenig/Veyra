# r2_pa3_voltime_resid_s__isqrt

Mirror at half strength: weight (dv / Vbar)^0.5, clipped to [1/3, 3].

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **1.27** |
| Sharpe, gross, unsmoothed | 1.13 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 1.10 / 0.81 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 1.31 / 1.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 72% / 13% / 3% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.49 |
| IC t-stat (Newey-West, 10 lags) | 1.31 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 1.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.75 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.17 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.43 |
| Sharpe, net, traded one session later | 0.43 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | 0.73% |
| daily turnover | 6.8% |
| cost-model cost a year | 2.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.94% / 0.89% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.27 | 1.14 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 1.13 | 1.06 |
| residual Sharpe after momentum and reversal | 1.10 | 1.02 |
| Sharpe, gross, returns clipped at ±30% | 1.31 | 1.18 |
| rank IC x 100 | 0.10 | 0.10 |
| IC t-stat | 1.31 | 1.16 |
| P&L t-stat, gross, unsmoothed | 2.75 | 2.57 |
| Sharpe, gross, best-net half-life | 1.17 | 1.04 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 | 0.46 |
| best-net half-life | 40 | 40 |
| style R² | 0.18 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 1.27 | **1.10** | -0.02 | 0.13 | 0.12 |
| unsmoothed (h0) | 1.13 | 0.81 | 0.02 | 0.26 | 0.35 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.27 | 0.00 | -0.05 | 0.04 | 0.18 | -0.11 | -0.27 | -0.01 | -0.22 | 0.11 | 0.16 | 0.11 | 0.11 | -0.06 | 0.18 | 0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.40 | 1.13 | -2.27% | 3.87% | 30.7% |
| 2 | -0.20 | 1.19 | -0.31% | 1.85% | 14.7% |
| 5 | 0.10 | 1.22 | 0.15% | 1.36% | 10.8% |
| 10 | 0.28 | 1.24 | 0.39% | 1.13% | 9.0% |
| 20 | 0.43 | 1.27 | 0.64% | 0.98% | 7.7% |
| 40 | 0.46 | 1.17 | 0.73% | 0.85% | 6.8% |
| 60 | 0.46 | 1.08 | 0.76% | 0.79% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.12 | 0.11 | 0.11 | 0.10 | 0.10 | 0.08 | 0.07 | 0.04 | 0.04 | 0.06 | 0.05 | 0.04 | 0.01 | 0.01 | 0.01 | 0.03 | 0.01 | 0.00 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.41 | 2.78 | 1.73 | 3.41 | -0.89 | 2.78 | 1.91 |
| 2013 | 0.15 | 0.07 | -1.21 | 0.58 | -3.78 | 0.03 | -1.00 |
| 2014 | 0.13 | -0.89 | -1.81 | 0.69 | -2.67 | -0.83 | -1.56 |
| 2015 | -0.03 | -1.21 | -2.14 | 0.73 | -2.91 | -1.08 | -1.84 |
| 2016 | 0.14 | 1.11 | 0.15 | 0.49 | -2.66 | 1.33 | 0.46 |
| 2017 | 0.22 | 2.74 | 1.63 | 0.56 | -3.35 | 3.06 | 2.09 |
| 2018 | 0.21 | 0.45 | -0.52 | 2.41 | -0.94 | -0.15 | -0.93 |
| 2019 | -0.48 | 1.91 | 0.91 | -1.07 | -4.66 | 2.14 | 1.31 |
| 2020 | 0.21 | 2.51 | 2.01 | 2.15 | 0.93 | 2.27 | 1.84 |
| 2021 | 0.09 | 2.49 | 1.75 | 1.23 | -0.93 | 2.00 | 1.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 1.27

- Top 1% of name-days: 72% of the gross P&L (13% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.31 (return a year 1.85% against 1.86%).
- Against the market: long side 0.89% a year (Sharpe 1.06), short side 0.99% (Sharpe 1.20; positive = its names lagged the market); long share 47%. Raw: long 8.75%, short -6.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 0.87% | 1.02 | 0.34 |
| mid | 30% | 0.57% | 0.72 | 0.33 |
| high | 23% | 0.43% | 0.57 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.073% | -3.9% | 2014 |
| AG@2010-12-15 | AG | -0.037% | -2.0% | 2245 |
| AVII@2004-01-02 | SRPT | 0.035% | 1.9% | 2328 |
| TGI@2004-01-02 | TGI | 0.028% | 1.5% | 2517 |
| MAXR@2017-10-10 | MAXR | 0.027% | 1.4% | 756 |
| ONCE@2015-01-30 |  | -0.027% | -1.4% | 966 |
| GOGO@2013-06-21 | GOGO | 0.025% | 1.3% | 1382 |
| HTI@2004-11-01 | HALO | 0.024% | 1.3% | 2517 |
| CODX@2017-07-12 | CODX | 0.024% | 1.3% | 442 |
| CD@2004-01-02 | CAR | 0.024% | 1.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00185 | 281.1% | -0.5193% | -2.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00107 | 193.5% | -0.2071% | -1.1% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00216 | 86.9% | 0.1877% | 1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00080 | 230.9% | -0.1850% | -1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00088 | 171.6% | 0.1509% | 0.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00107 | 140.1% | 0.1496% | 0.8% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00126 | 110.5% | 0.1396% | 0.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00090 | 151.2% | 0.1356% | 0.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00112 | 120.1% | -0.1341% | -0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00095 | 130.4% | 0.1242% | 0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.13

- Top 1% of name-days: 64% of the gross P&L (11% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.20 (return a year 1.90% against 1.84%).
- Against the market: long side 1.02% a year (Sharpe 1.19), short side 0.82% (Sharpe 0.94; positive = its names lagged the market); long share 55%. Raw: long 8.90%, short -7.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.75% | 0.91 | 0.34 |
| mid | 23% | 0.43% | 0.53 | 0.33 |
| high | 36% | 0.67% | 0.88 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.037% | 2.0% | 2037 |
| NVAX@2004-01-02 | NVAX | 0.035% | 1.9% | 950 |
| SPWRA@2008-09-30 | SPWR | 0.030% | 1.6% | 2314 |
| VECO@2004-01-02 | VECO | 0.029% | 1.6% | 2485 |
| ICPT@2012-10-11 | ICPT | -0.028% | -1.5% | 1998 |
| TGI@2004-01-02 | TGI | 0.028% | 1.5% | 2482 |
| OSTK@2004-01-02 | OSTK | -0.027% | -1.5% | 2150 |
| GLNG@2004-01-02 | GLNG | 0.027% | 1.5% | 2496 |
| TK@2004-01-02 | TK | -0.027% | -1.4% | 1694 |
| TEX@2004-01-02 | TEX | 0.026% | 1.4% | 2508 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00082 | 281.1% | -0.2296% | -1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00090 | 193.5% | -0.1740% | -0.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00084 | 170.8% | 0.1442% | 0.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00104 | 119.6% | 0.1242% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00085 | 130.4% | 0.1103% | 0.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00073 | 151.2% | 0.1102% | 0.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00097 | 112.2% | -0.1086% | -0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00062 | 171.6% | 0.1057% | 0.6% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00100 | 103.9% | 0.1041% | 0.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00077 | 121.7% | 0.0934% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | -0.01 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **10,376**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
