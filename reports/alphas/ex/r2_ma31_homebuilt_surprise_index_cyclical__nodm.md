# r2_ma31_homebuilt_surprise_index_cyclical__nodm

Home-built surprise index x cyclical exposure: first prints of payrolls, unemployment, claims, retail sales, industrial production, capital-goods orders, housing starts, permits, new home sales, the Philadelphia and Empire surveys (strict ALFRED vintages) and GDPNow revisions, each against its real-time trend, standardised, summed and decayed; the index's time-series z-score times the stock's within-industry exposure to cyclical minus defensive sectors: the index over its trailing root mean square, not demeaned (its own sign).

Family MA, catalogue idea MA31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.35** |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.33 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.30 / 0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 13% / 11% / 22% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.14 |
| IC t-stat (Newey-West, 10 lags) | 0.42 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.05 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.52 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.62 |
| Sharpe, net, traded one session later | -0.51 |
| Sharpe, net of the cost model ($100M) | -2.01 |
| annual return, net of 5 bps | -1.02% |
| daily turnover | 11.6% |
| cost-model cost a year | 4.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.95% / -0.27% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.21.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.02 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.35 | 0.02 |
| residual Sharpe after momentum and reversal | 0.33 | -0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.30 | 0.00 |
| rank IC x 100 | 0.06 | -0.07 |
| IC t-stat | 0.42 | -0.29 |
| P&L t-stat, gross, unsmoothed | 1.05 | 0.05 |
| Sharpe, gross, best-net half-life | 0.35 | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.52 | -0.31 |
| best-net half-life | 2 | 60 |
| style R² | 0.01 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.35 | **0.33** | -0.01 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.35 | 0.33 | -0.01 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.04 | -0.02 | 0.02 | 0.01 | 0.01 | -0.06 | -0.02 | -0.02 | 0.01 | -0.00 | 0.01 | 0.01 | 0.00 | -0.03 | 0.01 | -0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.62 | 0.35 | -1.23% | 1.67% | 13.2% |
| 2 | -0.52 | 0.35 | -1.02% | 1.46% | 11.6% |
| 5 | -0.65 | 0.10 | -1.30% | 1.24% | 9.8% |
| 10 | -0.87 | -0.24 | -1.71% | 1.00% | 7.9% |
| 20 | -0.86 | -0.34 | -1.69% | 0.77% | 6.1% |
| 40 | -0.96 | -0.52 | -1.87% | 0.61% | 4.8% |
| 60 | -0.91 | -0.51 | -1.76% | 0.52% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | -0.01 | 0.05 | 0.03 | 0.03 | 0.01 | -0.10 | -0.17 | -0.11 | -0.13 | -0.09 | -0.04 | -0.12 | -0.24 | -0.23 | -0.18 | -0.29 | -0.18 | -0.18 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.46 | 4.71 | 3.46 | 4.71 | 3.46 | 3.87 | 2.65 |
| 2013 | -0.02 | -0.71 | -2.31 | -0.71 | -2.31 | -0.14 | -2.00 |
| 2014 | -0.03 | 0.28 | -0.89 | 0.28 | -0.89 | 0.83 | -0.39 |
| 2015 | -1.14 | -1.64 | -2.76 | -1.64 | -2.76 | -1.44 | -2.24 |
| 2016 | 0.34 | 1.08 | 0.23 | 1.08 | 0.23 | 0.73 | 0.04 |
| 2017 | 0.28 | 1.07 | -0.06 | 1.07 | -0.06 | 1.10 | 0.20 |
| 2018 | 0.26 | 0.94 | -0.36 | 0.94 | -0.36 | 0.76 | -0.25 |
| 2019 | -0.11 | -0.39 | -1.38 | -0.39 | -1.38 | -0.56 | -1.44 |
| 2020 | -0.45 | -0.13 | -0.54 | -0.13 | -0.54 | 0.18 | -0.22 |
| 2021 | -0.04 | -0.14 | -0.94 | -0.14 | -0.94 | -0.19 | -0.95 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.35

- Top 1% of name-days: 13% of the gross P&L (11% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 0.58% against 0.69%).
- Against the market: long side 0.83% a year (Sharpe 0.70), short side -0.15% (Sharpe -0.12; positive = its names lagged the market); long share 121%. Raw: long 8.70%, short -8.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 0.31% | 0.31 | 0.31 |
| mid | 35% | 0.24% | 0.25 | 0.33 |
| high | 20% | 0.14% | 0.12 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTCT@2013-06-20 | PTCT | 0.050% | 7.3% | 1509 |
| ERI@2014-09-22 | CZR | 0.037% | 5.3% | 858 |
| CHEF@2011-07-28 | CHEF | 0.033% | 4.8% | 480 |
| SPLK@2012-04-19 | SPLK | -0.031% | -4.5% | 1866 |
| ANGI@2011-11-17 | ANGI | -0.031% | -4.5% | 1718 |
| CENX@2004-01-02 | CENX | 0.030% | 4.4% | 1972 |
| MTDR@2012-02-02 | MTDR | 0.030% | 4.3% | 1677 |
| SAVE@2011-05-26 | SAVE | 0.030% | 4.3% | 2097 |
| CWH@2016-10-07 | CWH | 0.029% | 4.3% | 753 |
| OMI@2004-01-02 | OMI | -0.028% | -4.1% | 2367 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00128 | 171.6% | 0.2189% | 3.2% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00192 | -84.5% | -0.1623% | -2.4% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00126 | 121.7% | -0.1528% | -2.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00061 | 230.9% | 0.1412% | 2.0% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00144 | -86.4% | 0.1247% | 1.8% | yes |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00099 | 124.5% | -0.1233% | -1.8% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00131 | 88.3% | 0.1155% | 1.7% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00127 | -89.9% | -0.1144% | -1.7% | yes |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00120 | 92.4% | -0.1113% | -1.6% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00120 | 91.1% | 0.1096% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.12 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **70,632**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
