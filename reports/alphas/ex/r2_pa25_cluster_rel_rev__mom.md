# r2_pa25_cluster_rel_rev__mom

Variant (d): (b) plus 0.5 x the 5-session sum of the cluster's leave-one-out mean e^mkt over its sd x sqrt 5 (cluster-momentum hedge).

Family PX-A, catalogue idea PA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.82** |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.49 / 0.09 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.89 / 0.76 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 93% / 12% / -7% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.34 |
| IC t-stat (Newey-West, 10 lags) | -0.88 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0008 / -0.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.74 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.61 |
| Sharpe, net, traded one session later | -0.38 |
| Sharpe, net of the cost model ($100M) | -1.31 |
| annual return, net of 5 bps | -0.79% |
| daily turnover | 13.4% |
| cost-model cost a year | 4.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.84% / 0.31% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.82 | 0.66 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.73 | 0.63 |
| residual Sharpe after momentum and reversal | 0.49 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.70 |
| rank IC x 100 | -0.08 | -0.08 |
| IC t-stat | -0.88 | -0.75 |
| P&L t-stat, gross, unsmoothed | 1.74 | 1.51 |
| Sharpe, gross, best-net half-life | 0.47 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 | -0.21 |
| best-net half-life | 20 | 20 |
| style R² | 0.58 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.82 | **0.49** | -0.10 | 0.45 | 0.58 |
| unsmoothed (h0) | 0.73 | 0.09 | -0.01 | 0.53 | 0.78 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.35 | -0.01 | -0.12 | 0.06 | 0.22 | -0.45 | -0.49 | -0.14 | -0.32 | 0.22 | 0.31 | 0.21 | 0.23 | -0.08 | 0.58 | -1.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.78 | 0.73 | -6.21% | 7.57% | 60.1% |
| 2 | -1.18 | 0.78 | -2.70% | 4.24% | 33.7% |
| 5 | -0.61 | 0.82 | -1.39% | 3.03% | 24.1% |
| 10 | -0.35 | 0.74 | -0.81% | 2.28% | 18.1% |
| 20 | -0.32 | 0.47 | -0.79% | 1.69% | 13.4% |
| 40 | -0.35 | 0.21 | -0.95% | 1.27% | 10.1% |
| 60 | -0.37 | 0.10 | -1.06% | 1.09% | 8.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.08 | -0.07 | -0.06 | -0.05 | -0.06 | -0.03 | 0.00 | 0.02 | 0.07 | 0.09 | 0.05 | 0.02 | 0.00 | 0.02 | 0.00 | -0.07 | -0.15 | -0.16 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 1.43 | -0.94 | 1.95 | -4.87 | 2.01 | 0.94 |
| 2013 | -0.11 | 0.17 | -2.68 | 0.83 | -6.98 | -0.58 | -1.87 |
| 2014 | -0.11 | 0.06 | -1.86 | -0.49 | -5.72 | -0.49 | -1.39 |
| 2015 | -0.06 | -0.19 | -2.10 | 0.98 | -4.36 | -1.03 | -1.91 |
| 2016 | -0.42 | 1.52 | -0.49 | -0.93 | -6.30 | 2.19 | 1.18 |
| 2017 | -0.00 | 0.18 | -2.36 | 0.42 | -6.09 | -0.04 | -1.24 |
| 2018 | 0.14 | 0.13 | -2.26 | 1.51 | -4.32 | -1.10 | -2.19 |
| 2019 | -0.34 | 0.95 | -1.19 | -0.21 | -5.95 | 1.31 | 0.32 |
| 2020 | 0.14 | 1.61 | 0.98 | 1.68 | 0.22 | 1.01 | 0.62 |
| 2021 | -0.21 | 1.62 | 0.24 | 0.95 | -2.36 | 0.79 | 0.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.82

- Top 1% of name-days: 93% of the gross P&L (12% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 1.95% against 1.89%).
- Against the market: long side 1.08% a year (Sharpe 0.88), short side 0.80% (Sharpe 0.68; positive = its names lagged the market); long share 57%. Raw: long 8.96%, short -7.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.16% | 0.16 | 0.34 |
| mid | 51% | 0.96% | 0.93 | 0.33 |
| high | 40% | 0.76% | 0.84 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.057% | -3.0% | 2013 |
| STRP@2013-08-01 |  | -0.032% | -1.7% | 563 |
| ARVN@2018-09-27 | ARVN | -0.028% | -1.5% | 500 |
| NKTR@2004-01-02 | NKTR | -0.028% | -1.5% | 2506 |
| GLNG@2004-01-02 | GLNG | 0.028% | 1.5% | 2506 |
| MGNX@2013-10-10 | MGNX | 0.027% | 1.4% | 1511 |
| CROX@2006-02-08 | CROX | -0.026% | -1.4% | 2506 |
| SSYS@2004-01-02 | SSYS | -0.025% | -1.3% | 2517 |
| PCR@2004-01-02 | TPC | 0.025% | 1.3% | 2517 |
| CDE@2004-01-02 | CDE | -0.024% | -1.3% | 1949 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00187 | 281.1% | -0.5256% | -2.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00110 | 193.5% | -0.2134% | -1.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00072 | 295.4% | -0.2131% | -1.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00144 | 130.0% | 0.1879% | 1.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00151 | 112.4% | -0.1695% | -0.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00133 | 124.5% | 0.1655% | 0.9% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00130 | 109.7% | 0.1421% | 0.8% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00174 | 74.6% | 0.1295% | 0.7% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00131 | 87.0% | 0.1136% | 0.6% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00118 | 95.9% | 0.1132% | 0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.73

- Top 1% of name-days: 89% of the gross P&L (11% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 1.63% against 1.62%).
- Against the market: long side 0.91% a year (Sharpe 0.78), short side 0.71% (Sharpe 0.62; positive = its names lagged the market); long share 56%. Raw: long 8.79%, short -7.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.39% | 0.41 | 0.34 |
| mid | 35% | 0.57% | 0.56 | 0.33 |
| high | 41% | 0.67% | 0.75 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.031% | -1.9% | 2279 |
| ICPT@2012-10-11 | ICPT | -0.030% | -1.8% | 2008 |
| HOLI@2008-08-01 | HOLI | 0.027% | 1.7% | 2369 |
| MGNX@2013-10-10 | MGNX | 0.026% | 1.6% | 1501 |
| NKTR@2004-01-02 | NKTR | -0.025% | -1.6% | 2490 |
| AVAN@2008-04-07 | CLDX | -0.024% | -1.5% | 900 |
| MXWL@2004-01-02 | MXWL | -0.023% | -1.4% | 880 |
| GTHX@2017-05-17 | GTHX | -0.023% | -1.4% | 774 |
| STX@2004-01-02 | STX | 0.022% | 1.4% | 2475 |
| CLF@2004-01-02 | CLF | -0.022% | -1.3% | 2210 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00090 | 281.1% | -0.2537% | -1.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00068 | 230.9% | 0.1572% | 1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00091 | 170.8% | 0.1554% | 1.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00067 | 193.5% | 0.1289% | 0.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00088 | 145.0% | 0.1278% | 0.8% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00107 | 109.7% | 0.1179% | 0.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00096 | 121.7% | 0.1169% | 0.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00085 | 130.0% | 0.1111% | 0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00089 | 119.6% | 0.1063% | 0.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00092 | 114.4% | -0.1049% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | -0.07 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **45,600**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
