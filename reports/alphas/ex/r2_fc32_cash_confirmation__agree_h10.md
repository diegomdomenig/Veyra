# r2_fc32_cash_confirmation__agree_h10

__agree held 10 sessions from the 10-Q; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.99** |
| Sharpe, gross, unsmoothed | 0.99 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.98 / 0.98 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.05 / 1.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 48% / 24% / -1% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 2.50 |
| IC t-stat (Newey-West, 10 lags) | 5.82 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 44% |
| event IC (scored names only), mean / t-stat | 0.0173 / 5.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.10 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.39 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.46 |
| annual return, net of 5 bps | -0.28% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.32% / 0.05% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 68% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.99 | 0.71 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.99 | 0.71 |
| residual Sharpe after momentum and reversal | 0.98 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 1.05 | 0.77 |
| rank IC x 100 | 0.39 | 0.41 |
| IC t-stat | 5.82 | 5.30 |
| P&L t-stat, gross, unsmoothed | 3.10 | 2.28 |
| Sharpe, gross, best-net half-life | 0.20 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.48 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.99 | **0.98** | 0.19 | -0.05 | 0.08 |
| unsmoothed (h0) | 0.99 | 0.98 | 0.19 | -0.05 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.19 | -0.00 | 0.02 | -0.02 | -0.08 | 0.59 | -0.04 | 0.19 | 0.17 | -0.22 | -0.26 | 0.01 | -0.13 | 0.34 | 0.48 | -0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.39 | 0.99 | -1.23% | 4.19% | 33.2% |
| 2 | -0.53 | 0.49 | -1.33% | 2.36% | 18.8% |
| 5 | -0.48 | 0.45 | -0.93% | 1.58% | 12.5% |
| 10 | -0.63 | 0.19 | -1.15% | 1.26% | 10.0% |
| 20 | -0.26 | 0.20 | -0.48% | 0.61% | 4.8% |
| 40 | -0.19 | 0.18 | -0.36% | 0.45% | 3.6% |
| 60 | -0.15 | 0.20 | -0.28% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.27 | 0.28 | 0.21 | 0.26 | 0.18 | 0.17 | 0.21 | 0.23 | 0.18 | 0.20 | 0.17 | 0.15 | 0.13 | 0.10 | 0.14 | 0.13 | 0.10 | 0.13 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 0.55 | -1.28 | 0.55 | -1.28 | 1.67 | 1.27 |
| 2013 | 0.22 | -0.29 | -2.37 | -0.29 | -2.37 | -0.09 | -0.63 |
| 2014 | 0.31 | 0.08 | -1.99 | 0.08 | -1.99 | 0.65 | 0.12 |
| 2015 | 0.77 | 2.86 | 0.91 | 2.86 | 0.91 | 1.79 | 1.43 |
| 2016 | 0.60 | 3.05 | 1.35 | 3.05 | 1.35 | -1.17 | -1.51 |
| 2017 | 0.89 | 1.78 | -0.11 | 1.78 | -0.11 | 0.60 | 0.24 |
| 2018 | 0.48 | 1.56 | -0.26 | 1.56 | -0.26 | 0.90 | 0.48 |
| 2019 | 0.12 | -0.07 | -1.60 | -0.07 | -1.60 | -1.65 | -2.07 |
| 2020 | 0.14 | 0.83 | 0.14 | 0.83 | 0.14 | -1.20 | -1.43 |
| 2021 | 0.08 | 0.62 | -0.70 | 0.62 | -0.70 | 1.92 | 1.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.99

- Top 1% of name-days: 48% of the gross P&L (24% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.05 (return a year 3.22% against 3.12%).
- Against the market: long side 1.99% a year (Sharpe 0.68), short side 1.15% (Sharpe 0.38; positive = its names lagged the market); long share 63%. Raw: long 7.51%, short -4.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 1.80% | 0.85 | 0.19 |
| mid | 12% | 0.39% | 0.20 | 0.21 |
| high | 30% | 0.94% | 0.46 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRAN@2011-07-22 | FRAN | -0.236% | -7.6% | 196 |
| GIII@2004-01-02 | GIII | 0.175% | 5.6% | 324 |
| DDS@2004-01-02 | DDS | 0.169% | 5.4% | 368 |
| FD@2004-01-02 | M | 0.157% | 5.0% | 350 |
| DLTH@2015-11-20 | DLTH | -0.152% | -4.9% | 84 |
| PVH@2004-01-02 | PVH | -0.134% | -4.3% | 334 |
| EXPR@2010-05-13 | EXPR | -0.130% | -4.2% | 220 |
| CTRN@2005-05-18 | CTRN | 0.124% | 4.0% | 237 |
| OSTK@2004-01-02 | OSTK | 0.118% | 3.8% | 290 |
| CREE@2004-01-02 | WOLF | -0.118% | -3.8% | 319 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | PETS@2004-01-23 | PETS | -0.02988 | 58.4% | -1.7449% | -5.6% |  |
| 2020-04-06 | PVH@2004-01-02 | PVH | -0.04394 | 28.1% | -1.2365% | -4.0% |  |
| 2020-04-07 | PVH@2004-01-02 | PVH | -0.05661 | 17.7% | -1.0007% | -3.2% |  |
| 2020-06-01 | MYOV@2016-10-27 | MYOV | 0.02357 | 38.2% | 0.9006% | 2.9% |  |
| 2014-12-02 | DGLY@2008-01-02 | DGLY | -0.01964 | 45.2% | -0.8881% | -2.8% |  |
| 2020-04-15 | PVH@2004-01-02 | PVH | -0.07538 | -11.7% | 0.8848% | 2.8% |  |
| 2021-06-03 | PETS@2004-01-23 | PETS | -0.02813 | -28.3% | 0.7969% | 2.6% |  |
| 2020-03-24 | OSTK@2004-01-02 | OSTK | 0.02565 | 25.8% | 0.6622% | 2.1% |  |
| 2020-04-06 | DKS@2004-01-02 | DKS | -0.03090 | 21.1% | -0.6528% | -2.1% |  |
| 2020-04-09 | BLI@2004-01-02 | BIG | -0.02660 | 24.5% | -0.6511% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.41 | 0.31 | 0.53 |

## Trials

Trials in this window, every evaluation counted: **78,696**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
