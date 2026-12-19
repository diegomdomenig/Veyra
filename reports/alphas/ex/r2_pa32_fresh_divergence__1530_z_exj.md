# r2_pa32_fresh_divergence__1530_z_exj

__1530_z leaving out pairs with a JUMP day on either leg in the last 5 sessions.

Family PX-A, catalogue idea PA32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.92** |
| Sharpe, gross, unsmoothed | 0.92 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.91 / 0.91 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.95 / 0.95 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 47% / 14% / -1% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.31 |
| IC t-stat (Newey-West, 10 lags) | 0.82 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.51 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.67 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | -0.65% |
| daily turnover | 8.9% |
| cost-model cost a year | 2.57% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.76% / -0.04% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.92 | 0.76 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.92 | 0.76 |
| residual Sharpe after momentum and reversal | 0.91 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.95 | 0.78 |
| rank IC x 100 | 0.10 | 0.08 |
| IC t-stat | 0.82 | 0.56 |
| P&L t-stat, gross, unsmoothed | 2.51 | 2.13 |
| Sharpe, gross, best-net half-life | 0.24 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | -0.04 |
| best-net half-life | 10 | 10 |
| style R² | 0.71 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.92 | **0.91** | -0.26 | 0.50 | 0.61 |
| unsmoothed (h0) | 0.92 | 0.91 | -0.26 | 0.50 | 0.61 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.33 | -0.07 | -0.10 | 0.08 | 0.18 | -0.65 | -0.37 | -0.19 | -0.34 | 0.28 | 0.34 | 0.27 | 0.26 | -0.15 | 0.71 | -1.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.67 | 0.92 | -4.75% | 7.12% | 56.5% |
| 2 | -0.57 | 0.56 | -1.67% | 3.07% | 24.4% |
| 5 | -0.25 | 0.40 | -0.76% | 1.71% | 13.5% |
| 10 | -0.21 | 0.24 | -0.65% | 1.13% | 8.9% |
| 20 | -0.25 | 0.06 | -0.83% | 0.77% | 6.1% |
| 40 | -0.32 | -0.09 | -1.14% | 0.56% | 4.5% |
| 60 | -0.36 | -0.16 | -1.33% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | -0.16 | -0.17 | -0.15 | -0.18 | -0.15 | -0.15 | -0.18 | -0.21 | -0.16 | -0.16 | -0.14 | -0.16 | -0.21 | -0.21 | -0.19 | -0.22 | -0.25 | -0.24 | -0.32 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.45 | 2.47 | -1.68 | 2.47 | -1.68 | 1.79 | 1.16 |
| 2013 | 0.03 | 0.51 | -4.88 | 0.51 | -4.88 | -0.21 | -1.03 |
| 2014 | 0.20 | 1.16 | -2.82 | 1.16 | -2.82 | -0.03 | -0.69 |
| 2015 | -0.28 | -0.75 | -4.40 | -0.75 | -4.40 | -1.48 | -2.02 |
| 2016 | 0.39 | 1.23 | -2.22 | 1.23 | -2.22 | 1.73 | 1.09 |
| 2017 | 0.17 | 1.00 | -3.60 | 1.00 | -3.60 | -0.37 | -1.00 |
| 2018 | -0.36 | 0.64 | -3.39 | 0.64 | -3.39 | -0.64 | -1.21 |
| 2019 | 0.16 | 0.85 | -2.76 | 0.85 | -2.76 | 0.86 | 0.34 |
| 2020 | 0.40 | 1.62 | 0.48 | 1.62 | 0.48 | 0.49 | 0.28 |
| 2021 | -0.15 | 0.88 | -1.63 | 0.88 | -1.63 | 0.21 | -0.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.92

- Top 1% of name-days: 47% of the gross P&L (14% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 2.63% against 2.62%).
- Against the market: long side 1.58% a year (Sharpe 1.00), short side 1.04% (Sharpe 0.68; positive = its names lagged the market); long share 60%. Raw: long 9.47%, short -6.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | 1.43% | 1.20 | 0.32 |
| mid | 24% | 0.62% | 0.54 | 0.33 |
| high | 22% | 0.57% | 0.48 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.045% | -1.7% | 1430 |
| ESPR@2013-06-26 | ESPR | -0.038% | -1.5% | 1647 |
| MGNX@2013-10-10 | MGNX | 0.034% | 1.3% | 1427 |
| GME@2004-01-02 | GME | -0.033% | -1.3% | 2147 |
| HDI@2004-01-02 | HOG | 0.033% | 1.3% | 2422 |
| TEX@2004-01-02 | TEX | 0.033% | 1.3% | 2438 |
| MU@2004-01-02 | MU | -0.032% | -1.2% | 2438 |
| ASF@2004-01-02 | NSP | -0.030% | -1.1% | 2356 |
| ALNY@2004-05-28 | ALNY | 0.029% | 1.1% | 2392 |
| RCL@2004-01-02 | RCL | 0.028% | 1.1% | 2420 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00142 | 130.4% | 0.1856% | 0.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00063 | 281.1% | -0.1784% | -0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00141 | 119.6% | 0.1688% | 0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00093 | 170.8% | 0.1582% | 0.6% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00216 | 62.9% | 0.1359% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00093 | 145.0% | 0.1353% | 0.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00125 | 108.0% | 0.1347% | 0.5% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | -0.00185 | 72.4% | -0.1339% | -0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00137 | 95.2% | -0.1307% | -0.5% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00157 | -81.4% | -0.1281% | -0.5% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.02 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **74,447**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
