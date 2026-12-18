# r2_in25_sell_abnormal_breadth__val

IN25: more, or fewer, sellers than this firm usually has at this time of year. V = the summed value, in bp of market cap, of sales by distinct officers and directors (people) with a discretionary sale owner-day of at least $10,000 (XS21's EV_SELL: code S, no 10b5-1 flag, not exercise- or withholding-linked, priced within 20% of the close) known in the last W sessions; b = SEAS(NS), the mean NS of the same windows ending 252, 504 and 756 sessions before that the issuer's Form 4 history covers (at least two); b = SEAS(V) likewise; score -(ln(1 + V) - ln(1 + b)) (variant b); W = 63 sessions.

Family IN, catalogue idea IN25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.77 / 0.77 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.54 / 0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 11% / -11% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.02 |
| IC t-stat (Newey-West, 10 lags) | -0.05 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 28% |
| event IC (scored names only), mean / t-stat | -0.0013 / -1.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.60 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.38 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.55 |
| annual return, net of 5 bps | -0.25% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.55% / -0.20% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.59 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.51 | 0.59 |
| residual Sharpe after momentum and reversal | 0.77 | 0.83 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.60 |
| rank IC x 100 | -0.00 | -0.02 |
| IC t-stat | -0.05 | -0.29 |
| P&L t-stat, gross, unsmoothed | 1.60 | 1.96 |
| Sharpe, gross, best-net half-life | 0.24 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 | -0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.30 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.51 | **0.77** | -0.12 | 0.01 | 0.23 |
| unsmoothed (h0) | 0.51 | 0.77 | -0.12 | 0.01 | 0.23 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | 0.02 | -0.16 | 0.08 | -0.00 | 0.04 | -0.53 | -0.03 | -0.14 | -0.05 | 0.13 | 0.17 | 0.15 | 0.15 | -0.14 | 0.30 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.38 | 0.51 | -0.43% | 0.77% | 6.1% |
| 2 | -0.30 | 0.40 | -0.35% | 0.57% | 4.5% |
| 5 | -0.27 | 0.35 | -0.32% | 0.50% | 3.9% |
| 10 | -0.26 | 0.30 | -0.32% | 0.45% | 3.6% |
| 20 | -0.25 | 0.26 | -0.32% | 0.40% | 3.2% |
| 40 | -0.21 | 0.23 | -0.29% | 0.35% | 2.8% |
| 60 | -0.18 | 0.24 | -0.25% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | -0.02 | -0.05 | -0.05 | -0.04 | -0.04 | -0.04 | -0.05 | -0.05 | -0.03 | -0.03 | -0.02 | -0.01 | -0.01 | -0.01 | -0.01 | -0.01 | -0.01 | -0.02 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.21 | 0.72 | -0.17 | 0.72 | -0.17 | -0.06 | -0.48 |
| 2013 | -0.27 | -0.21 | -1.27 | -0.21 | -1.27 | -0.37 | -0.87 |
| 2014 | 0.02 | -0.75 | -1.83 | -0.75 | -1.83 | -0.92 | -1.42 |
| 2015 | -0.23 | -1.25 | -2.07 | -1.25 | -2.07 | -0.66 | -1.03 |
| 2016 | 0.24 | 2.34 | 1.35 | 2.34 | 1.35 | 1.82 | 1.39 |
| 2017 | 0.06 | 1.17 | 0.16 | 1.17 | 0.16 | -0.44 | -0.91 |
| 2018 | -0.03 | 1.90 | 0.82 | 1.90 | 0.82 | 1.77 | 1.25 |
| 2019 | 0.32 | 1.62 | 0.66 | 1.62 | 0.66 | 1.60 | 1.09 |
| 2020 | -0.11 | 0.07 | -0.58 | 0.07 | -0.58 | 0.48 | 0.17 |
| 2021 | 0.19 | 0.24 | -0.53 | 0.24 | -0.53 | -0.56 | -0.96 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.51

- Top 1% of name-days: 53% of the gross P&L (11% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 0.61% against 0.59%).
- Against the market: long side 0.51% a year (Sharpe 0.69), short side 0.08% (Sharpe 0.09; positive = its names lagged the market); long share 87%. Raw: long 8.38%, short -7.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 94% | 0.55% | 0.72 | 0.35 |
| mid | 53% | 0.31% | 0.43 | 0.34 |
| high | -47% | -0.28% | -0.48 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.055% | -9.5% | 2285 |
| AVII@2004-01-02 | SRPT | -0.050% | -8.5% | 2328 |
| ENPH@2012-03-30 | ENPH | -0.037% | -6.4% | 989 |
| OIS@2004-01-02 | OIS | 0.028% | 4.9% | 2075 |
| ANAC@2010-11-24 |  | 0.028% | 4.8% | 568 |
| FLGT@2016-09-29 | FLGT | -0.027% | -4.7% | 442 |
| INGN@2014-02-14 | INGN | 0.027% | 4.6% | 1419 |
| RUN@2015-08-05 | RUN | -0.026% | -4.5% | 1048 |
| ASPS@2009-08-10 | ASPS | 0.026% | 4.4% | 2223 |
| PRIM@2008-08-04 | PRIM | 0.025% | 4.3% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00131 | 199.7% | -0.2607% | -4.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00145 | 134.8% | -0.1951% | -3.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00129 | 120.1% | 0.1551% | 2.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00124 | 121.7% | 0.1504% | 2.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00094 | 151.2% | 0.1423% | 2.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00133 | 103.9% | -0.1385% | -2.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00145 | 92.7% | -0.1348% | -2.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00070 | 193.5% | 0.1346% | 2.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00118 | 112.2% | 0.1324% | 2.3% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00122 | 92.6% | -0.1129% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | -0.02 | -0.30 |

## Trials

Trials in this window, every evaluation counted: **51,788**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
