# r2_ps11_voltime_rev__mkt

PS11 main with q over its cross-sectional median that day (market-wide volume removed).

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.86** |
| Sharpe, gross, unsmoothed | 0.86 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.49 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.87 / 0.87 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 68% / 12% / -0% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.10 |
| IC t-stat (Newey-West, 10 lags) | 0.29 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.14 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.37 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | 0.01% |
| daily turnover | 13.8% |
| cost-model cost a year | 4.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.30% / 0.70% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.86 | 0.69 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.86 | 0.69 |
| residual Sharpe after momentum and reversal | 0.49 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.70 |
| rank IC x 100 | 0.04 | 0.14 |
| IC t-stat | 0.29 | 0.73 |
| P&L t-stat, gross, unsmoothed | 2.14 | 1.87 |
| Sharpe, gross, best-net half-life | 0.52 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 | -0.01 |
| best-net half-life | 20 | 20 |
| style R² | 0.59 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.86 | **0.49** | 0.01 | 0.87 | 0.93 |
| unsmoothed (h0) | 0.86 | 0.49 | 0.01 | 0.87 | 0.93 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.37 | 0.05 | -0.13 | 0.05 | 0.24 | -0.45 | -0.49 | -0.16 | -0.30 | 0.20 | 0.31 | 0.21 | 0.09 | -0.11 | 0.59 | -0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.37 | 0.86 | -4.66% | 7.32% | 58.1% |
| 2 | -0.54 | 0.75 | -1.88% | 4.26% | 33.8% |
| 5 | -0.21 | 0.72 | -0.75% | 3.07% | 24.4% |
| 10 | -0.01 | 0.69 | -0.04% | 2.33% | 18.5% |
| 20 | 0.00 | 0.52 | 0.01% | 1.73% | 13.8% |
| 40 | -0.10 | 0.27 | -0.42% | 1.30% | 10.3% |
| 60 | -0.18 | 0.13 | -0.79% | 1.11% | 8.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.02 | -0.04 | -0.14 | -0.14 | -0.10 | -0.13 | -0.07 | -0.07 | 0.05 | 0.09 | 0.03 | -0.04 | -0.11 | -0.06 | -0.03 | -0.05 | -0.04 | -0.09 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 2.53 | -2.31 | 2.53 | -2.31 | 1.72 | 0.91 |
| 2013 | 0.30 | 2.41 | -3.33 | 2.41 | -3.33 | 0.04 | -0.93 |
| 2014 | -0.24 | -0.50 | -4.17 | -0.50 | -4.17 | -0.82 | -1.45 |
| 2015 | -0.10 | 0.75 | -2.46 | 0.75 | -2.46 | -0.91 | -1.43 |
| 2016 | -0.44 | -0.39 | -3.67 | -0.39 | -3.67 | 1.35 | 0.63 |
| 2017 | 0.26 | 0.75 | -3.38 | 0.75 | -3.38 | 0.87 | 0.03 |
| 2018 | 0.26 | 1.26 | -2.50 | 1.26 | -2.50 | -0.15 | -0.86 |
| 2019 | -0.53 | -0.46 | -3.95 | -0.46 | -3.95 | 1.96 | 1.24 |
| 2020 | 0.71 | 2.11 | 1.15 | 2.11 | 1.15 | 0.75 | 0.51 |
| 2021 | -0.02 | 0.51 | -1.32 | 0.51 | -1.32 | 1.02 | 0.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.86

- Top 1% of name-days: 68% of the gross P&L (12% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 2.85% against 2.91%).
- Against the market: long side 1.62% a year (Sharpe 0.88), short side 1.29% (Sharpe 0.79; positive = its names lagged the market); long share 56%. Raw: long 9.48%, short -6.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.60% | 0.46 | 0.33 |
| mid | 42% | 1.24% | 0.91 | 0.34 |
| high | 37% | 1.07% | 0.80 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.041% | -1.4% | 2285 |
| VRX@2004-01-02 | BHC | 0.034% | 1.2% | 2517 |
| CVI@2007-10-23 | CVI | -0.031% | -1.1% | 2517 |
| GCO@2004-01-02 | GCO | 0.030% | 1.0% | 2517 |
| CWEI@2004-01-02 |  | -0.029% | -1.0% | 1337 |
| ICPT@2004-01-02 | ICPT | -0.028% | -1.0% | 2013 |
| SLCA@2012-02-01 | SLCA | 0.028% | 1.0% | 1740 |
| CAKE@2004-01-02 | CAKE | 0.027% | 0.9% | 2517 |
| CSTM@2013-05-23 | CSTM | 0.027% | 0.9% | 1702 |
| UNFI@2004-01-02 | UNFI | -0.027% | -0.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00098 | 171.6% | 0.1674% | 0.6% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00057 | 281.1% | -0.1595% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00086 | 145.0% | 0.1243% | 0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00111 | 109.7% | 0.1223% | 0.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00101 | 108.0% | -0.1095% | -0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00091 | 119.6% | 0.1093% | 0.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00055 | 193.5% | 0.1056% | 0.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00051 | 199.7% | -0.1009% | -0.3% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00182 | -51.9% | 0.0946% | 0.3% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00107 | -87.3% | -0.0932% | -0.3% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | 0.05 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **4,314**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
