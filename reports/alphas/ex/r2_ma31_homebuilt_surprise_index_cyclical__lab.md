# r2_ma31_homebuilt_surprise_index_cyclical__lab

Home-built surprise index x cyclical exposure: first prints of payrolls, unemployment, claims, retail sales, industrial production, capital-goods orders, housing starts, permits, new home sales, the Philadelphia and Empire surveys (strict ALFRED vintages) and GDPNow revisions, each against its real-time trend, standardised, summed and decayed; the index's time-series z-score times the stock's within-industry exposure to cyclical minus defensive sectors: labour releases only (payrolls, unemployment rate, claims).

Family MA, catalogue idea MA31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.38 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.44 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 33% / 11% / 8% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.31 |
| IC t-stat (Newey-West, 10 lags) | 0.97 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0012 / 0.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.37 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.52 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.76 |
| annual return, net of 5 bps | -0.51% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.45% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.65% / -0.35% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.32.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.30 |
| best-gross half-life | 0 | 5 |
| Sharpe, gross, unsmoothed | 0.45 | 0.10 |
| residual Sharpe after momentum and reversal | 0.38 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.29 |
| rank IC x 100 | 0.12 | -0.02 |
| IC t-stat | 0.97 | -0.10 |
| P&L t-stat, gross, unsmoothed | 1.37 | 0.33 |
| Sharpe, gross, best-net half-life | 0.16 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 | -0.10 |
| best-net half-life | 60 | 5 |
| style R² | 0.06 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.45 | **0.38** | 0.05 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.45 | 0.38 | 0.05 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.07 | 0.01 | -0.05 | 0.03 | 0.02 | 0.19 | 0.00 | 0.10 | 0.02 | -0.08 | -0.15 | -0.10 | -0.12 | 0.06 | 0.06 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.52 | 0.45 | -1.03% | 1.65% | 13.1% |
| 2 | -0.49 | 0.42 | -0.97% | 1.55% | 12.3% |
| 5 | -0.45 | 0.40 | -0.88% | 1.40% | 11.1% |
| 10 | -0.66 | 0.07 | -1.28% | 1.15% | 9.1% |
| 20 | -0.52 | 0.07 | -0.99% | 0.87% | 6.9% |
| 40 | -0.39 | 0.07 | -0.73% | 0.62% | 4.9% |
| 60 | -0.27 | 0.16 | -0.51% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.09 | 0.05 | 0.14 | 0.09 | 0.09 | 0.03 | 0.02 | 0.09 | 0.00 | 0.10 | 0.08 | 0.11 | 0.07 | 0.03 | 0.05 | 0.05 | -0.09 | -0.09 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.93 | 3.25 | 2.22 | 3.25 | 2.22 | 0.69 | 0.06 |
| 2013 | 0.30 | 1.13 | -0.28 | 1.13 | -0.28 | 0.54 | -0.39 |
| 2014 | 0.14 | 0.36 | -1.01 | 0.36 | -1.01 | -0.53 | -1.19 |
| 2015 | -0.07 | -0.30 | -1.63 | -0.30 | -1.63 | 1.64 | 1.32 |
| 2016 | 0.31 | 1.12 | 0.26 | 1.12 | 0.26 | -0.88 | -1.12 |
| 2017 | -0.69 | -1.62 | -2.39 | -1.62 | -2.39 | -0.59 | -0.98 |
| 2018 | 0.30 | 1.33 | -0.41 | 1.33 | -0.41 | -0.45 | -1.04 |
| 2019 | 0.24 | 0.26 | -0.63 | 0.26 | -0.63 | -0.07 | -0.42 |
| 2020 | -0.15 | 0.26 | -0.28 | 0.26 | -0.28 | 1.06 | 0.63 |
| 2021 | -0.09 | -0.34 | -0.81 | -0.34 | -0.81 | 0.08 | -0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.45

- Top 1% of name-days: 33% of the gross P&L (11% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 0.84% against 0.87%).
- Against the market: long side 0.93% a year (Sharpe 0.78), short side -0.06% (Sharpe -0.05; positive = its names lagged the market); long share 106%. Raw: long 8.79%, short -7.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 63% | 0.54% | 0.54 | 0.31 |
| mid | 10% | 0.09% | 0.09 | 0.33 |
| high | 27% | 0.24% | 0.21 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | -0.035% | -4.0% | 1278 |
| MGNX@2013-10-10 | MGNX | 0.032% | 3.7% | 1425 |
| MTDR@2012-02-02 | MTDR | 0.031% | 3.6% | 1677 |
| PTCT@2013-06-20 | PTCT | 0.030% | 3.5% | 1509 |
| CHEF@2011-07-28 | CHEF | 0.029% | 3.4% | 480 |
| AVM@2004-01-02 |  | 0.029% | 3.3% | 2244 |
| ERI@2014-09-22 | CZR | 0.028% | 3.3% | 858 |
| NANO@2004-01-02 | ONTO | -0.026% | -2.9% | 1717 |
| KRA@2009-12-17 | KRA | -0.025% | -2.9% | 2475 |
| HAL@2004-01-02 | HAL | -0.025% | -2.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00128 | 171.6% | 0.2189% | 2.5% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00192 | -84.5% | -0.1623% | -1.9% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00126 | 121.7% | -0.1528% | -1.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00061 | 230.9% | 0.1412% | 1.6% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00144 | -86.4% | 0.1247% | 1.4% | yes |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00099 | 124.5% | -0.1233% | -1.4% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00131 | 88.3% | 0.1155% | 1.3% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00127 | -89.9% | -0.1144% | -1.3% | yes |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00120 | 92.4% | -0.1113% | -1.3% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00120 | 91.1% | 0.1096% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.07 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **70,758**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
