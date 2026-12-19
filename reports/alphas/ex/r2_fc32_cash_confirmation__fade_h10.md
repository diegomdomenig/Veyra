# r2_fc32_cash_confirmation__fade_h10

__fade (e x conf = |e| c) held 10 sessions from the 10-Q; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.42** |
| Sharpe, gross, unsmoothed | 1.42 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.40 / 1.40 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.45 / 1.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 29% / 24% / 19% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 3.17 |
| IC t-stat (Newey-West, 10 lags) | 7.58 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0148 / 7.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.52 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | 0.11% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.72% / 0.07% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 68% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.42 | 1.15 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.42 | 1.15 |
| residual Sharpe after momentum and reversal | 1.40 | 1.19 |
| Sharpe, gross, returns clipped at ±30% | 1.45 | 1.18 |
| rank IC x 100 | 0.46 | 0.44 |
| IC t-stat | 7.58 | 7.28 |
| P&L t-stat, gross, unsmoothed | 4.52 | 3.81 |
| Sharpe, gross, best-net half-life | 0.50 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | 0.00 |
| best-net half-life | 60 | 60 |
| style R² | 0.34 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.42 | **1.40** | 0.11 | -0.02 | 0.03 |
| unsmoothed (h0) | 1.42 | 1.40 | 0.11 | -0.02 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.15 | 0.01 | 0.00 | -0.01 | -0.11 | 0.50 | -0.01 | 0.17 | 0.10 | -0.18 | -0.21 | -0.01 | -0.13 | 0.29 | 0.34 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.08 | 1.42 | -0.22% | 4.15% | 32.9% |
| 2 | -0.33 | 0.81 | -0.74% | 2.35% | 18.6% |
| 5 | -0.52 | 0.61 | -0.82% | 1.57% | 12.4% |
| 10 | -0.68 | 0.36 | -0.98% | 1.25% | 9.9% |
| 20 | -0.17 | 0.44 | -0.24% | 0.62% | 4.9% |
| 40 | 0.01 | 0.48 | 0.01% | 0.47% | 3.7% |
| 60 | 0.07 | 0.50 | 0.11% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.34 | 0.27 | 0.19 | 0.19 | 0.15 | 0.14 | 0.19 | 0.16 | 0.14 | 0.09 | 0.08 | 0.10 | 0.09 | 0.12 | 0.19 | 0.14 | 0.14 | 0.12 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.46 | 2.11 | -0.20 | 2.11 | -0.20 | 2.02 | 1.59 |
| 2013 | 0.31 | -0.17 | -2.62 | -0.17 | -2.62 | 0.47 | -0.14 |
| 2014 | 0.51 | 1.58 | -0.56 | 1.58 | -0.56 | 0.96 | 0.37 |
| 2015 | 0.65 | 3.57 | 1.75 | 3.57 | 1.75 | 1.88 | 1.40 |
| 2016 | 0.68 | 3.94 | 2.14 | 3.94 | 2.14 | -0.74 | -1.17 |
| 2017 | 0.60 | 1.32 | -0.73 | 1.32 | -0.73 | 0.50 | 0.05 |
| 2018 | 0.50 | 2.22 | 0.47 | 2.22 | 0.47 | 2.23 | 1.75 |
| 2019 | 0.29 | 0.04 | -1.58 | 0.04 | -1.58 | -1.19 | -1.67 |
| 2020 | 0.36 | 0.88 | 0.11 | 0.88 | 0.11 | -1.56 | -1.87 |
| 2021 | 0.17 | 0.82 | -0.59 | 0.82 | -0.59 | 2.11 | 1.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.42

- Top 1% of name-days: 29% of the gross P&L (24% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 1.45 (return a year 4.11% against 4.10%).
- Against the market: long side 2.47% a year (Sharpe 0.87), short side 1.62% (Sharpe 0.57; positive = its names lagged the market); long share 60%. Raw: long 8.00%, short -3.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 2.30% | 1.23 | 0.19 |
| mid | 8% | 0.32% | 0.18 | 0.21 |
| high | 36% | 1.48% | 0.76 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRAN@2011-07-22 | FRAN | -0.227% | -5.5% | 196 |
| GIII@2004-01-02 | GIII | 0.186% | 4.5% | 324 |
| EXPR@2010-05-13 | EXPR | -0.159% | -3.9% | 220 |
| GMCR@2004-01-02 | GMCR | 0.151% | 3.7% | 140 |
| CONN@2004-01-02 | CONN | 0.149% | 3.6% | 226 |
| DDS@2004-01-02 | DDS | 0.148% | 3.6% | 368 |
| JWN@2004-01-02 | JWN | 0.145% | 3.5% | 368 |
| CTRN@2005-05-18 | CTRN | 0.127% | 3.1% | 237 |
| GES@2004-01-02 | GES | 0.126% | 3.1% | 345 |
| OSTK@2004-01-02 | OSTK | 0.119% | 2.9% | 290 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | PETS@2004-01-23 | PETS | -0.02190 | 58.4% | -1.2787% | -3.1% |  |
| 2020-06-01 | MYOV@2016-10-27 | MYOV | 0.03016 | 38.2% | 1.1524% | 2.8% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.01589 | 71.9% | 1.1430% | 2.8% |  |
| 2020-04-15 | PVH@2004-01-02 | PVH | -0.09416 | -11.7% | 1.1053% | 2.7% |  |
| 2020-04-06 | PVH@2004-01-02 | PVH | -0.03476 | 28.1% | -0.9780% | -2.4% |  |
| 2014-12-02 | DGLY@2008-01-02 | DGLY | -0.02007 | 45.2% | -0.9077% | -2.2% |  |
| 2016-09-21 | CONN@2004-01-02 | CONN | 0.05155 | 16.9% | 0.8728% | 2.1% |  |
| 2020-06-24 | VVI@2004-01-02 | VVI | -0.05416 | -14.1% | 0.7663% | 1.9% |  |
| 2020-03-19 | BNFT@2013-09-18 | BNFT | -0.02195 | 34.6% | -0.7601% | -1.9% |  |
| 2020-04-07 | TPNL@2018-08-10 | PAYS | -0.03389 | 22.2% | -0.7532% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.64 | 0.25 | 0.51 |

## Trials

Trials in this window, every evaluation counted: **78,528**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
