# r2_fc32_cash_confirmation__ctrl_c_h5

Control on the __h5 book: c = clip(SUR(cfo_q / A1), +-3) / 3 alone, held 5 sessions from the 10-Q.

Family FU-C, catalogue idea FC32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.76** |
| Sharpe, gross, unsmoothed | 1.76 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.74 / 1.74 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.80 / 1.80 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 34% / 23% / 13% |
| rank IC (1 session ahead), mean | 0.0062 |
| IC information ratio, annualised | 4.31 |
| IC t-stat (Newey-West, 10 lags) | 7.33 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0219 / 8.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.47 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | -0.58 |
| Sharpe, net of the cost model ($100M) | -6.30 |
| annual return, net of 5 bps | 0.51% |
| daily turnover | 33.0% |
| cost-model cost a year | 28.43% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.04% / 1.73% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 42% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.76 | 1.50 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.76 | 1.50 |
| residual Sharpe after momentum and reversal | 1.74 | 1.55 |
| Sharpe, gross, returns clipped at ±30% | 1.80 | 1.59 |
| rank IC x 100 | 0.62 | 0.66 |
| IC t-stat | 7.33 | 7.31 |
| P&L t-stat, gross, unsmoothed | 5.47 | 4.50 |
| Sharpe, gross, best-net half-life | 1.76 | 1.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.12 |
| best-net half-life | 0 | 0 |
| style R² | 0.05 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.76 | **1.74** | 0.07 | -0.01 | 0.02 |
| unsmoothed (h0) | 1.76 | 1.74 | 0.07 | -0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.13 | 0.01 | 0.02 | -0.03 | -0.05 | 0.09 | 0.01 | -0.01 | 0.11 | -0.06 | -0.08 | -0.06 | -0.05 | 0.11 | 0.05 | 0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.19 | 1.76 | 0.51% | 4.16% | 33.0% |
| 2 | 0.03 | 1.17 | 0.06% | 2.55% | 20.2% |
| 5 | -0.44 | 0.74 | -0.70% | 1.70% | 13.5% |
| 10 | -0.51 | 0.58 | -0.73% | 1.35% | 10.7% |
| 20 | -0.12 | 0.47 | -0.17% | 0.64% | 5.1% |
| 40 | 0.03 | 0.46 | 0.05% | 0.46% | 3.6% |
| 60 | 0.08 | 0.48 | 0.14% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.62 | 0.41 | 0.33 | 0.28 | 0.20 | 0.17 | 0.10 | 0.14 | 0.17 | 0.16 | 0.17 | 0.09 | 0.09 | 0.06 | 0.04 | 0.05 | 0.03 | 0.07 | 0.01 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.54 | 1.35 | -0.73 | 1.35 | -0.73 | 1.35 | -0.73 |
| 2013 | 0.69 | 2.20 | -0.63 | 2.20 | -0.63 | 2.20 | -0.63 |
| 2014 | 0.43 | 2.08 | -0.47 | 2.08 | -0.47 | 2.08 | -0.47 |
| 2015 | 0.90 | 3.43 | 1.57 | 3.43 | 1.57 | 3.43 | 1.57 |
| 2016 | 0.68 | 3.27 | 1.43 | 3.27 | 1.43 | 3.27 | 1.43 |
| 2017 | 1.45 | 3.44 | 1.42 | 3.44 | 1.42 | 3.44 | 1.42 |
| 2018 | 0.74 | 2.52 | 0.87 | 2.52 | 0.87 | 2.52 | 0.87 |
| 2019 | 0.51 | 0.90 | -1.04 | 0.90 | -1.04 | 0.90 | -1.04 |
| 2020 | 0.26 | 0.94 | 0.07 | 0.94 | 0.07 | 0.94 | 0.07 |
| 2021 | 0.03 | 0.53 | -0.87 | 0.53 | -0.87 | 0.53 | -0.87 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.76

- Top 1% of name-days: 34% of the gross P&L (23% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 1.80 (return a year 4.83% against 4.78%).
- Against the market: long side 3.04% a year (Sharpe 1.35), short side 1.73% (Sharpe 0.74; positive = its names lagged the market); long share 64%. Raw: long 3.26%, short 1.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 62% | 2.95% | 1.63 | 0.12 |
| mid | 26% | 1.24% | 0.72 | 0.13 |
| high | 12% | 0.58% | 0.40 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITEK@2015-02-18 | RCKT | -0.198% | -4.1% | 40 |
| CTRN@2005-05-18 | CTRN | 0.196% | 4.1% | 79 |
| CMTL@2004-01-02 | CMTL | 0.183% | 3.8% | 105 |
| JWN@2004-01-02 | JWN | 0.165% | 3.5% | 106 |
| DDS@2004-01-02 | DDS | 0.151% | 3.2% | 106 |
| FRAN@2011-07-22 | FRAN | -0.141% | -3.0% | 59 |
| TDSC@2004-01-02 | DDD | -0.135% | -2.8% | 164 |
| LORL@2005-12-08 | LORL | 0.134% | 2.8% | 152 |
| HQY@2014-07-31 | HQY | 0.125% | 2.6% | 67 |
| BNFT@2013-09-18 | BNFT | 0.125% | 2.6% | 114 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-18 | LORL@2005-12-08 | LORL | -0.05724 | -26.2% | 1.4996% | 3.1% |  |
| 2020-03-16 | FLXN@2014-02-12 | FLXN | -0.04199 | -32.2% | 1.3537% | 2.8% |  |
| 2020-03-16 | AXSM@2015-11-19 | AXSM | 0.03547 | -29.9% | -1.0598% | -2.2% |  |
| 2020-03-18 | FLXN@2014-02-12 | FLXN | -0.04613 | -21.8% | 1.0058% | 2.1% |  |
| 2020-03-16 | ITEK@2015-02-18 | RCKT | 0.04503 | -22.0% | -0.9889% | -2.1% |  |
| 2020-03-19 | STML@2013-01-29 | STML | 0.04303 | 22.9% | 0.9842% | 2.1% |  |
| 2020-03-18 | TRMR@2013-06-27 | TLRA | -0.04521 | -20.7% | 0.9355% | 2.0% |  |
| 2020-03-18 | STML@2013-01-29 | STML | 0.04648 | -19.6% | -0.9099% | -1.9% |  |
| 2020-03-19 | HDS@2013-06-27 | HDS | -0.03551 | 23.6% | -0.8387% | -1.8% |  |
| 2020-03-18 | TROX@2012-06-18 | TROX | 0.04239 | -19.2% | -0.8148% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.98 | 0.42 | 0.43 |

## Trials

Trials in this window, every evaluation counted: **79,557**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
