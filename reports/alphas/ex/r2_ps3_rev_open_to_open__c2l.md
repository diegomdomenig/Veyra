# r2_ps3_rev_open_to_open__c2l

Benchmark: minus the residual move close(t-1) -> 15:30(t) over sigma (today only, the freshest reversal at 15:30).

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.44 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.90 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 60% / 14% / -1% |
| rank IC (1 session ahead), mean | 0.0056 |
| IC information ratio, annualised | 1.30 |
| IC t-stat (Newey-West, 10 lags) | 3.28 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0056 / 3.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.43 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.81 |
| Sharpe, net, traded one session later | -0.50 |
| Sharpe, net of the cost model ($100M) | -1.74 |
| annual return, net of 5 bps | -1.30% |
| daily turnover | 28.7% |
| cost-model cost a year | 9.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.61% / 0.96% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.53 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.50 | 0.15 |
| residual Sharpe after momentum and reversal | 0.44 | -0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.90 | 0.56 |
| rank IC x 100 | 0.56 | 0.59 |
| IC t-stat | 3.28 | 2.85 |
| P&L t-stat, gross, unsmoothed | 1.43 | 0.51 |
| Sharpe, gross, best-net half-life | 0.60 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 | -0.25 |
| best-net half-life | 20 | 40 |
| style R² | 0.71 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.85 | **0.44** | -0.06 | 0.96 | 0.72 |
| unsmoothed (h0) | 0.50 | 0.25 | 0.04 | 0.28 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.38 | 0.39 | 0.08 | -0.11 | 0.07 | 0.21 | -0.35 | -0.71 | -0.09 | -0.29 | 0.15 | 0.27 | 0.16 | 0.06 | -0.05 | 0.71 | -1.82 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.71 | 0.50 | -15.42% | 16.82% | 133.5% |
| 2 | -1.69 | 0.83 | -6.92% | 10.04% | 79.7% |
| 5 | -0.81 | 0.85 | -3.47% | 6.85% | 54.4% |
| 10 | -0.44 | 0.78 | -1.88% | 4.99% | 39.6% |
| 20 | -0.30 | 0.60 | -1.30% | 3.61% | 28.7% |
| 40 | -0.32 | 0.34 | -1.40% | 2.64% | 21.0% |
| 60 | -0.37 | 0.19 | -1.65% | 2.23% | 17.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.56 | -0.03 | -0.03 | 0.10 | -0.18 | -0.15 | -0.04 | -0.03 | -0.06 | -0.23 | -0.11 | 0.04 | 0.09 | 0.12 | -0.15 | -0.14 | 0.02 | 0.02 | -0.03 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.17 | 2.09 | -1.63 | -0.09 | -10.51 | 2.16 | 0.60 |
| 2013 | 0.37 | 1.37 | -2.80 | 0.38 | -10.66 | 0.63 | -1.26 |
| 2014 | 0.64 | -0.23 | -2.61 | 0.07 | -7.61 | -0.73 | -1.85 |
| 2015 | 0.79 | 0.44 | -1.90 | 0.65 | -6.36 | -0.52 | -1.58 |
| 2016 | 1.26 | 1.55 | -0.89 | 2.26 | -3.80 | 1.62 | 0.32 |
| 2017 | 0.90 | 1.13 | -2.26 | 1.27 | -7.56 | 0.58 | -1.01 |
| 2018 | 0.34 | 1.84 | -1.29 | 1.42 | -7.16 | 0.30 | -1.11 |
| 2019 | 0.19 | 0.03 | -2.59 | -0.73 | -8.24 | 1.30 | -0.11 |
| 2020 | 0.52 | 1.60 | 0.88 | 0.22 | -2.15 | 1.03 | 0.63 |
| 2021 | 0.73 | 0.36 | -0.89 | 0.62 | -3.39 | 0.48 | -0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.85

- Top 1% of name-days: 60% of the gross P&L (14% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 3.73% against 3.63%).
- Against the market: long side 1.88% a year (Sharpe 0.81), short side 1.76% (Sharpe 0.85; positive = its names lagged the market); long share 52%. Raw: long 9.72%, short -6.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 1.37% | 0.86 | 0.34 |
| mid | 35% | 1.27% | 0.79 | 0.34 |
| high | 27% | 0.99% | 0.57 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.052% | -1.4% | 2285 |
| ICPT@2004-01-02 | ICPT | -0.041% | -1.1% | 2014 |
| AMC@2013-12-18 | AMC | -0.038% | -1.0% | 1491 |
| IPOA@2017-09-29 | SPCE | -0.034% | -0.9% | 545 |
| INSM@2004-01-02 | INSM | 0.033% | 0.9% | 2055 |
| BZH@2004-01-02 | BZH | 0.031% | 0.9% | 2307 |
| SUPN@2012-05-01 | SUPN | 0.029% | 0.8% | 1638 |
| MBI@2004-01-02 | MBI | -0.028% | -0.8% | 2517 |
| GCO@2004-01-02 | GCO | 0.025% | 0.7% | 2517 |
| ALLK@2018-07-19 | ALLK | 0.025% | 0.7% | 610 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00128 | 281.1% | -0.3597% | -1.0% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00293 | 110.5% | 0.3241% | 0.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00227 | 134.8% | -0.3055% | -0.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00238 | 95.2% | -0.2264% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00139 | 130.4% | 0.1813% | 0.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00189 | 92.7% | -0.1748% | -0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00135 | 119.6% | 0.1609% | 0.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00081 | 199.7% | 0.1608% | 0.4% |  |
| 2019-12-03 | CLVS@2011-11-16 | CLVS | -0.00541 | -29.0% | 0.1568% | 0.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00064 | 230.9% | -0.1474% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.50

- Top 1% of name-days: -30% of the gross P&L (12% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.79% against 1.65%).
- Against the market: long side 0.41% a year (Sharpe 0.23), short side 1.24% (Sharpe 0.76; positive = its names lagged the market); long share 25%. Raw: long 8.26%, short -6.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 108% | 1.78% | 1.34 | 0.34 |
| mid | 4% | 0.06% | 0.04 | 0.34 |
| high | -12% | -0.19% | -0.15 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BAS@2005-12-09 | BAS | -0.041% | -2.5% | 1383 |
| ASPS@2009-08-10 | ASPS | -0.040% | -2.4% | 2180 |
| Z@2011-07-20 | Z | -0.033% | -2.0% | 2391 |
| GES@2004-01-02 | GES | 0.032% | 2.0% | 2517 |
| HNI@2004-01-02 | HNI | 0.030% | 1.8% | 2517 |
| ICPT@2004-01-02 | ICPT | -0.028% | -1.7% | 2013 |
| PTEN@2004-01-02 | PTEN | -0.027% | -1.6% | 2096 |
| GDOT@2010-07-22 | GDOT | 0.026% | 1.6% | 2517 |
| HIIQ@2013-02-08 |  | -0.026% | -1.6% | 747 |
| AMC@2013-12-18 | AMC | -0.026% | -1.6% | 1491 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00148 | 134.8% | -0.1990% | -1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00084 | 230.9% | -0.1934% | -1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00108 | 171.6% | -0.1846% | -1.1% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00064 | 281.1% | -0.1795% | -1.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00176 | 95.2% | -0.1678% | -1.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00148 | 108.0% | 0.1593% | 1.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00070 | 199.7% | 0.1403% | 0.9% |  |
| 2018-12-27 | WATT@2014-03-28 | WATT | 0.00246 | 53.7% | 0.1323% | 0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00099 | 130.0% | -0.1286% | -0.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00085 | 151.2% | -0.1285% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.78 | 0.26 | 0.64 |

## Trials

Trials in this window, every evaluation counted: **716**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
