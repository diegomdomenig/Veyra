# r2_ps33_clv_resid__perp_z

Diagnostic: minus the kernel (k = 3) of CLV net of z alone.

Family PS, catalogue idea PS33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.38** |
| Sharpe, gross, unsmoothed | 1.38 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.35 / 1.35 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.37 / 1.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 81% / 12% / 8% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.35 |
| IC t-stat (Newey-West, 10 lags) | -1.07 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0008 / -1.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.92 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.41 |
| Sharpe, net, traded one session later | -0.44 |
| Sharpe, net of the cost model ($100M) | -1.33 |
| annual return, net of 5 bps | -0.78% |
| daily turnover | 8.7% |
| cost-model cost a year | 3.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.46% / 0.13% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.38 | 0.71 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.38 | 0.71 |
| residual Sharpe after momentum and reversal | 1.35 | 0.79 |
| Sharpe, gross, returns clipped at ±30% | 1.37 | 0.68 |
| rank IC x 100 | -0.08 | -0.24 |
| IC t-stat | -1.07 | -2.13 |
| P&L t-stat, gross, unsmoothed | 3.92 | 2.16 |
| Sharpe, gross, best-net half-life | 0.27 | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 | -0.32 |
| best-net half-life | 60 | 60 |
| style R² | 0.36 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.38 | **1.35** | -0.05 | 0.06 | 0.04 |
| unsmoothed (h0) | 1.38 | 1.35 | -0.05 | 0.06 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.07 | 0.03 | -0.08 | -0.00 | 0.23 | -0.45 | -0.09 | -0.35 | -0.12 | 0.25 | 0.24 | 0.16 | 0.19 | -0.18 | 0.36 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.41 | 1.38 | -8.39% | 10.27% | 81.5% |
| 2 | -2.45 | 1.23 | -3.78% | 5.42% | 43.0% |
| 5 | -1.39 | 1.10 | -2.15% | 3.60% | 28.6% |
| 10 | -0.89 | 0.85 | -1.44% | 2.57% | 20.4% |
| 20 | -0.62 | 0.55 | -1.10% | 1.82% | 14.4% |
| 40 | -0.42 | 0.37 | -0.83% | 1.31% | 10.4% |
| 60 | -0.37 | 0.27 | -0.78% | 1.10% | 8.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.10 | -0.16 | -0.18 | -0.07 | 0.00 | -0.12 | -0.16 | -0.13 | -0.04 | -0.03 | -0.11 | -0.04 | 0.04 | 0.01 | -0.09 | -0.12 | -0.14 | -0.23 | -0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 2.65 | -6.16 | 2.65 | -6.16 | 1.01 | 0.36 |
| 2013 | -0.11 | 2.78 | -7.92 | 2.78 | -7.92 | 1.88 | 0.92 |
| 2014 | -0.06 | 1.35 | -8.45 | 1.35 | -8.45 | 0.62 | -0.29 |
| 2015 | 0.45 | 2.44 | -4.53 | 2.44 | -4.53 | -0.99 | -1.62 |
| 2016 | -0.29 | 1.05 | -6.16 | 1.05 | -6.16 | 0.43 | -0.44 |
| 2017 | -0.06 | 0.84 | -8.15 | 0.84 | -8.15 | 0.40 | -0.36 |
| 2018 | -0.15 | 0.04 | -8.55 | 0.04 | -8.55 | -1.76 | -2.42 |
| 2019 | 0.02 | 0.90 | -7.16 | 0.90 | -7.16 | 0.56 | -0.02 |
| 2020 | -0.12 | 1.79 | -2.31 | 1.79 | -2.31 | -0.49 | -0.99 |
| 2021 | -0.56 | 0.95 | -3.98 | 0.95 | -3.98 | 1.57 | 1.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.38

- Top 1% of name-days: 81% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.37 (return a year 2.07% against 2.14%).
- Against the market: long side 1.01% a year (Sharpe 1.18), short side 1.13% (Sharpe 1.23; positive = its names lagged the market); long share 47%. Raw: long 8.89%, short -6.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.54% | 0.59 | 0.34 |
| mid | 32% | 0.68% | 0.77 | 0.34 |
| high | 43% | 0.91% | 1.08 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.048% | 2.2% | 2283 |
| AVII@2004-01-02 | SRPT | -0.041% | -1.9% | 2326 |
| ERI@2014-09-22 | CZR | 0.030% | 1.4% | 1176 |
| AAOI@2013-09-26 | AAOI | 0.028% | 1.3% | 1552 |
| CVM@2004-01-02 | CVM | 0.027% | 1.3% | 587 |
| CRBP@2015-04-16 | CRBP | 0.027% | 1.3% | 857 |
| CZR@2012-02-08 |  | -0.026% | -1.2% | 1818 |
| RETA@2016-05-26 | RETA | 0.025% | 1.2% | 836 |
| CLNE@2007-05-25 | CLNE | 0.024% | 1.1% | 1134 |
| IGT@2004-01-02 | IGT | 0.024% | 1.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00109 | 199.7% | -0.2175% | -1.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00156 | 120.1% | -0.1869% | -0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00063 | 230.9% | 0.1465% | 0.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00155 | 92.7% | 0.1436% | 0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00077 | 171.6% | 0.1325% | 0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00098 | 134.8% | 0.1323% | 0.6% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.00212 | -61.9% | 0.1313% | 0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00067 | 193.5% | 0.1300% | 0.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00111 | 99.8% | -0.1105% | -0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00111 | 95.2% | 0.1056% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | -0.08 | -0.00 |

## Trials

Trials in this window, every evaluation counted: **79,823**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
