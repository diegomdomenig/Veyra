# r2_ma16_foreign_overnight_gap__k3_calm

Foreign overnight gap: the move a stock's within-industry exposures to market-purged country ETF returns imply from today's overnight country-ETF moves (the foreign sessions), the part not in its own open: ``__k3`` on sessions whose span shock is not large (root-mean-square standardised size at or below its trailing 252-session two-thirds quantile); flat on the others (large foreign moves are attended to and absorbed by 15:30).

Family MA, catalogue idea MA16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.91** |
| Sharpe, gross, unsmoothed | 0.91 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.95 / 0.95 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.92 / 0.92 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 22% / 10% / 7% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 1.07 |
| IC t-stat (Newey-West, 10 lags) | 2.93 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 2.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.88 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.68 |
| Sharpe, net of 5 bps/side, best-gross half-life | -7.05 |
| Sharpe, net, traded one session later | -0.83 |
| Sharpe, net of the cost model ($100M) | -1.65 |
| annual return, net of 5 bps | -1.10% |
| daily turnover | 9.0% |
| cost-model cost a year | 2.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.52% / -0.23% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 67% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.91 | 0.73 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.91 | 0.56 |
| residual Sharpe after momentum and reversal | 0.95 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 0.92 | 0.74 |
| rank IC x 100 | 0.26 | 0.23 |
| IC t-stat | 2.93 | 1.84 |
| P&L t-stat, gross, unsmoothed | 2.88 | 1.99 |
| Sharpe, gross, best-net half-life | 0.18 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.68 | -0.60 |
| best-net half-life | 60 | 60 |
| style R² | 0.17 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.91 | **0.95** | -0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.91 | 0.95 | -0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.17 | 0.10 | -0.02 | 0.05 | -0.06 | 0.31 | 0.12 | 0.16 | 0.06 | -0.12 | -0.21 | -0.20 | -0.22 | 0.14 | 0.17 | -0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.05 | 0.91 | -8.67% | 9.58% | 76.1% |
| 2 | -3.14 | 0.70 | -4.56% | 5.32% | 42.2% |
| 5 | -2.20 | 0.43 | -3.20% | 3.58% | 28.4% |
| 10 | -1.66 | 0.34 | -2.38% | 2.62% | 20.8% |
| 20 | -1.13 | 0.24 | -1.76% | 1.89% | 15.0% |
| 40 | -0.80 | 0.19 | -1.30% | 1.35% | 10.7% |
| 60 | -0.68 | 0.18 | -1.10% | 1.14% | 9.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | -0.02 | 0.08 | 0.07 | -0.06 | 0.05 | 0.07 | 0.08 | 0.09 | -0.04 | 0.05 | -0.13 | -0.26 | 0.03 | -0.12 | -0.02 | 0.07 | -0.04 | 0.12 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | 1.10 | -9.50 | 1.10 | -9.50 | -0.58 | -1.70 |
| 2013 | -0.36 | -1.40 | -12.44 | -1.40 | -12.44 | -1.08 | -2.16 |
| 2014 | 0.45 | 2.49 | -9.64 | 2.49 | -9.64 | -0.04 | -1.05 |
| 2015 | 0.21 | 0.71 | -7.11 | 0.71 | -7.11 | 2.48 | 1.79 |
| 2016 | 0.08 | 0.30 | -7.08 | 0.30 | -7.08 | -1.01 | -2.06 |
| 2017 | 0.21 | 0.56 | -9.24 | 0.56 | -9.24 | -1.48 | -2.58 |
| 2018 | 0.01 | 0.58 | -8.61 | 0.58 | -8.61 | 0.32 | -0.84 |
| 2019 | 0.89 | 2.48 | -4.65 | 2.48 | -4.65 | -1.25 | -2.64 |
| 2020 | 0.07 | 0.41 | -4.76 | 0.41 | -4.76 | 1.26 | 0.63 |
| 2021 | 0.37 | 1.43 | -5.18 | 1.43 | -5.18 | 0.85 | 0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.91

- Top 1% of name-days: 22% of the gross P&L (10% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 1.07% against 1.08%).
- Against the market: long side 1.06% a year (Sharpe 1.15), short side 0.02% (Sharpe 0.02; positive = its names lagged the market); long share 98%. Raw: long 5.47%, short -4.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.21% | 0.32 | 0.20 |
| mid | 71% | 0.77% | 1.27 | 0.22 |
| high | 9% | 0.10% | 0.15 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZUMZ@2005-05-06 | ZUMZ | 0.023% | 2.2% | 1685 |
| AIMT@2015-08-06 |  | -0.022% | -2.0% | 391 |
| MRO@2004-01-02 | MRO | 0.021% | 2.0% | 1640 |
| MGNX@2013-10-10 | MGNX | 0.021% | 1.9% | 941 |
| CVI@2007-10-23 | CVI | 0.019% | 1.7% | 1685 |
| MLHR@2004-01-02 | MLKN | -0.018% | -1.7% | 1685 |
| INFN@2007-06-07 | INFN | 0.018% | 1.6% | 1236 |
| GME@2004-01-02 | GME | -0.017% | -1.6% | 1548 |
| SYNA@2004-01-02 | SYNA | 0.017% | 1.6% | 1685 |
| CLVS@2011-11-16 | CLVS | 0.017% | 1.5% | 1030 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00116 | 171.6% | -0.1986% | -1.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00124 | 134.8% | -0.1665% | -1.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00090 | 172.2% | 0.1547% | 1.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00147 | 92.7% | -0.1367% | -1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00058 | 230.9% | 0.1341% | 1.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00094 | 119.6% | 0.1119% | 1.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00088 | 120.1% | -0.1051% | -1.0% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00102 | -89.9% | 0.0912% | 0.8% | yes |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | -0.00128 | 69.6% | -0.0889% | -0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00050 | 170.8% | -0.0852% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.40 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **35,520**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
