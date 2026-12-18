# r2_ma31_homebuilt_surprise_index_cyclical__d60

Home-built surprise index x cyclical exposure: first prints of payrolls, unemployment, claims, retail sales, industrial production, capital-goods orders, housing starts, permits, new home sales, the Philadelphia and Empire surveys (strict ALFRED vintages) and GDPNow revisions, each against its real-time trend, standardised, summed and decayed; the index's time-series z-score times the stock's within-industry exposure to cyclical minus defensive sectors: decay 60 sessions (kernel truncated at 150 sessions).

Family MA, catalogue idea MA31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.29** |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.27 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.23 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 34% / 11% / 7% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.02 |
| IC t-stat (Newey-West, 10 lags) | 0.07 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0000 / 0.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.79 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.35 |
| Sharpe, net, traded one session later | -0.47 |
| Sharpe, net of the cost model ($100M) | -1.32 |
| annual return, net of 5 bps | -0.68% |
| daily turnover | 7.9% |
| cost-model cost a year | 3.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.75% / -0.18% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.62.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.15 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.25 | 0.06 |
| residual Sharpe after momentum and reversal | 0.27 | 0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.23 | 0.13 |
| rank IC x 100 | 0.01 | -0.06 |
| IC t-stat | 0.07 | -0.24 |
| P&L t-stat, gross, unsmoothed | 0.79 | 0.17 |
| Sharpe, gross, best-net half-life | 0.29 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 | -0.15 |
| best-net half-life | 5 | 5 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.29 | **0.27** | -0.01 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.25 | 0.24 | -0.01 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.03 | -0.01 | -0.04 | 0.02 | 0.00 | -0.02 | -0.03 | 0.02 | 0.00 | 0.02 | -0.01 | 0.01 | -0.01 | 0.01 | 0.01 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.71 | 0.25 | -1.40% | 1.64% | 13.0% |
| 2 | -0.53 | 0.25 | -1.06% | 1.30% | 10.3% |
| 5 | -0.35 | 0.29 | -0.68% | 0.99% | 7.9% |
| 10 | -0.71 | -0.15 | -1.38% | 0.83% | 6.6% |
| 20 | -0.77 | -0.28 | -1.48% | 0.70% | 5.5% |
| 40 | -0.91 | -0.49 | -1.77% | 0.58% | 4.6% |
| 60 | -0.89 | -0.50 | -1.76% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.04 | -0.06 | -0.01 | 0.06 | 0.02 | -0.07 | -0.10 | -0.11 | -0.12 | -0.17 | -0.07 | -0.00 | -0.08 | -0.08 | -0.16 | -0.15 | -0.17 | -0.14 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.76 | 2.37 | 1.41 | 3.01 | 1.98 | 2.37 | 1.41 |
| 2013 | 0.32 | 1.06 | 0.07 | 1.43 | -0.54 | 1.06 | 0.07 |
| 2014 | -0.01 | -0.05 | -1.07 | -0.16 | -1.50 | -0.05 | -1.07 |
| 2015 | -0.75 | -0.39 | -1.03 | -0.70 | -1.55 | -0.39 | -1.03 |
| 2016 | -0.03 | -0.22 | -0.69 | -0.46 | -1.25 | -0.22 | -0.69 |
| 2017 | 0.14 | 0.42 | -0.13 | 0.72 | -0.51 | 0.42 | -0.13 |
| 2018 | -0.19 | -0.05 | -0.94 | -0.45 | -2.04 | -0.05 | -0.94 |
| 2019 | 0.16 | 1.01 | 0.44 | 0.76 | 0.01 | 1.01 | 0.44 |
| 2020 | -0.62 | -0.65 | -1.04 | -0.61 | -1.02 | -0.65 | -1.04 |
| 2021 | 0.31 | 0.80 | 0.14 | 0.79 | -0.07 | 0.80 | 0.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.29

- Top 1% of name-days: 34% of the gross P&L (11% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.44% against 0.56%).
- Against the market: long side 0.75% a year (Sharpe 0.63), short side -0.18% (Sharpe -0.15; positive = its names lagged the market); long share 132%. Raw: long 8.61%, short -8.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 104% | 0.59% | 0.58 | 0.31 |
| mid | 1% | 0.00% | 0.00 | 0.33 |
| high | -5% | -0.03% | -0.03 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CENX@2004-01-02 | CENX | 0.043% | 7.7% | 1972 |
| KRA@2009-12-17 | KRA | -0.043% | -7.6% | 2475 |
| ANGI@2011-11-17 | ANGI | -0.035% | -6.2% | 1718 |
| HAL@2004-01-02 | HAL | -0.028% | -5.0% | 2517 |
| PTCT@2013-06-20 | PTCT | 0.026% | 4.7% | 1509 |
| MCFT@2015-07-17 | MCFT | 0.026% | 4.6% | 438 |
| FOE@2004-01-02 | FOE | -0.025% | -4.5% | 2311 |
| MTDR@2012-02-02 | MTDR | 0.025% | 4.4% | 1677 |
| CRVL@2004-01-02 | CRVL | 0.024% | 4.3% | 2517 |
| DBD@2004-01-02 | DBD | 0.024% | 4.2% | 1932 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00129 | 171.6% | 0.2218% | 4.0% |  |
| 2016-03-02 | CENX@2004-01-02 | CENX | 0.02521 | 8.6% | 0.2168% | 3.9% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00196 | -84.5% | -0.1660% | -3.0% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00130 | 121.7% | 0.1583% | 2.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00065 | 230.9% | 0.1502% | 2.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00113 | 124.5% | -0.1412% | -2.5% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00135 | 88.3% | 0.1188% | 2.1% |  |
| 2018-08-09 | LJPC@2004-01-02 | LJPC | -0.00454 | -25.4% | 0.1152% | 2.1% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00127 | -89.9% | 0.1137% | 2.0% | yes |
| 2015-02-03 | ARRY@2004-01-02 | ARRY | -0.03383 | 3.3% | -0.1132% | -2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.25

- Top 1% of name-days: 32% of the gross P&L (11% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.36% against 0.49%).
- Against the market: long side 0.74% a year (Sharpe 0.62), short side -0.24% (Sharpe -0.20; positive = its names lagged the market); long share 149%. Raw: long 8.60%, short -8.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 111% | 0.55% | 0.54 | 0.31 |
| mid | -27% | -0.13% | -0.14 | 0.33 |
| high | 16% | 0.08% | 0.07 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTCT@2013-06-20 | PTCT | 0.062% | 12.7% | 1509 |
| MTDR@2012-02-02 | MTDR | 0.039% | 8.0% | 1677 |
| ANGI@2011-11-17 | ANGI | -0.038% | -7.7% | 1718 |
| ERI@2014-09-22 | CZR | 0.037% | 7.6% | 858 |
| NBIX@2004-01-02 | NBIX | -0.033% | -6.7% | 2454 |
| CWH@2016-10-07 | CWH | 0.032% | 6.6% | 753 |
| CHEF@2011-07-28 | CHEF | 0.032% | 6.5% | 480 |
| SAVE@2011-05-26 | SAVE | 0.029% | 6.0% | 2097 |
| PKw@2016-12-13 | PK | 0.028% | 5.7% | 711 |
| OMI@2004-01-02 | OMI | -0.028% | -5.6% | 2367 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00128 | 171.6% | 0.2189% | 4.5% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00192 | -84.5% | -0.1623% | -3.3% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00126 | 121.7% | 0.1528% | 3.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00061 | 230.9% | 0.1412% | 2.9% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00144 | -86.4% | -0.1247% | -2.6% | yes |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00099 | 124.5% | -0.1233% | -2.5% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00131 | 88.3% | 0.1155% | 2.4% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00127 | -89.9% | 0.1144% | 2.3% | yes |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00120 | 92.4% | 0.1113% | 2.3% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00120 | 91.1% | 0.1096% | 2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.04 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **70,548**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
