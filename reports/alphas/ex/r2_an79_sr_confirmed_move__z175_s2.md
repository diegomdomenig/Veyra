# r2_an79_sr_confirmed_move__z175_s2

As z2_s2 with |z[d]| >= 1.75.

Family AN, catalogue idea AN79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.99** |
| Sharpe, gross, unsmoothed | 0.99 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.60 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.01 / 1.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -3% / 13% / 5% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 1.27 |
| IC t-stat (Newey-West, 10 lags) | 4.08 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0041 / 3.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.10 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.36 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | 0.27% |
| daily turnover | 6.3% |
| cost-model cost a year | 1.45% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.02% / 0.29% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.99 | 0.65 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.99 | 0.65 |
| residual Sharpe after momentum and reversal | 0.60 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 1.01 | 0.67 |
| rank IC x 100 | 0.26 | 0.30 |
| IC t-stat | 4.08 | 3.74 |
| P&L t-stat, gross, unsmoothed | 3.10 | 2.13 |
| Sharpe, gross, best-net half-life | 0.69 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.26 |
| best-net half-life | 20 | 60 |
| style R² | 0.12 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.99 | **0.60** | 0.13 | 0.35 | 0.33 |
| unsmoothed (h0) | 0.99 | 0.60 | 0.13 | 0.35 | 0.33 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.15 | 0.06 | -0.05 | 0.03 | 0.12 | 0.12 | -0.25 | 0.13 | -0.07 | -0.07 | 0.03 | 0.05 | 0.04 | 0.13 | 0.12 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.36 | 0.99 | -0.91% | 3.14% | 24.9% |
| 2 | -0.10 | 0.85 | -0.23% | 1.95% | 15.5% |
| 5 | -0.02 | 0.77 | -0.03% | 1.44% | 11.4% |
| 10 | 0.07 | 0.74 | 0.14% | 1.09% | 8.6% |
| 20 | 0.14 | 0.69 | 0.27% | 0.80% | 6.3% |
| 40 | 0.14 | 0.60 | 0.25% | 0.60% | 4.8% |
| 60 | 0.10 | 0.54 | 0.18% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.23 | 0.22 | 0.21 | 0.22 | 0.18 | 0.16 | 0.14 | 0.12 | 0.11 | 0.12 | 0.12 | 0.12 | 0.14 | 0.18 | 0.15 | 0.11 | 0.08 | 0.05 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 0.23 | -1.65 | 0.23 | -1.65 | 1.24 | 0.54 |
| 2013 | 0.44 | 1.52 | -0.75 | 1.52 | -0.75 | 2.22 | 1.27 |
| 2014 | 0.08 | -0.02 | -1.62 | -0.02 | -1.62 | -0.80 | -1.27 |
| 2015 | -0.13 | 0.10 | -1.30 | 0.10 | -1.30 | 0.24 | -0.27 |
| 2016 | 0.57 | 1.59 | 0.14 | 1.59 | 0.14 | 0.60 | 0.01 |
| 2017 | 0.29 | 1.21 | -0.50 | 1.21 | -0.50 | 0.80 | 0.22 |
| 2018 | -0.11 | -0.22 | -2.04 | -0.22 | -2.04 | 1.72 | 1.04 |
| 2019 | 0.31 | 2.31 | 0.71 | 2.31 | 0.71 | -0.19 | -0.78 |
| 2020 | 0.20 | 0.99 | 0.22 | 0.99 | 0.22 | 0.86 | 0.42 |
| 2021 | 0.71 | 2.28 | 1.16 | 2.28 | 1.16 | 1.40 | 0.93 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.99

- Top 1% of name-days: -3% of the gross P&L (13% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 2.47% against 2.48%).
- Against the market: long side 1.26% a year (Sharpe 0.56), short side 1.22% (Sharpe 0.68; positive = its names lagged the market); long share 51%. Raw: long 9.12%, short -6.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.58% | 0.64 | 0.14 |
| mid | 38% | 0.94% | 0.71 | 0.34 |
| high | 39% | 0.96% | 0.61 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.097% | 3.9% | 859 |
| AVII@2004-01-02 | SRPT | -0.078% | -3.2% | 1149 |
| SWN@2004-01-02 | SWN | -0.063% | -2.5% | 1165 |
| JWN@2004-01-02 | JWN | 0.058% | 2.3% | 1649 |
| WDC@2004-01-02 | WDC | 0.055% | 2.2% | 1447 |
| SNTA@2007-02-06 | MDGL | 0.055% | 2.2% | 816 |
| SHOP@2015-05-21 | SHOP | -0.053% | -2.2% | 1018 |
| SOLR@2008-07-24 |  | 0.053% | 2.1% | 290 |
| FTNT@2009-11-18 | FTNT | 0.051% | 2.0% | 1414 |
| GIII@2004-01-02 | GIII | -0.049% | -2.0% | 1055 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00347 | 145.0% | 0.5026% | 2.0% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00478 | -87.3% | 0.4174% | 1.7% | yes |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00591 | -62.2% | -0.3676% | -1.5% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00375 | -92.8% | 0.3480% | 1.4% | yes |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00339 | 95.1% | -0.3219% | -1.3% |  |
| 2016-05-02 | AVII@2004-01-02 | SRPT | -0.01056 | 26.3% | -0.2775% | -1.1% |  |
| 2014-09-17 | AUXL@2004-07-23 | AUXL | -0.00584 | 44.9% | -0.2621% | -1.1% |  |
| 2018-07-25 | NVRO@2014-11-06 | NVRO | -0.00724 | 35.7% | -0.2585% | -1.0% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00347 | 74.3% | -0.2583% | -1.0% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.00483 | 51.2% | -0.2474% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.22 | 0.36 |

## Trials

Trials in this window, every evaluation counted: **94,719**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
