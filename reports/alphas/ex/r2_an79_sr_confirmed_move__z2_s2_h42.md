# r2_an79_sr_confirmed_move__z2_s2_h42

As z2_s2, DECAY over 42 sessions.

Family AN, catalogue idea AN79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.81** |
| Sharpe, gross, unsmoothed | 0.81 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.43 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.85 / 0.85 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -25% / 13% / 11% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 1.35 |
| IC t-stat (Newey-West, 10 lags) | 4.33 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0041 / 4.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.60 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | 0.43% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / 0.41% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.81 | 0.64 |
| best-gross half-life | 0 | 20 |
| Sharpe, gross, unsmoothed | 0.81 | 0.57 |
| residual Sharpe after momentum and reversal | 0.43 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.85 | 0.66 |
| rank IC x 100 | 0.26 | 0.31 |
| IC t-stat | 4.33 | 4.35 |
| P&L t-stat, gross, unsmoothed | 2.60 | 1.88 |
| Sharpe, gross, best-net half-life | 0.69 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.33 |
| best-net half-life | 20 | 40 |
| style R² | 0.11 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.81 | **0.43** | 0.14 | 0.25 | 0.26 |
| unsmoothed (h0) | 0.81 | 0.43 | 0.14 | 0.25 | 0.26 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.08 | 0.09 | -0.03 | 0.01 | 0.09 | 0.21 | -0.16 | 0.16 | -0.01 | -0.12 | -0.03 | 0.01 | -0.01 | 0.16 | 0.11 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.10 | 0.81 | -0.23% | 1.81% | 14.4% |
| 2 | -0.01 | 0.68 | -0.02% | 1.22% | 9.7% |
| 5 | 0.07 | 0.67 | 0.15% | 0.96% | 7.6% |
| 10 | 0.17 | 0.69 | 0.32% | 0.77% | 6.1% |
| 20 | 0.23 | 0.69 | 0.43% | 0.60% | 4.8% |
| 40 | 0.19 | 0.59 | 0.34% | 0.48% | 3.8% |
| 60 | 0.12 | 0.50 | 0.21% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.25 | 0.26 | 0.24 | 0.25 | 0.24 | 0.22 | 0.21 | 0.20 | 0.19 | 0.17 | 0.15 | 0.16 | 0.18 | 0.19 | 0.19 | 0.14 | 0.13 | 0.11 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 0.68 | -0.55 | 0.68 | -0.55 | 1.25 | 0.74 |
| 2013 | 0.43 | 1.92 | 0.42 | 1.92 | 0.42 | 2.02 | 1.29 |
| 2014 | 0.23 | -0.34 | -1.28 | -0.34 | -1.28 | -0.62 | -1.02 |
| 2015 | -0.17 | -0.40 | -1.33 | -0.40 | -1.33 | 0.28 | -0.17 |
| 2016 | 0.71 | 0.98 | -0.01 | 0.98 | -0.01 | 0.39 | -0.09 |
| 2017 | 0.14 | 0.72 | -0.37 | 0.72 | -0.37 | 0.38 | -0.09 |
| 2018 | 0.09 | 1.07 | -0.19 | 1.07 | -0.19 | 2.15 | 1.61 |
| 2019 | 0.07 | 1.18 | 0.13 | 1.18 | 0.13 | -0.68 | -1.14 |
| 2020 | 0.26 | 1.09 | 0.54 | 1.09 | 0.54 | 1.24 | 0.84 |
| 2021 | 0.53 | 1.73 | 0.95 | 1.73 | 0.95 | 1.28 | 0.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.81

- Top 1% of name-days: -25% of the gross P&L (13% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 1.89% against 1.83%).
- Against the market: long side 1.06% a year (Sharpe 0.50), short side 0.78% (Sharpe 0.48; positive = its names lagged the market); long share 58%. Raw: long 8.93%, short -7.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.41% | 0.48 | 0.14 |
| mid | 29% | 0.53% | 0.46 | 0.33 |
| high | 49% | 0.90% | 0.60 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.089% | 4.9% | 1227 |
| AVII@2004-01-02 | SRPT | -0.084% | -4.6% | 1565 |
| SOLR@2008-07-24 |  | 0.060% | 3.3% | 347 |
| WDC@2004-01-02 | WDC | 0.057% | 3.1% | 1893 |
| CWEI@2004-01-02 | CWEI | -0.056% | -3.1% | 544 |
| ESPR@2013-06-26 | ESPR | -0.055% | -3.0% | 1071 |
| FTNT@2009-11-18 | FTNT | 0.054% | 3.0% | 1884 |
| SAGE@2014-07-18 | SAGE | 0.048% | 2.6% | 767 |
| NVAX@2004-01-02 | NVAX | 0.047% | 2.6% | 403 |
| GME@2004-01-02 | GME | 0.044% | 2.4% | 1412 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00439 | -92.8% | 0.4075% | 2.2% | yes |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00526 | 74.1% | -0.3899% | -2.1% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00325 | -87.3% | 0.2842% | 1.6% | yes |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00432 | -55.0% | 0.2375% | 1.3% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.00436 | 51.2% | -0.2235% | -1.2% |  |
| 2017-01-25 | ACAT@2004-01-02 | ACAT | 0.00528 | 41.7% | 0.2201% | 1.2% |  |
| 2016-04-15 | PTCT@2013-06-20 | PTCT | -0.00492 | 43.2% | -0.2126% | -1.2% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.00412 | -51.5% | 0.2119% | 1.2% |  |
| 2020-10-05 | MYOK@2015-10-29 | MYOK | -0.00361 | 57.8% | -0.2087% | -1.1% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00280 | 74.6% | -0.2086% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.22 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **94,775**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
