# r2_pa32_fresh_divergence__1530_z_d3

__1530_z with the age decay at 3 sessions.

Family PX-A, catalogue idea PA32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.97** |
| Sharpe, gross, unsmoothed | 0.97 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.95 / 0.95 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.01 / 1.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 44% / 14% / 0% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.53 |
| IC t-stat (Newey-West, 10 lags) | 1.40 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0016 / 1.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.65 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.69 |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -0.80 |
| annual return, net of 5 bps | -0.75% |
| daily turnover | 9.9% |
| cost-model cost a year | 2.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / -0.07% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.97 | 0.78 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.97 | 0.78 |
| residual Sharpe after momentum and reversal | 0.95 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 1.01 | 0.81 |
| rank IC x 100 | 0.16 | 0.13 |
| IC t-stat | 1.40 | 0.94 |
| P&L t-stat, gross, unsmoothed | 2.65 | 2.19 |
| Sharpe, gross, best-net half-life | 0.25 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | -0.07 |
| best-net half-life | 10 | 10 |
| style R² | 0.71 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.97 | **0.95** | -0.24 | 0.48 | 0.60 |
| unsmoothed (h0) | 0.97 | 0.95 | -0.24 | 0.48 | 0.60 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.34 | -0.06 | -0.10 | 0.09 | 0.19 | -0.63 | -0.40 | -0.18 | -0.34 | 0.27 | 0.34 | 0.26 | 0.26 | -0.14 | 0.71 | -1.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.69 | 0.97 | -4.52% | 6.88% | 54.6% |
| 2 | -0.59 | 0.63 | -1.65% | 3.18% | 25.2% |
| 5 | -0.32 | 0.42 | -0.93% | 1.90% | 15.1% |
| 10 | -0.25 | 0.25 | -0.75% | 1.25% | 9.9% |
| 20 | -0.28 | 0.07 | -0.88% | 0.84% | 6.7% |
| 40 | -0.34 | -0.09 | -1.18% | 0.61% | 4.8% |
| 60 | -0.38 | -0.16 | -1.37% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | -0.12 | -0.17 | -0.14 | -0.18 | -0.13 | -0.12 | -0.12 | -0.17 | -0.15 | -0.14 | -0.09 | -0.13 | -0.18 | -0.16 | -0.14 | -0.19 | -0.21 | -0.22 | -0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.58 | 2.66 | -1.52 | 2.66 | -1.52 | 1.84 | 1.13 |
| 2013 | -0.04 | 0.50 | -5.00 | 0.50 | -5.00 | -0.20 | -1.13 |
| 2014 | 0.23 | 1.12 | -2.90 | 1.12 | -2.90 | 0.14 | -0.61 |
| 2015 | -0.14 | -0.73 | -4.61 | -0.73 | -4.61 | -1.54 | -2.17 |
| 2016 | 0.40 | 1.65 | -1.85 | 1.65 | -1.85 | 1.60 | 0.89 |
| 2017 | 0.18 | 0.87 | -3.65 | 0.87 | -3.65 | -0.37 | -1.09 |
| 2018 | -0.25 | 0.86 | -3.45 | 0.86 | -3.45 | -0.55 | -1.21 |
| 2019 | 0.13 | 0.92 | -2.90 | 0.92 | -2.90 | 0.77 | 0.18 |
| 2020 | 0.52 | 1.63 | 0.40 | 1.63 | 0.40 | 0.56 | 0.32 |
| 2021 | -0.06 | 0.78 | -1.76 | 0.78 | -1.76 | 0.13 | -0.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.97

- Top 1% of name-days: 44% of the gross P&L (14% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 2.63% against 2.61%).
- Against the market: long side 1.47% a year (Sharpe 1.00), short side 1.13% (Sharpe 0.76; positive = its names lagged the market); long share 57%. Raw: long 9.36%, short -6.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 1.45% | 1.28 | 0.32 |
| mid | 24% | 0.61% | 0.56 | 0.33 |
| high | 21% | 0.55% | 0.50 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.062% | -2.4% | 2272 |
| AMC@2013-12-18 | AMC | -0.042% | -1.6% | 1461 |
| ESPR@2013-06-26 | ESPR | -0.038% | -1.5% | 1723 |
| ITMN@2004-01-02 | ITMN | 0.032% | 1.2% | 671 |
| TEX@2004-01-02 | TEX | 0.030% | 1.2% | 2517 |
| BABY@2004-01-02 | NTUS | 0.030% | 1.2% | 2433 |
| TDSC@2004-01-02 | DDD | -0.030% | -1.2% | 2404 |
| RCL@2004-01-02 | RCL | 0.030% | 1.1% | 2517 |
| DALw@2007-04-26 | DAL | 0.029% | 1.1% | 2517 |
| HZO@2004-01-02 | HZO | 0.028% | 1.1% | 753 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00143 | 170.8% | 0.2440% | 0.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00120 | 145.0% | 0.1743% | 0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00124 | 134.8% | -0.1674% | -0.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00057 | 281.1% | -0.1591% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00120 | 130.4% | 0.1563% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00125 | 119.6% | 0.1494% | 0.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00147 | 99.8% | 0.1464% | 0.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00114 | 121.7% | 0.1387% | 0.5% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00200 | 62.9% | 0.1258% | 0.5% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00165 | 73.1% | 0.1205% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.08 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **74,167**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
