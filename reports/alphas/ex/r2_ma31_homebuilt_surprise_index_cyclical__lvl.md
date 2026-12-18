# r2_ma31_homebuilt_surprise_index_cyclical__lvl

Home-built surprise index x cyclical exposure: first prints of payrolls, unemployment, claims, retail sales, industrial production, capital-goods orders, housing starts, permits, new home sales, the Philadelphia and Empire surveys (strict ALFRED vintages) and GDPNow revisions, each against its real-time trend, standardised, summed and decayed; the index's time-series z-score times the stock's within-industry exposure to cyclical minus defensive sectors: activity series as 100 x log level against the mean of the previous three (in place of the monthly change against the previous three changes).

Family MA, catalogue idea MA31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.17** |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.11 / 0.11 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.12 / 0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 40% / 11% / 59% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.02 |
| IC t-stat (Newey-West, 10 lags) | -0.05 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.50 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.64 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.85 |
| Sharpe, net, traded one session later | -0.81 |
| Sharpe, net of the cost model ($100M) | -2.01 |
| annual return, net of 5 bps | -1.28% |
| daily turnover | 10.6% |
| cost-model cost a year | 4.50% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.64% / -0.34% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.30.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.17 | 0.07 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.17 | -0.11 |
| residual Sharpe after momentum and reversal | 0.11 | -0.00 |
| Sharpe, gross, returns clipped at ±30% | 0.12 | 0.05 |
| rank IC x 100 | -0.01 | -0.16 |
| IC t-stat | -0.05 | -0.71 |
| P&L t-stat, gross, unsmoothed | 0.50 | -0.35 |
| Sharpe, gross, best-net half-life | 0.15 | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.64 | -0.28 |
| best-net half-life | 2 | 60 |
| style R² | 0.02 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.17 | **0.11** | 0.05 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.17 | 0.11 | 0.05 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.00 | -0.00 | -0.02 | 0.04 | 0.01 | 0.08 | -0.03 | 0.09 | 0.02 | -0.04 | -0.07 | -0.04 | -0.08 | 0.04 | 0.02 | -0.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.85 | 0.17 | -1.68% | 1.76% | 14.0% |
| 2 | -0.64 | 0.15 | -1.28% | 1.33% | 10.6% |
| 5 | -0.64 | 0.04 | -1.24% | 1.06% | 8.4% |
| 10 | -0.96 | -0.35 | -1.86% | 0.93% | 7.4% |
| 20 | -0.94 | -0.43 | -1.82% | 0.73% | 5.8% |
| 40 | -0.93 | -0.53 | -1.81% | 0.54% | 4.3% |
| 60 | -0.84 | -0.47 | -1.65% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.01 | -0.08 | -0.04 | -0.06 | 0.01 | -0.10 | -0.14 | -0.14 | -0.11 | -0.09 | -0.14 | -0.12 | -0.17 | -0.19 | -0.18 | -0.14 | -0.14 | -0.21 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.70 | 2.57 | 1.25 | 2.57 | 1.25 | 2.08 | 0.71 |
| 2013 | 0.32 | 1.49 | -0.02 | 1.49 | -0.02 | 0.70 | -0.53 |
| 2014 | -0.32 | -1.17 | -3.00 | -1.17 | -3.00 | -1.26 | -2.40 |
| 2015 | -0.29 | -0.32 | -1.18 | -0.32 | -1.18 | -0.59 | -1.29 |
| 2016 | 0.09 | 0.26 | -0.70 | 0.26 | -0.70 | -0.26 | -0.84 |
| 2017 | -0.06 | -0.13 | -1.52 | -0.13 | -1.52 | -0.26 | -1.29 |
| 2018 | -0.08 | 0.27 | -1.00 | 0.27 | -1.00 | 0.81 | -0.14 |
| 2019 | 0.08 | 0.05 | -0.76 | 0.05 | -0.76 | 1.21 | 0.47 |
| 2020 | -0.59 | -0.48 | -0.98 | -0.48 | -0.98 | -0.22 | -0.72 |
| 2021 | 0.10 | 0.18 | -0.68 | 0.18 | -0.68 | 0.15 | -0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.17

- Top 1% of name-days: 40% of the gross P&L (11% of the absolute contributions); top 10 names: 59%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.23% against 0.33%).
- Against the market: long side 0.66% a year (Sharpe 0.55), short side -0.32% (Sharpe -0.27; positive = its names lagged the market); long share 197%. Raw: long 8.52%, short -8.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 210% | 0.69% | 0.68 | 0.31 |
| mid | -108% | -0.36% | -0.37 | 0.33 |
| high | -2% | -0.01% | -0.01 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.045% | 13.6% | 1425 |
| MTDR@2012-02-02 | MTDR | 0.041% | 12.4% | 1677 |
| ERI@2014-09-22 | CZR | 0.032% | 9.6% | 858 |
| OMI@2004-01-02 | OMI | -0.029% | -8.9% | 2367 |
| TSRO@2012-06-28 |  | 0.028% | 8.5% | 1089 |
| CHEF@2011-07-28 | CHEF | 0.027% | 8.1% | 480 |
| WOR@2004-01-02 | WOR | 0.026% | 7.9% | 2517 |
| PTCT@2013-06-20 | PTCT | 0.026% | 7.9% | 1509 |
| BPOP@2004-01-02 | BPOP | 0.026% | 7.7% | 2412 |
| HAL@2004-01-02 | HAL | -0.025% | -7.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00128 | 171.6% | 0.2189% | 6.6% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00192 | -84.5% | -0.1623% | -4.9% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00126 | 121.7% | -0.1528% | -4.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00061 | 230.9% | 0.1412% | 4.3% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00144 | -86.4% | 0.1247% | 3.8% | yes |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00099 | 124.5% | -0.1233% | -3.7% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00131 | 88.3% | 0.1155% | 3.5% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00127 | -89.9% | 0.1144% | 3.5% | yes |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00120 | 92.4% | 0.1113% | 3.4% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00120 | 91.1% | 0.1096% | 3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.00 | -0.17 |

## Trials

Trials in this window, every evaluation counted: **70,926**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
