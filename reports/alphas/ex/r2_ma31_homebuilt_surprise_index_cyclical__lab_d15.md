# r2_ma31_homebuilt_surprise_index_cyclical__lab_d15

Home-built surprise index x cyclical exposure: first prints of payrolls, unemployment, claims, retail sales, industrial production, capital-goods orders, housing starts, permits, new home sales, the Philadelphia and Empire surveys (strict ALFRED vintages) and GDPNow revisions, each against its real-time trend, standardised, summed and decayed; the index's time-series z-score times the stock's within-industry exposure to cyclical minus defensive sectors: labour-only index, decay 15.

Family MA, catalogue idea MA31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.54 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.57 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 33% / 11% / -6% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.31 |
| IC t-stat (Newey-West, 10 lags) | 0.98 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0012 / 0.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.50 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.54 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -0.85 |
| annual return, net of 5 bps | -0.47% |
| daily turnover | 5.5% |
| cost-model cost a year | 1.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.75% / -0.28% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.59.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.26 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.49 | 0.18 |
| residual Sharpe after momentum and reversal | 0.54 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.25 |
| rank IC x 100 | 0.12 | 0.01 |
| IC t-stat | 0.98 | 0.06 |
| P&L t-stat, gross, unsmoothed | 1.50 | 0.57 |
| Sharpe, gross, best-net half-life | 0.25 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | -0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.57 | **0.54** | 0.03 | 0.00 | 0.01 |
| unsmoothed (h0) | 0.49 | 0.47 | 0.03 | 0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.08 | 0.01 | -0.05 | 0.03 | 0.03 | 0.19 | 0.01 | 0.10 | 0.04 | -0.09 | -0.17 | -0.09 | -0.13 | 0.06 | 0.07 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.68 | 0.49 | -1.36% | 2.08% | 16.5% |
| 2 | -0.54 | 0.57 | -1.08% | 1.96% | 15.5% |
| 5 | -0.69 | 0.32 | -1.35% | 1.73% | 13.7% |
| 10 | -0.54 | 0.31 | -1.04% | 1.40% | 11.1% |
| 20 | -0.64 | 0.06 | -1.24% | 1.10% | 8.7% |
| 40 | -0.32 | 0.22 | -0.62% | 0.80% | 6.3% |
| 60 | -0.25 | 0.25 | -0.47% | 0.69% | 5.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.15 | 0.10 | 0.11 | 0.07 | 0.03 | -0.00 | 0.04 | 0.09 | 0.12 | 0.13 | 0.15 | 0.10 | 0.00 | -0.01 | 0.02 | 0.06 | 0.11 | 0.06 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.19 | 3.71 | 2.34 | 4.27 | 2.90 | 1.52 | 0.78 |
| 2013 | 0.12 | -0.12 | -1.77 | 0.33 | -1.20 | 0.82 | -0.12 |
| 2014 | -0.03 | 1.42 | -0.49 | 0.47 | -1.45 | -0.26 | -1.03 |
| 2015 | -0.01 | -0.15 | -1.28 | -0.01 | -1.33 | 1.74 | 1.33 |
| 2016 | 0.18 | 1.03 | 0.15 | 0.70 | -0.29 | -0.89 | -1.22 |
| 2017 | -0.59 | -1.93 | -3.11 | -1.23 | -2.41 | -0.95 | -1.36 |
| 2018 | 0.20 | -0.42 | -2.15 | 0.98 | -1.05 | -0.81 | -1.60 |
| 2019 | 0.34 | 1.98 | 0.72 | 0.60 | -0.55 | 0.24 | -0.17 |
| 2020 | 0.05 | 1.31 | 0.81 | 0.78 | 0.15 | 1.04 | 0.61 |
| 2021 | -0.21 | -0.97 | -1.69 | -0.98 | -1.77 | 0.20 | -0.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.57

- Top 1% of name-days: 33% of the gross P&L (11% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.11% against 1.12%).
- Against the market: long side 1.02% a year (Sharpe 0.82), short side 0.10% (Sharpe 0.08; positive = its names lagged the market); long share 91%. Raw: long 8.89%, short -7.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.35% | 0.33 | 0.31 |
| mid | 29% | 0.32% | 0.32 | 0.33 |
| high | 40% | 0.45% | 0.39 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LPI@2011-12-15 | LPI | -0.089% | -7.9% | 1281 |
| EXAS@2004-01-02 | EXAS | -0.031% | -2.7% | 2475 |
| BLUE@2013-06-19 | BLUE | -0.030% | -2.7% | 1551 |
| MGNX@2013-10-10 | MGNX | 0.030% | 2.7% | 1425 |
| TPX@2004-01-02 | TPX | 0.030% | 2.6% | 2517 |
| ITCI@2014-01-31 | ITCI | -0.028% | -2.5% | 1278 |
| CHEF@2011-07-28 | CHEF | 0.028% | 2.5% | 480 |
| AVM@2004-01-02 |  | 0.027% | 2.4% | 2244 |
| STRA@2004-01-02 | STRA | 0.027% | 2.4% | 2517 |
| ANGI@2011-11-17 | ANGI | -0.027% | -2.4% | 1718 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-08-04 | LPI@2011-12-15 | LPI | 0.08046 | -10.8% | -0.8710% | -7.8% |  |
| 2020-03-03 | NVAX@2004-01-02 | NVAX | -0.04598 | -10.3% | 0.4744% | 4.2% |  |
| 2018-01-02 | BAS@2005-12-09 | BAS | -0.06750 | 4.6% | -0.3106% | -2.8% |  |
| 2016-04-04 | NVAX@2004-01-02 | NVAX | 0.08222 | -3.1% | -0.2546% | -2.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00129 | 171.6% | 0.2208% | 2.0% |  |
| 2021-08-04 | WLL@2004-01-02 | WLL | 0.03278 | -6.0% | -0.1977% | -1.8% |  |
| 2016-04-04 | PIR@2004-01-02 | PIR | 0.04632 | -3.9% | -0.1792% | -1.6% |  |
| 2013-05-06 | MTG@2004-01-02 | MTG | -0.03643 | 4.8% | -0.1731% | -1.5% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00179 | 95.9% | -0.1715% | -1.5% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00194 | -84.5% | -0.1642% | -1.5% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.49

- Top 1% of name-days: 13% of the gross P&L (11% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 0.91% against 0.96%).
- Against the market: long side 0.97% a year (Sharpe 0.81), short side -0.01% (Sharpe -0.01; positive = its names lagged the market); long share 101%. Raw: long 8.84%, short -7.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 0.38% | 0.38 | 0.31 |
| mid | 28% | 0.27% | 0.28 | 0.33 |
| high | 32% | 0.31% | 0.27 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVM@2004-01-02 |  | 0.041% | 4.3% | 2244 |
| MGNX@2013-10-10 | MGNX | 0.034% | 3.5% | 1425 |
| OMI@2004-01-02 | OMI | -0.031% | -3.2% | 2367 |
| ANGI@2011-11-17 | ANGI | -0.030% | -3.2% | 1718 |
| TPX@2004-01-02 | TPX | 0.029% | 3.0% | 2517 |
| HIIQ@2013-02-08 |  | -0.029% | -3.0% | 438 |
| CHEF@2011-07-28 | CHEF | 0.028% | 2.9% | 480 |
| MTDR@2012-02-02 | MTDR | 0.027% | 2.8% | 1677 |
| PTCT@2013-06-20 | PTCT | 0.026% | 2.7% | 1509 |
| NANO@2004-01-02 | ONTO | -0.026% | -2.7% | 1717 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00128 | 171.6% | 0.2189% | 2.3% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00192 | -84.5% | -0.1623% | -1.7% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00126 | 121.7% | -0.1528% | -1.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00061 | 230.9% | 0.1412% | 1.5% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00144 | -86.4% | 0.1247% | 1.3% | yes |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00099 | 124.5% | -0.1233% | -1.3% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00131 | 88.3% | 0.1155% | 1.2% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00127 | -89.9% | -0.1144% | -1.2% | yes |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00120 | 92.4% | -0.1113% | -1.2% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00120 | 91.1% | 0.1096% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.14 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **71,619**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
