# r2_pm59_seasonality_resid__hit_y2to4_n10

Hit rate over years 2-4 on the coming 10-session window.

Family PM, catalogue idea PM59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.47 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.45 / 0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -33% / 12% / -8% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 1.01 |
| IC t-stat (Newey-West, 10 lags) | 3.21 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0021 / 3.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.68 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.35 |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -1.12 |
| annual return, net of 5 bps | -0.90% |
| daily turnover | 6.8% |
| cost-model cost a year | 2.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.06% / 0.15% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.41 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.52 | 0.41 |
| residual Sharpe after momentum and reversal | 0.47 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.45 | 0.40 |
| rank IC x 100 | 0.21 | 0.23 |
| IC t-stat | 3.21 | 2.87 |
| P&L t-stat, gross, unsmoothed | 1.68 | 1.25 |
| Sharpe, gross, best-net half-life | 0.10 | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 | -0.32 |
| best-net half-life | 60 | 60 |
| style R² | 0.34 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.52 | **0.47** | 0.03 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.52 | 0.47 | 0.03 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.10 | 0.05 | 0.11 | -0.05 | -0.05 | 0.28 | 0.04 | 0.48 | 0.03 | -0.28 | -0.35 | -0.19 | -0.24 | 0.23 | 0.34 | -0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.35 | 0.52 | -7.12% | 7.56% | 60.0% |
| 2 | -2.11 | 0.45 | -3.19% | 3.63% | 28.8% |
| 5 | -1.38 | 0.27 | -2.26% | 2.44% | 19.4% |
| 10 | -1.04 | 0.14 | -1.82% | 1.81% | 14.3% |
| 20 | -0.77 | 0.09 | -1.42% | 1.35% | 10.7% |
| 40 | -0.54 | 0.10 | -1.07% | 1.01% | 8.0% |
| 60 | -0.43 | 0.10 | -0.90% | 0.86% | 6.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.18 | 0.15 | 0.09 | 0.00 | 0.03 | -0.05 | -0.09 | -0.11 | -0.11 | -0.05 | -0.03 | -0.05 | -0.05 | -0.01 | -0.06 | 0.04 | 0.02 | 0.04 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.51 | 2.58 | -5.31 | 2.58 | -5.31 | 0.62 | -0.04 |
| 2013 | 0.22 | -0.26 | -8.27 | -0.26 | -8.27 | -2.34 | -3.21 |
| 2014 | 0.01 | 0.59 | -6.17 | 0.59 | -6.17 | 0.44 | -0.30 |
| 2015 | 0.62 | 2.36 | -3.99 | 2.36 | -3.99 | 1.54 | 0.84 |
| 2016 | 0.22 | -0.07 | -5.62 | -0.07 | -5.62 | -2.20 | -2.73 |
| 2017 | 0.60 | 2.94 | -4.11 | 2.94 | -4.11 | 0.03 | -0.59 |
| 2018 | -0.14 | -1.15 | -7.46 | -1.15 | -7.46 | -0.96 | -1.62 |
| 2019 | -0.20 | -0.53 | -7.14 | -0.53 | -7.14 | 0.82 | 0.28 |
| 2020 | 0.07 | -0.23 | -4.37 | -0.23 | -4.37 | 1.67 | 1.31 |
| 2021 | 0.15 | 0.23 | -4.27 | 0.23 | -4.27 | 0.02 | -0.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.52

- Top 1% of name-days: -33% of the gross P&L (12% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 0.59% against 0.69%).
- Against the market: long side 0.44% a year (Sharpe 0.56), short side 0.24% (Sharpe 0.29; positive = its names lagged the market); long share 64%. Raw: long 8.31%, short -7.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 0.47% | 0.59 | 0.33 |
| mid | 26% | 0.18% | 0.22 | 0.33 |
| high | 6% | 0.04% | 0.07 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.046% | 6.7% | 1240 |
| SPWRA@2008-09-30 | SPWR | -0.038% | -5.5% | 2331 |
| SSYS@2004-01-02 | SSYS | -0.036% | -5.1% | 2517 |
| TSRO@2012-06-28 |  | 0.032% | 4.7% | 904 |
| MGNX@2013-10-10 | MGNX | -0.031% | -4.5% | 1317 |
| TGTX@2013-05-30 | TGTX | -0.030% | -4.4% | 1247 |
| EXAS@2004-01-02 | EXAS | 0.030% | 4.4% | 2517 |
| WVE@2015-11-11 | WVE | 0.028% | 4.0% | 632 |
| GLNG@2004-01-02 | GLNG | -0.027% | -3.9% | 2517 |
| CLVS@2011-11-16 | CLVS | -0.027% | -3.9% | 1564 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00124 | 193.5% | 0.2395% | 3.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00102 | 230.9% | -0.2363% | -3.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00113 | 171.6% | 0.1937% | 2.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00131 | 146.0% | -0.1918% | -2.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00129 | 130.0% | 0.1671% | 2.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00113 | 140.1% | 0.1586% | 2.3% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00131 | 108.0% | 0.1419% | 2.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00124 | 112.4% | -0.1389% | -2.0% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00118 | 109.7% | -0.1289% | -1.9% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00127 | 99.8% | 0.1270% | 1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.16 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **46,188**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
