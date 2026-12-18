# r2_nw1_nonews_reversal__ctrl_d3

Control: minus the sum of z over t-3 .. t-1 for every name (3-day industry-adjusted reversal).

Family NW, catalogue idea NW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.89** |
| Sharpe, gross, unsmoothed | 0.86 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.53 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.92 / 0.89 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 64% / 14% / 0% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.38 |
| IC t-stat (Newey-West, 10 lags) | 1.03 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 1.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.14 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.62 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | 0.27% |
| daily turnover | 15.6% |
| cost-model cost a year | 5.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.54% / 0.94% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.89 | 0.72 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.86 | 0.69 |
| residual Sharpe after momentum and reversal | 0.53 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.92 | 0.75 |
| rank IC x 100 | 0.15 | 0.32 |
| IC t-stat | 1.03 | 1.63 |
| P&L t-stat, gross, unsmoothed | 2.14 | 2.00 |
| Sharpe, gross, best-net half-life | 0.60 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | 0.04 |
| best-net half-life | 20 | 20 |
| style R² | 0.64 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.89 | **0.53** | -0.05 | 0.99 | 0.91 |
| unsmoothed (h0) | 0.86 | 0.39 | -0.01 | 0.86 | 0.75 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.37 | -0.01 | -0.11 | 0.07 | 0.23 | -0.44 | -0.54 | -0.13 | -0.33 | 0.22 | 0.32 | 0.24 | 0.23 | -0.09 | 0.64 | -0.81 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.99 | 0.86 | -7.32% | 10.26% | 81.4% |
| 2 | -0.62 | 0.89 | -2.41% | 5.60% | 44.4% |
| 5 | -0.17 | 0.85 | -0.66% | 3.74% | 29.7% |
| 10 | 0.05 | 0.79 | 0.21% | 2.70% | 21.4% |
| 20 | 0.06 | 0.60 | 0.27% | 1.96% | 15.6% |
| 40 | -0.06 | 0.32 | -0.28% | 1.46% | 11.6% |
| 60 | -0.15 | 0.17 | -0.72% | 1.26% | 10.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.08 | -0.03 | -0.11 | -0.04 | 0.04 | -0.12 | -0.16 | -0.12 | 0.06 | 0.22 | 0.06 | -0.07 | -0.10 | -0.04 | 0.04 | 0.04 | 0.05 | -0.13 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.83 | 2.10 | -1.07 | 3.51 | -2.51 | 2.13 | 1.30 |
| 2013 | 0.27 | 1.48 | -2.33 | 1.50 | -5.63 | -0.24 | -1.24 |
| 2014 | -0.15 | -0.23 | -2.43 | -0.69 | -5.13 | -0.68 | -1.34 |
| 2015 | 0.31 | 0.38 | -1.68 | 0.96 | -3.05 | -0.96 | -1.51 |
| 2016 | -0.42 | -0.22 | -2.49 | 0.08 | -4.09 | 1.39 | 0.61 |
| 2017 | 0.29 | 0.93 | -1.73 | 0.60 | -4.51 | 0.65 | -0.17 |
| 2018 | 0.38 | 1.90 | -0.85 | 2.02 | -2.78 | 0.08 | -0.70 |
| 2019 | -0.60 | -0.10 | -2.38 | -0.87 | -5.28 | 1.90 | 1.14 |
| 2020 | 0.81 | 1.97 | 1.31 | 2.11 | 0.86 | 0.97 | 0.71 |
| 2021 | -0.17 | 0.92 | -0.27 | 0.17 | -2.01 | 1.17 | 0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.89

- Top 1% of name-days: 64% of the gross P&L (14% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 3.45% against 3.43%).
- Against the market: long side 2.02% a year (Sharpe 0.94), short side 1.42% (Sharpe 0.74; positive = its names lagged the market); long share 59%. Raw: long 9.89%, short -6.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.69% | 0.49 | 0.34 |
| mid | 43% | 1.48% | 0.94 | 0.34 |
| high | 37% | 1.26% | 0.78 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.035% | 1.0% | 2055 |
| CWEI@2004-01-02 |  | -0.033% | -1.0% | 1340 |
| GCO@2004-01-02 | GCO | 0.032% | 0.9% | 2517 |
| OSG@2004-01-02 | OSG | -0.029% | -0.8% | 210 |
| PLNT@2015-08-06 | PLNT | 0.028% | 0.8% | 1342 |
| AMC@2013-12-18 | AMC | -0.028% | -0.8% | 1491 |
| IPOA@2017-09-29 | SPCE | -0.028% | -0.8% | 545 |
| VECO@2004-01-02 | VECO | 0.027% | 0.8% | 2517 |
| SGMO@2004-01-02 | SGMO | 0.026% | 0.8% | 1890 |
| CVI@2007-10-23 | CVI | -0.026% | -0.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00289 | 95.2% | -0.2753% | -0.8% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00307 | -62.2% | -0.1910% | -0.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00063 | 281.1% | -0.1778% | -0.5% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00199 | -84.5% | 0.1681% | 0.5% | yes |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00142 | 112.4% | -0.1600% | -0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00093 | 171.6% | 0.1592% | 0.5% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00167 | 85.3% | -0.1423% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00095 | 145.0% | 0.1372% | 0.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00097 | 140.1% | 0.1356% | 0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00138 | 95.1% | -0.1314% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.86

- Top 1% of name-days: 47% of the gross P&L (14% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 3.18% against 3.19%).
- Against the market: long side 1.69% a year (Sharpe 0.84), short side 1.51% (Sharpe 0.81; positive = its names lagged the market); long share 53%. Raw: long 9.56%, short -6.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 1.02% | 0.72 | 0.34 |
| mid | 42% | 1.33% | 0.86 | 0.34 |
| high | 26% | 0.84% | 0.56 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GCO@2004-01-02 | GCO | 0.036% | 1.1% | 2517 |
| SLCA@2012-02-01 | SLCA | 0.033% | 1.0% | 1740 |
| GME@2004-01-02 | GME | -0.033% | -1.0% | 2285 |
| OSTK@2004-01-02 | OSTK | -0.031% | -1.0% | 2178 |
| COKE@2004-01-02 | COKE | -0.031% | -1.0% | 2517 |
| CWEI@2004-01-02 |  | -0.030% | -1.0% | 1338 |
| HZNP@2011-07-28 | HZNP | 0.029% | 0.9% | 2013 |
| KOP@2006-02-01 | KOP | 0.028% | 0.9% | 2517 |
| MXWL@2004-01-02 | MXWL | -0.028% | -0.9% | 901 |
| ACAT@2004-01-02 |  | 0.028% | 0.9% | 1241 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00284 | 95.2% | -0.2702% | -0.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00086 | 295.4% | 0.2541% | 0.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00174 | 121.7% | 0.2120% | 0.7% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00209 | 85.3% | -0.1786% | -0.6% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00187 | -87.3% | -0.1635% | -0.5% | yes |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00082 | 193.5% | 0.1578% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00102 | 145.0% | 0.1482% | 0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00063 | 230.9% | -0.1465% | -0.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00145 | 99.8% | 0.1451% | 0.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00051 | 281.1% | -0.1428% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.00 | 0.19 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **16,004**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
