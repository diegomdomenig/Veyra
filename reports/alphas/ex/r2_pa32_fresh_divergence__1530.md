# r2_pa32_fresh_divergence__1530

PA32 read at 15:30 of t: z from logp_1530 of both legs, age 0 for a gap that opened on the partial day.

Family PX-A, catalogue idea PA32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.74** |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.76 / 0.76 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.77 / 0.77 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 47% / 11% / -5% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.11 |
| IC t-stat (Newey-West, 10 lags) | 0.31 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.05 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.22 |
| Sharpe, net, traded one session later | -0.30 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | -0.67% |
| daily turnover | 7.5% |
| cost-model cost a year | 2.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.70% / -0.19% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.74 | 0.62 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.74 | 0.62 |
| residual Sharpe after momentum and reversal | 0.76 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.64 |
| rank IC x 100 | 0.04 | 0.03 |
| IC t-stat | 0.31 | 0.21 |
| P&L t-stat, gross, unsmoothed | 2.05 | 1.77 |
| Sharpe, gross, best-net half-life | 0.17 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.05 |
| best-net half-life | 10 | 10 |
| style R² | 0.74 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.74 | **0.76** | -0.30 | 0.43 | 0.65 |
| unsmoothed (h0) | 0.74 | 0.76 | -0.30 | 0.43 | 0.65 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.27 | 0.32 | -0.08 | -0.09 | 0.08 | 0.17 | -0.70 | -0.32 | -0.21 | -0.34 | 0.30 | 0.35 | 0.27 | 0.27 | -0.17 | 0.74 | -0.96 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.22 | 0.74 | -3.18% | 4.87% | 38.6% |
| 2 | -0.38 | 0.48 | -1.10% | 2.21% | 17.5% |
| 5 | -0.23 | 0.32 | -0.67% | 1.36% | 10.8% |
| 10 | -0.22 | 0.17 | -0.67% | 0.94% | 7.5% |
| 20 | -0.28 | 0.00 | -0.92% | 0.67% | 5.3% |
| 40 | -0.35 | -0.14 | -1.26% | 0.51% | 4.1% |
| 60 | -0.38 | -0.20 | -1.45% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | -0.21 | -0.22 | -0.22 | -0.27 | -0.26 | -0.23 | -0.23 | -0.26 | -0.24 | -0.24 | -0.19 | -0.20 | -0.26 | -0.27 | -0.26 | -0.27 | -0.30 | -0.28 | -0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.43 | 2.28 | -0.67 | 2.28 | -0.67 | 1.70 | 1.18 |
| 2013 | -0.08 | -0.00 | -3.82 | -0.00 | -3.82 | -0.24 | -0.91 |
| 2014 | 0.16 | 0.52 | -2.53 | 0.52 | -2.53 | -0.07 | -0.64 |
| 2015 | -0.60 | -1.19 | -3.82 | -1.19 | -3.82 | -1.61 | -2.06 |
| 2016 | 0.42 | 1.66 | -1.00 | 1.66 | -1.00 | 1.72 | 1.18 |
| 2017 | 0.02 | 0.32 | -2.81 | 0.32 | -2.81 | -0.42 | -0.94 |
| 2018 | -0.34 | 0.29 | -2.65 | 0.29 | -2.65 | -0.73 | -1.22 |
| 2019 | 0.37 | 0.89 | -1.70 | 0.89 | -1.70 | 0.73 | 0.29 |
| 2020 | 0.31 | 1.50 | 0.58 | 1.50 | 0.58 | 0.47 | 0.27 |
| 2021 | -0.29 | 0.69 | -1.27 | 0.69 | -1.27 | -0.01 | -0.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.74

- Top 1% of name-days: 47% of the gross P&L (11% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 1.98% against 1.93%).
- Against the market: long side 1.20% a year (Sharpe 0.91), short side 0.73% (Sharpe 0.50; positive = its names lagged the market); long share 62%. Raw: long 9.09%, short -7.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 1.09% | 1.04 | 0.32 |
| mid | 26% | 0.51% | 0.50 | 0.33 |
| high | 17% | 0.33% | 0.30 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.057% | -2.9% | 2272 |
| AMC@2013-12-18 | AMC | -0.035% | -1.8% | 1461 |
| ESPR@2013-06-26 | ESPR | -0.032% | -1.7% | 1723 |
| MGNX@2013-10-10 | MGNX | 0.031% | 1.6% | 1482 |
| TDSC@2004-01-02 | DDD | -0.028% | -1.5% | 2404 |
| GHQ@2008-03-20 | IRDM | 0.027% | 1.4% | 2489 |
| RH@2012-11-02 | RH | -0.027% | -1.4% | 2034 |
| CBRL@2004-01-02 | CBRL | 0.026% | 1.4% | 2505 |
| GES@2004-01-02 | GES | 0.026% | 1.3% | 2517 |
| ENPH@2012-03-30 | ENPH | -0.024% | -1.3% | 944 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00113 | 170.8% | 0.1930% | 1.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00064 | 281.1% | -0.1811% | -0.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00104 | 130.4% | 0.1350% | 0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00098 | 134.8% | -0.1328% | -0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00104 | 119.6% | 0.1246% | 0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00061 | 193.5% | -0.1185% | -0.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00094 | 121.7% | 0.1144% | 0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00119 | 95.2% | -0.1133% | -0.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00099 | 108.0% | 0.1068% | 0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00073 | 145.0% | 0.1059% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | -0.02 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **73,747**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
