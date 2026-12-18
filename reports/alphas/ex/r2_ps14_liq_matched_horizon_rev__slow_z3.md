# r2_ps14_liq_matched_horizon_rev__slow_z3

-Z_3 to t-1 only in the slowest third (plateau).

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.29** |
| Sharpe, gross, unsmoothed | 1.29 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.06 / 1.06 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.28 / 1.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 11% / 6% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.56 |
| IC t-stat (Newey-West, 10 lags) | 1.55 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 1.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.46 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.44 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | -0.09% |
| daily turnover | 11.0% |
| cost-model cost a year | 2.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.21% / 0.36% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.29 | 1.09 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.29 | 1.09 |
| residual Sharpe after momentum and reversal | 1.06 | 0.89 |
| Sharpe, gross, returns clipped at ±30% | 1.28 | 1.08 |
| rank IC x 100 | 0.11 | 0.17 |
| IC t-stat | 1.55 | 1.91 |
| P&L t-stat, gross, unsmoothed | 3.46 | 3.01 |
| Sharpe, gross, best-net half-life | 0.66 | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | 0.15 |
| best-net half-life | 40 | 40 |
| style R² | 0.58 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.29 | **1.06** | 0.00 | 0.44 | 0.56 |
| unsmoothed (h0) | 1.29 | 1.06 | 0.00 | 0.44 | 0.56 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.26 | -0.12 | -0.15 | 0.11 | 0.12 | -0.57 | -0.38 | -0.23 | -0.24 | 0.28 | 0.34 | 0.27 | 0.26 | -0.17 | 0.58 | -0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.44 | 1.29 | -7.56% | 10.16% | 80.6% |
| 2 | -1.49 | 1.12 | -3.41% | 5.75% | 45.6% |
| 5 | -0.81 | 0.98 | -1.89% | 3.91% | 31.1% |
| 10 | -0.37 | 0.95 | -0.86% | 2.81% | 22.3% |
| 20 | -0.11 | 0.85 | -0.25% | 1.98% | 15.7% |
| 40 | -0.04 | 0.66 | -0.09% | 1.39% | 11.0% |
| 60 | -0.05 | 0.52 | -0.13% | 1.14% | 9.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.05 | -0.02 | -0.05 | -0.01 | 0.03 | -0.04 | -0.05 | -0.03 | 0.04 | 0.08 | 0.03 | -0.07 | -0.00 | 0.01 | 0.08 | -0.00 | 0.00 | -0.08 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | 3.11 | -5.39 | 3.11 | -5.39 | 2.28 | 1.20 |
| 2013 | 0.18 | 3.81 | -6.54 | 3.81 | -6.54 | 1.78 | 0.54 |
| 2014 | 0.21 | 1.00 | -6.26 | 1.00 | -6.26 | 1.19 | 0.01 |
| 2015 | 0.02 | 1.74 | -6.30 | 1.74 | -6.30 | -0.89 | -1.69 |
| 2016 | -0.08 | 0.21 | -6.10 | 0.21 | -6.10 | 1.74 | 0.65 |
| 2017 | 0.12 | 0.97 | -7.52 | 0.97 | -7.52 | 0.28 | -0.73 |
| 2018 | 0.14 | 0.99 | -5.52 | 0.99 | -5.52 | -0.38 | -1.21 |
| 2019 | 0.02 | 1.19 | -6.50 | 1.19 | -6.50 | 1.82 | 0.97 |
| 2020 | 0.25 | 2.21 | 0.20 | 2.21 | 0.20 | 0.29 | -0.02 |
| 2021 | -0.15 | 0.31 | -4.23 | 0.31 | -4.23 | 0.95 | 0.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.29

- Top 1% of name-days: 53% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.28 (return a year 2.83% against 2.85%).
- Against the market: long side 1.62% a year (Sharpe 0.56), short side 1.24% (Sharpe 0.35; positive = its names lagged the market); long share 57%. Raw: long 9.50%, short -6.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 1.31% | 1.05 | 0.41 |
| mid | 24% | 0.67% | 0.64 | 0.28 |
| high | 31% | 0.87% | 0.91 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ROLL@2005-08-10 | ROLL | 0.049% | 1.7% | 2206 |
| CVI@2007-10-23 | CVI | -0.048% | -1.7% | 835 |
| SBCF@2004-01-02 | SBCF | 0.045% | 1.6% | 1078 |
| USM@2004-01-02 | USM | 0.043% | 1.5% | 1833 |
| COKE@2004-01-02 | COKE | -0.043% | -1.5% | 1339 |
| ITT@2004-01-02 | ITT | 0.043% | 1.5% | 1363 |
| FULT@2004-01-02 | FULT | 0.042% | 1.5% | 2454 |
| SLAB@2004-01-02 | SLAB | 0.041% | 1.5% | 999 |
| CME@2004-01-02 | CME | -0.037% | -1.3% | 2185 |
| TDS@2004-01-02 | TDS | 0.037% | 1.3% | 730 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00281 | 92.6% | 0.2606% | 0.9% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00278 | 71.5% | 0.1985% | 0.7% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00285 | 62.9% | -0.1792% | -0.6% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | 0.00257 | 65.8% | 0.1694% | 0.6% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.00477 | 33.8% | -0.1613% | -0.6% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.00310 | 47.2% | -0.1464% | -0.5% |  |
| 2016-05-25 | CSC@2004-01-02 | CSC | -0.00308 | 42.1% | -0.1295% | -0.5% |  |
| 2020-03-18 | ANK@2004-01-02 | ATNI | -0.00327 | -38.6% | 0.1262% | 0.4% |  |
| 2020-05-14 | ALLO@2018-10-11 | ALLO | -0.00318 | 36.0% | -0.1144% | -0.4% |  |
| 2020-03-18 | HAFC@2004-01-02 | HAFC | 0.00337 | -33.5% | -0.1130% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.10 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **10,810**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
