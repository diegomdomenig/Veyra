# r2_pa25_cluster_rel_rev__theme

Variant (e): (b) times the cross-sectional rank (0-1] of the cluster's absolute 21-session move (laggards inside a moving theme).

Family PX-A, catalogue idea PA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.74** |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.32 / -0.20 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.79 / 0.71 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 96% / 13% / -7% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.19 |
| IC t-stat (Newey-West, 10 lags) | -0.52 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.63 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.45 |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -1.04 |
| annual return, net of 5 bps | -0.64% |
| daily turnover | 13.8% |
| cost-model cost a year | 4.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.86% / 0.48% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.74 | 0.62 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.69 | 0.61 |
| residual Sharpe after momentum and reversal | 0.32 | 0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.79 | 0.64 |
| rank IC x 100 | -0.06 | -0.05 |
| IC t-stat | -0.52 | -0.38 |
| P&L t-stat, gross, unsmoothed | 1.63 | 1.46 |
| Sharpe, gross, best-net half-life | 0.43 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | -0.11 |
| best-net half-life | 20 | 20 |
| style R² | 0.61 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.74 | **0.32** | -0.11 | 0.60 | 0.65 |
| unsmoothed (h0) | 0.69 | -0.20 | -0.01 | 0.68 | 0.92 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.36 | -0.00 | -0.12 | 0.07 | 0.24 | -0.46 | -0.48 | -0.14 | -0.34 | 0.23 | 0.32 | 0.23 | 0.24 | -0.09 | 0.61 | -1.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.42 | 0.69 | -6.43% | 7.99% | 63.4% |
| 2 | -0.93 | 0.72 | -2.62% | 4.41% | 35.0% |
| 5 | -0.45 | 0.74 | -1.29% | 3.14% | 24.9% |
| 10 | -0.21 | 0.68 | -0.62% | 2.35% | 18.7% |
| 20 | -0.21 | 0.43 | -0.64% | 1.73% | 13.8% |
| 40 | -0.28 | 0.18 | -0.94% | 1.30% | 10.3% |
| 60 | -0.33 | 0.06 | -1.16% | 1.12% | 8.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.02 | -0.05 | -0.08 | -0.06 | -0.09 | -0.07 | -0.03 | -0.00 | 0.04 | 0.07 | 0.03 | -0.01 | -0.04 | -0.02 | 0.02 | -0.04 | -0.13 | -0.14 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 1.96 | -0.15 | 2.35 | -4.13 | 2.37 | 1.43 |
| 2013 | 0.14 | 0.46 | -1.99 | 1.62 | -5.22 | -0.44 | -1.54 |
| 2014 | -0.24 | -0.16 | -1.68 | -0.67 | -5.17 | -0.68 | -1.38 |
| 2015 | -0.24 | -0.46 | -1.94 | 0.05 | -4.46 | -1.14 | -1.81 |
| 2016 | -0.51 | 0.97 | -0.66 | -0.85 | -5.39 | 1.58 | 0.75 |
| 2017 | 0.04 | 0.92 | -1.17 | 0.37 | -5.41 | 0.49 | -0.49 |
| 2018 | 0.11 | 0.10 | -1.91 | 1.12 | -3.89 | -0.80 | -1.68 |
| 2019 | -0.43 | 1.10 | -0.64 | -0.61 | -5.54 | 1.45 | 0.63 |
| 2020 | 0.34 | 1.31 | 0.78 | 1.85 | 0.53 | 0.85 | 0.53 |
| 2021 | -0.04 | 1.34 | 0.25 | 0.93 | -1.90 | 0.72 | 0.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.74

- Top 1% of name-days: 96% of the gross P&L (13% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 2.19% against 2.10%).
- Against the market: long side 1.14% a year (Sharpe 0.74), short side 0.96% (Sharpe 0.67; positive = its names lagged the market); long share 54%. Raw: long 9.01%, short -6.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.11% | 0.10 | 0.34 |
| mid | 54% | 1.13% | 0.96 | 0.34 |
| high | 41% | 0.86% | 0.69 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.068% | -3.2% | 2013 |
| SM@2004-01-02 | SM | -0.034% | -1.6% | 2303 |
| ARVN@2018-09-27 | ARVN | -0.028% | -1.3% | 500 |
| SDRL@2010-04-15 | SDRL | -0.027% | -1.3% | 1139 |
| BIIB@2004-01-02 | BIIB | 0.026% | 1.2% | 2517 |
| STRP@2013-08-01 |  | -0.025% | -1.2% | 563 |
| HOLI@2008-08-01 | HOLI | 0.024% | 1.2% | 2379 |
| PRTA@2012-12-21 | PRTA | -0.024% | -1.2% | 1886 |
| GLNG@2004-01-02 | GLNG | 0.024% | 1.1% | 2506 |
| NKTR@2004-01-02 | NKTR | -0.024% | -1.1% | 2506 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00212 | 281.1% | -0.5969% | -2.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00121 | 193.5% | -0.2340% | -1.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00167 | 112.4% | -0.1879% | -0.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00133 | 130.0% | 0.1732% | 0.8% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00134 | 109.7% | 0.1471% | 0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00049 | 295.4% | -0.1459% | -0.7% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00146 | 95.9% | 0.1402% | 0.7% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00177 | 74.6% | 0.1317% | 0.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00076 | 172.2% | 0.1305% | 0.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00103 | 124.5% | 0.1282% | 0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.69

- Top 1% of name-days: 78% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 1.84% against 1.82%).
- Against the market: long side 0.91% a year (Sharpe 0.63), short side 0.91% (Sharpe 0.68; positive = its names lagged the market); long share 50%. Raw: long 8.79%, short -6.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.30% | 0.28 | 0.34 |
| mid | 39% | 0.72% | 0.64 | 0.33 |
| high | 44% | 0.80% | 0.71 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.041% | -2.3% | 2008 |
| GME@2004-01-02 | GME | -0.038% | -2.1% | 2279 |
| BAS@2005-12-09 | BAS | 0.030% | 1.7% | 1381 |
| SM@2004-01-02 | SM | -0.030% | -1.7% | 2303 |
| CWEI@2004-01-02 |  | -0.027% | -1.5% | 1338 |
| HOLI@2008-08-01 | HOLI | 0.026% | 1.5% | 2369 |
| VECO@2004-01-02 | VECO | 0.025% | 1.4% | 2517 |
| GIII@2004-01-02 | GIII | 0.025% | 1.4% | 2475 |
| GCO@2004-01-02 | GCO | 0.025% | 1.4% | 2475 |
| ITMN@2004-01-02 | ITMN | 0.024% | 1.3% | 678 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00103 | 281.1% | -0.2897% | -1.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00111 | 170.8% | 0.1889% | 1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00070 | 230.9% | 0.1610% | 0.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00106 | 145.0% | 0.1531% | 0.8% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00120 | 109.7% | 0.1320% | 0.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00096 | 130.0% | 0.1243% | 0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00095 | 119.6% | 0.1136% | 0.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00090 | 121.7% | 0.1101% | 0.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00097 | 112.4% | -0.1086% | -0.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00103 | 99.8% | 0.1029% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.27 | -0.06 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **45,642**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
