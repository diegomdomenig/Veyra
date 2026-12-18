# r2_ma31_homebuilt_surprise_index_cyclical__lab_d60

Home-built surprise index x cyclical exposure: first prints of payrolls, unemployment, claims, retail sales, industrial production, capital-goods orders, housing starts, permits, new home sales, the Philadelphia and Empire surveys (strict ALFRED vintages) and GDPNow revisions, each against its real-time trend, standardised, summed and decayed; the index's time-series z-score times the stock's within-industry exposure to cyclical minus defensive sectors: labour-only index, decay 60 (kernel truncated at 150).

Family MA, catalogue idea MA31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.30** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.24 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.28 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 33% / 11% / 24% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.21 |
| IC t-stat (Newey-West, 10 lags) | 0.66 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.92 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.55 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | -0.16% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.77% / -0.23% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.45.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.11 |
| best-gross half-life | 0 | 10 |
| Sharpe, gross, unsmoothed | 0.30 | -0.04 |
| residual Sharpe after momentum and reversal | 0.24 | 0.01 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.11 |
| rank IC x 100 | 0.08 | -0.05 |
| IC t-stat | 0.66 | -0.25 |
| P&L t-stat, gross, unsmoothed | 0.92 | -0.13 |
| Sharpe, gross, best-net half-life | 0.28 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | -0.17 |
| best-net half-life | 60 | 10 |
| style R² | 0.08 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.30 | **0.24** | 0.07 | 0.00 | 0.03 |
| unsmoothed (h0) | 0.30 | 0.24 | 0.07 | 0.00 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.10 | 0.02 | -0.05 | 0.04 | 0.00 | 0.20 | 0.03 | 0.12 | 0.02 | -0.11 | -0.19 | -0.15 | -0.15 | 0.07 | 0.08 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.55 | 0.30 | -1.09% | 1.43% | 11.3% |
| 2 | -0.57 | 0.27 | -1.12% | 1.38% | 11.0% |
| 5 | -0.57 | 0.16 | -1.11% | 1.16% | 9.2% |
| 10 | -0.36 | 0.24 | -0.70% | 0.92% | 7.3% |
| 20 | -0.43 | 0.06 | -0.83% | 0.70% | 5.6% |
| 40 | -0.27 | 0.12 | -0.51% | 0.48% | 3.8% |
| 60 | -0.08 | 0.28 | -0.16% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.05 | 0.01 | 0.04 | 0.02 | 0.04 | -0.05 | -0.03 | 0.11 | 0.10 | 0.13 | 0.10 | 0.11 | 0.00 | 0.05 | -0.01 | 0.10 | -0.02 | -0.04 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.53 | 1.96 | 1.25 | 1.96 | 1.25 | -0.10 | -0.57 |
| 2013 | 0.05 | 0.75 | -0.65 | 0.75 | -0.65 | 1.05 | 0.26 |
| 2014 | -0.03 | -0.15 | -1.35 | -0.15 | -1.35 | -0.19 | -0.76 |
| 2015 | 0.95 | 1.48 | 0.67 | 1.48 | 0.67 | 1.56 | 1.30 |
| 2016 | -0.07 | 0.03 | -0.61 | 0.03 | -0.61 | -0.84 | -1.04 |
| 2017 | -1.04 | -2.67 | -3.29 | -2.67 | -3.29 | -0.19 | -0.59 |
| 2018 | 0.35 | 1.35 | -0.63 | 1.35 | -0.63 | 0.02 | -0.46 |
| 2019 | 0.32 | 0.40 | -0.67 | 0.40 | -0.67 | -0.05 | -0.30 |
| 2020 | -0.21 | -0.01 | -0.55 | -0.01 | -0.55 | 1.57 | 1.16 |
| 2021 | -0.01 | 0.14 | -0.23 | 0.14 | -0.23 | 0.04 | -0.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.30

- Top 1% of name-days: 33% of the gross P&L (11% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.55% against 0.59%).
- Against the market: long side 0.78% a year (Sharpe 0.65), short side -0.20% (Sharpe -0.17; positive = its names lagged the market); long share 134%. Raw: long 8.65%, short -8.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 105% | 0.61% | 0.61 | 0.31 |
| mid | -25% | -0.15% | -0.15 | 0.33 |
| high | 21% | 0.12% | 0.11 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MTDR@2012-02-02 | MTDR | 0.044% | 7.6% | 1677 |
| UCO@2004-01-02 | AROC | 0.032% | 5.4% | 2011 |
| MGNX@2013-10-10 | MGNX | 0.031% | 5.2% | 1425 |
| CHEF@2011-07-28 | CHEF | 0.030% | 5.1% | 480 |
| ERI@2014-09-22 | CZR | 0.030% | 5.1% | 858 |
| AVM@2004-01-02 |  | 0.030% | 5.0% | 2244 |
| CWH@2016-10-07 | CWH | 0.029% | 4.9% | 753 |
| NANO@2004-01-02 | ONTO | -0.028% | -4.8% | 1717 |
| HAL@2004-01-02 | HAL | -0.028% | -4.8% | 2517 |
| CLB@2004-01-02 | CLB | -0.027% | -4.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00128 | 171.6% | 0.2189% | 3.7% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00192 | -84.5% | -0.1623% | -2.8% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00126 | 121.7% | -0.1528% | -2.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00061 | 230.9% | 0.1412% | 2.4% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00144 | -86.4% | 0.1247% | 2.1% | yes |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00099 | 124.5% | -0.1233% | -2.1% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00131 | 88.3% | 0.1155% | 2.0% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00127 | -89.9% | -0.1144% | -1.9% | yes |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00120 | 92.4% | -0.1113% | -1.9% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00120 | 91.1% | 0.1096% | 1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.07 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **71,675**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
