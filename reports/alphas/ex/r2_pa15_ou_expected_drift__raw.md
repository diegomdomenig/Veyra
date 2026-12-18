# r2_pa15_ou_expected_drift__raw

PA15 in return units: (m - X) (1 - b~^5), not divided by residual risk.

Family PX-A, catalogue idea PA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.32** |
| Sharpe, gross, unsmoothed | 1.32 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.02 / 1.02 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.42 / 1.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 38% / 12% / 3% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 1.16 |
| IC t-stat (Newey-West, 10 lags) | 3.30 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 3.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.10 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.92 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.46 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | -0.46 |
| annual return, net of 5 bps | 0.48% |
| daily turnover | 5.5% |
| cost-model cost a year | 1.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.91% / 0.51% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.32 | 1.07 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.32 | 1.07 |
| residual Sharpe after momentum and reversal | 1.02 | 0.83 |
| Sharpe, gross, returns clipped at ±30% | 1.42 | 1.16 |
| rank IC x 100 | 0.25 | 0.24 |
| IC t-stat | 3.30 | 3.08 |
| P&L t-stat, gross, unsmoothed | 3.10 | 2.75 |
| Sharpe, gross, best-net half-life | 0.92 | 0.93 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 | 0.40 |
| best-net half-life | 40 | 40 |
| style R² | 0.14 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.32 | **1.02** | 0.04 | 0.28 | 0.40 |
| unsmoothed (h0) | 1.32 | 1.02 | 0.04 | 0.28 | 0.40 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.17 | 0.07 | -0.06 | 0.02 | 0.26 | -0.07 | -0.19 | 0.08 | -0.23 | 0.03 | 0.03 | 0.01 | -0.03 | 0.02 | 0.14 | -0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.46 | 1.32 | -2.45% | 4.41% | 35.0% |
| 2 | -0.33 | 1.13 | -0.50% | 1.97% | 15.6% |
| 5 | -0.02 | 1.06 | -0.03% | 1.37% | 10.8% |
| 10 | 0.25 | 1.12 | 0.37% | 1.07% | 8.5% |
| 20 | 0.25 | 0.98 | 0.39% | 0.85% | 6.8% |
| 40 | 0.31 | 0.92 | 0.48% | 0.70% | 5.5% |
| 60 | 0.30 | 0.85 | 0.48% | 0.62% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.23 | 0.23 | 0.23 | 0.20 | 0.20 | 0.18 | 0.15 | 0.15 | 0.13 | 0.12 | 0.08 | 0.06 | 0.03 | 0.05 | 0.07 | 0.08 | 0.07 | 0.05 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.58 | 4.10 | -0.38 | 4.10 | -0.38 | 2.38 | 1.58 |
| 2013 | 0.09 | 0.95 | -3.94 | 0.95 | -3.94 | 0.50 | -0.46 |
| 2014 | 0.23 | 1.30 | -2.63 | 1.30 | -2.63 | 2.22 | 1.45 |
| 2015 | 0.40 | 1.67 | -2.26 | 1.67 | -2.26 | 0.29 | -0.41 |
| 2016 | 0.31 | 0.45 | -3.15 | 0.45 | -3.15 | 1.23 | 0.54 |
| 2017 | 0.02 | -1.05 | -5.09 | -1.05 | -5.09 | -0.29 | -1.07 |
| 2018 | 0.12 | 1.43 | -2.58 | 1.43 | -2.58 | -0.02 | -0.79 |
| 2019 | 0.04 | 0.31 | -2.86 | 0.31 | -2.86 | 0.22 | -0.46 |
| 2020 | 0.18 | 2.11 | 0.72 | 2.11 | 0.72 | 0.91 | 0.56 |
| 2021 | 0.51 | 2.21 | -0.16 | 2.21 | -0.16 | 1.96 | 1.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.32

- Top 1% of name-days: 38% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.42 (return a year 2.34% against 2.22%).
- Against the market: long side 0.88% a year (Sharpe 0.76), short side 1.34% (Sharpe 1.31; positive = its names lagged the market); long share 40%. Raw: long 8.76%, short -6.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.59% | 0.67 | 0.35 |
| mid | 47% | 1.03% | 1.10 | 0.34 |
| high | 27% | 0.59% | 0.77 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CAKE@2004-01-02 | CAKE | 0.037% | 1.7% | 2479 |
| INSM@2004-01-02 | INSM | 0.036% | 1.6% | 1928 |
| ITCI@2014-01-31 | ITCI | -0.034% | -1.5% | 1411 |
| LE@2014-04-07 | LE | 0.033% | 1.5% | 1538 |
| CLB@2004-01-02 | CLB | -0.033% | -1.5% | 2406 |
| MOH@2004-01-02 | MOH | 0.031% | 1.4% | 2401 |
| BLUE@2013-06-19 | BLUE | -0.030% | -1.3% | 1717 |
| BWS@2004-01-02 | CAL | 0.030% | 1.3% | 2414 |
| HRTX@2014-01-23 | HRTX | 0.029% | 1.3% | 1553 |
| AAOI@2013-09-26 | AAOI | -0.029% | -1.3% | 1441 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00115 | 145.0% | 0.1670% | 0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00095 | 170.8% | 0.1620% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00105 | 130.4% | -0.1372% | -0.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00089 | 151.2% | -0.1340% | -0.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00123 | 108.0% | -0.1328% | -0.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00075 | 172.2% | -0.1289% | -0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00114 | 109.7% | -0.1255% | -0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00064 | 193.5% | -0.1237% | -0.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00109 | 112.4% | 0.1227% | 0.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00100 | 121.7% | 0.1217% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.38 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **28,156**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
