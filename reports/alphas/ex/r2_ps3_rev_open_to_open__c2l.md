# r2_ps3_rev_open_to_open__c2l

Benchmark: minus the residual move close(t-1) -> 15:30(t) over sigma (today only, the freshest reversal at 15:30).

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.84** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.39 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.90 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 59% / 14% / -1% |
| rank IC (1 session ahead), mean | 0.0055 |
| IC information ratio, annualised | 1.30 |
| IC t-stat (Newey-West, 10 lags) | 3.25 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0055 / 3.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.44 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.82 |
| Sharpe, net, traded one session later | -0.51 |
| Sharpe, net of the cost model ($100M) | -1.75 |
| annual return, net of 5 bps | -1.33% |
| daily turnover | 28.7% |
| cost-model cost a year | 9.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.61% / 0.94% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.84 | 0.52 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.51 | 0.15 |
| residual Sharpe after momentum and reversal | 0.39 | -0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.90 | 0.56 |
| rank IC x 100 | 0.55 | 0.58 |
| IC t-stat | 3.25 | 2.82 |
| P&L t-stat, gross, unsmoothed | 1.44 | 0.51 |
| Sharpe, gross, best-net half-life | 0.59 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 | -0.25 |
| best-net half-life | 20 | 40 |
| style R² | 0.71 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.84 | **0.39** | -0.06 | 0.96 | 0.71 |
| unsmoothed (h0) | 0.51 | 0.25 | 0.04 | 0.28 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.38 | 0.38 | 0.07 | -0.11 | 0.08 | 0.23 | -0.34 | -0.70 | -0.07 | -0.32 | 0.17 | 0.28 | 0.17 | 0.18 | -0.04 | 0.71 | -1.87 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.73 | 0.51 | -15.40% | 16.82% | 133.5% |
| 2 | -1.71 | 0.82 | -6.97% | 10.04% | 79.7% |
| 5 | -0.82 | 0.84 | -3.49% | 6.85% | 54.4% |
| 10 | -0.44 | 0.78 | -1.89% | 4.99% | 39.6% |
| 20 | -0.31 | 0.59 | -1.33% | 3.61% | 28.7% |
| 40 | -0.33 | 0.33 | -1.45% | 2.64% | 20.9% |
| 60 | -0.38 | 0.18 | -1.69% | 2.23% | 17.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.55 | -0.04 | -0.04 | 0.10 | -0.18 | -0.15 | -0.04 | -0.03 | -0.05 | -0.22 | -0.12 | 0.05 | 0.09 | 0.13 | -0.14 | -0.14 | 0.02 | 0.03 | -0.02 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | 2.06 | -1.70 | -0.25 | -10.73 | 2.30 | 0.72 |
| 2013 | 0.34 | 1.24 | -2.97 | 0.25 | -10.80 | 0.39 | -1.48 |
| 2014 | 0.59 | -0.32 | -2.68 | -0.01 | -7.72 | -0.79 | -1.89 |
| 2015 | 0.82 | 0.38 | -1.93 | 0.73 | -6.23 | -0.63 | -1.67 |
| 2016 | 1.28 | 1.55 | -0.87 | 2.28 | -3.74 | 1.70 | 0.41 |
| 2017 | 0.91 | 1.18 | -2.21 | 1.35 | -7.50 | 0.60 | -1.00 |
| 2018 | 0.33 | 1.89 | -1.25 | 1.38 | -7.10 | 0.37 | -1.06 |
| 2019 | 0.21 | 0.08 | -2.53 | -0.70 | -8.21 | 1.41 | 0.00 |
| 2020 | 0.55 | 1.64 | 0.91 | 0.28 | -2.12 | 1.07 | 0.66 |
| 2021 | 0.70 | 0.34 | -0.91 | 0.62 | -3.42 | 0.39 | -0.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.84

- Top 1% of name-days: 59% of the gross P&L (14% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 3.71% against 3.61%).
- Against the market: long side 1.87% a year (Sharpe 0.80), short side 1.74% (Sharpe 0.84; positive = its names lagged the market); long share 52%. Raw: long 9.74%, short -6.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 1.27% | 0.83 | 0.33 |
| mid | 36% | 1.31% | 0.80 | 0.34 |
| high | 28% | 1.02% | 0.59 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.054% | -1.5% | 2285 |
| ICPT@2012-10-11 | ICPT | -0.041% | -1.1% | 2014 |
| AMC@2013-12-18 | AMC | -0.040% | -1.1% | 1491 |
| IPOA@2017-09-29 | SPCE | -0.034% | -0.9% | 545 |
| INSM@2004-01-02 | INSM | 0.033% | 0.9% | 2055 |
| BZH@2004-01-02 | BZH | 0.031% | 0.9% | 2307 |
| SUPN@2012-05-01 | SUPN | 0.030% | 0.8% | 1638 |
| MBI@2004-01-02 | MBI | -0.028% | -0.8% | 2517 |
| GCO@2004-01-02 | GCO | 0.026% | 0.7% | 2517 |
| ALLK@2018-07-19 | ALLK | 0.026% | 0.7% | 610 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00130 | 281.1% | -0.3653% | -1.0% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00298 | 110.5% | 0.3292% | 0.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00229 | 134.8% | -0.3082% | -0.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00240 | 95.2% | -0.2289% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00140 | 130.4% | 0.1821% | 0.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00189 | 92.7% | -0.1755% | -0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00136 | 119.6% | 0.1628% | 0.5% |  |
| 2019-12-03 | CLVS@2011-11-16 | CLVS | -0.00541 | -29.0% | 0.1568% | 0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00134 | 112.4% | -0.1509% | -0.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00099 | 151.2% | -0.1500% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.51

- Top 1% of name-days: -33% of the gross P&L (12% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.79% against 1.67%).
- Against the market: long side 0.41% a year (Sharpe 0.23), short side 1.25% (Sharpe 0.78; positive = its names lagged the market); long share 25%. Raw: long 8.30%, short -6.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 103% | 1.72% | 1.32 | 0.33 |
| mid | 7% | 0.12% | 0.08 | 0.34 |
| high | -11% | -0.18% | -0.14 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASPS@2009-08-10 | ASPS | -0.042% | -2.5% | 2185 |
| BAS@2005-12-09 | BAS | -0.041% | -2.5% | 1383 |
| GES@2004-01-02 | GES | 0.033% | 2.0% | 2517 |
| Z@2011-07-20 | Z | -0.033% | -2.0% | 2391 |
| HNI@2004-01-02 | HNI | 0.031% | 1.9% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.028% | -1.7% | 2013 |
| AMC@2013-12-18 | AMC | -0.028% | -1.7% | 1491 |
| PTEN@2004-01-02 | PTEN | -0.027% | -1.6% | 2096 |
| GDOT@2010-07-22 | GDOT | 0.027% | 1.6% | 2517 |
| HIIQ@2013-02-08 |  | -0.026% | -1.6% | 747 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00149 | 134.8% | -0.2006% | -1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00085 | 230.9% | -0.1959% | -1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00111 | 171.6% | -0.1912% | -1.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00065 | 281.1% | -0.1831% | -1.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00182 | 95.2% | -0.1736% | -1.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00151 | 108.0% | 0.1627% | 1.0% |  |
| 2018-12-27 | WATT@2014-03-28 | WATT | 0.00249 | 53.7% | 0.1336% | 0.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00066 | 199.7% | 0.1322% | 0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00099 | 130.0% | -0.1290% | -0.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00102 | 124.5% | 0.1276% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.73 | 0.30 | 0.64 |

## Trials

Trials in this window, every evaluation counted: **6,274**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
