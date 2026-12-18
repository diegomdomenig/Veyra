# r2_pa26_sparse_basket_coint__noadf

PA26 without the ADF gate (half-life 2-25 only).

Family PX-A, catalogue idea PA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.92** |
| Sharpe, gross, unsmoothed | 0.92 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.87 / 0.87 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.99 / 0.99 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 76% / 13% / 4% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.27 |
| IC t-stat (Newey-West, 10 lags) | -0.69 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.30 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.24 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | -0.23% |
| daily turnover | 6.5% |
| cost-model cost a year | 1.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.52% / 0.31% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 88% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.92 | 0.83 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.92 | 0.83 |
| residual Sharpe after momentum and reversal | 0.87 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 0.99 | 0.89 |
| rank IC x 100 | -0.07 | -0.14 |
| IC t-stat | -0.69 | -1.24 |
| P&L t-stat, gross, unsmoothed | 2.30 | 2.15 |
| Sharpe, gross, best-net half-life | 0.42 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | -0.06 |
| best-net half-life | 10 | 10 |
| style R² | 0.55 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.92 | **0.87** | -0.16 | 0.26 | 0.46 |
| unsmoothed (h0) | 0.92 | 0.87 | -0.16 | 0.26 | 0.46 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.26 | -0.08 | -0.08 | 0.08 | 0.16 | -0.61 | -0.21 | -0.16 | -0.35 | 0.24 | 0.27 | 0.21 | 0.20 | -0.15 | 0.55 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.24 | 0.92 | -2.25% | 3.67% | 29.1% |
| 2 | -0.36 | 0.75 | -0.67% | 1.82% | 14.5% |
| 5 | -0.13 | 0.65 | -0.25% | 1.23% | 9.7% |
| 10 | -0.11 | 0.42 | -0.23% | 0.81% | 6.5% |
| 20 | -0.16 | 0.25 | -0.34% | 0.63% | 5.0% |
| 40 | -0.26 | 0.06 | -0.63% | 0.52% | 4.1% |
| 60 | -0.32 | -0.04 | -0.82% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.08 | -0.10 | -0.15 | -0.15 | -0.14 | -0.12 | -0.16 | -0.18 | -0.16 | -0.15 | -0.17 | -0.16 | -0.20 | -0.18 | -0.18 | -0.20 | -0.23 | -0.23 | -0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | 2.45 | 0.22 | 2.45 | 0.22 | 1.95 | 1.43 |
| 2013 | -0.03 | 0.79 | -2.92 | 0.79 | -2.92 | 0.51 | -0.32 |
| 2014 | -0.00 | 0.18 | -3.16 | 0.18 | -3.16 | 0.52 | -0.26 |
| 2015 | -0.56 | -1.44 | -4.66 | -1.44 | -4.66 | -1.57 | -2.29 |
| 2016 | 0.20 | 1.70 | -1.16 | 1.70 | -1.16 | 1.81 | 1.16 |
| 2017 | -0.09 | -0.23 | -3.47 | -0.23 | -3.47 | -0.62 | -1.42 |
| 2018 | -0.30 | -0.03 | -3.39 | -0.03 | -3.39 | -1.00 | -1.72 |
| 2019 | -0.05 | 0.03 | -2.48 | 0.03 | -2.48 | 0.32 | -0.28 |
| 2020 | -0.04 | 2.12 | 0.96 | 2.12 | 0.96 | 0.86 | 0.57 |
| 2021 | -0.20 | 1.59 | -0.18 | 1.59 | -0.18 | 0.49 | 0.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.92

- Top 1% of name-days: 76% of the gross P&L (13% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 1.77% against 1.67%).
- Against the market: long side 1.02% a year (Sharpe 1.03), short side 0.65% (Sharpe 0.61; positive = its names lagged the market); long share 61%. Raw: long 8.91%, short -7.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.41% | 0.48 | 0.33 |
| mid | 36% | 0.59% | 0.69 | 0.33 |
| high | 40% | 0.67% | 0.75 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GIII@2004-01-02 | GIII | 0.043% | 2.6% | 2249 |
| ICPT@2012-10-11 | ICPT | -0.040% | -2.4% | 1831 |
| CZR@2012-02-08 | CZR | 0.034% | 2.0% | 1652 |
| WDC@2004-01-02 | WDC | 0.030% | 1.8% | 2295 |
| ANGI@2011-11-17 | ANGI | -0.030% | -1.8% | 1739 |
| ILMN@2004-01-02 | ILMN | -0.030% | -1.8% | 1971 |
| SQ@2015-11-19 | SQ | 0.030% | 1.8% | 1150 |
| VRX@2004-01-02 | BHC | 0.028% | 1.7% | 2290 |
| PETQ@2017-07-21 | PETQ | 0.028% | 1.7% | 781 |
| TWLO@2016-06-23 | TWLO | -0.027% | -1.6% | 958 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00102 | 281.1% | -0.2865% | -1.7% |  |
| 2020-03-24 | DDS@2004-01-02 | DDS | -0.00693 | 32.3% | -0.2240% | -1.3% |  |
| 2020-03-24 | RNT@2004-01-02 | AAN | 0.00618 | 32.4% | 0.2001% | 1.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00107 | 172.2% | -0.1840% | -1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00086 | 193.5% | -0.1655% | -1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00096 | 171.6% | 0.1653% | 1.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00133 | 121.7% | 0.1616% | 1.0% |  |
| 2020-04-06 | MYGN@2004-01-02 | MYGN | -0.00637 | 25.2% | -0.1603% | -1.0% |  |
| 2020-03-19 | RRR@2016-04-27 | RRR | -0.00291 | 53.7% | -0.1563% | -0.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00119 | 130.0% | 0.1547% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | -0.05 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **58,270**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
