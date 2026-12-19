# r2_fc32_cash_confirmation__fade_z_h10

__fade_h10 with a winsorised z-score instead of rank.

Family FU-C, catalogue idea FC32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.21** |
| Sharpe, gross, unsmoothed | 1.21 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.17 / 1.17 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.26 / 1.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 40% / 28% / 12% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 2.71 |
| IC t-stat (Newey-West, 10 lags) | 6.68 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0131 / 6.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.82 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.05 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | 0.30% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.95% / 0.04% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 68% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.21 | 0.93 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.21 | 0.93 |
| residual Sharpe after momentum and reversal | 1.17 | 0.94 |
| Sharpe, gross, returns clipped at ±30% | 1.26 | 0.99 |
| rank IC x 100 | 0.40 | 0.41 |
| IC t-stat | 6.68 | 6.80 |
| P&L t-stat, gross, unsmoothed | 3.82 | 3.12 |
| Sharpe, gross, best-net half-life | 0.52 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.35 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.21 | **1.17** | 0.16 | -0.02 | 0.04 |
| unsmoothed (h0) | 1.21 | 1.17 | 0.16 | -0.02 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.15 | -0.02 | 0.01 | -0.03 | -0.11 | 0.50 | 0.01 | 0.16 | 0.11 | -0.14 | -0.19 | 0.02 | -0.12 | 0.27 | 0.35 | -0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.05 | 1.21 | -0.16% | 4.32% | 34.3% |
| 2 | -0.23 | 0.69 | -0.66% | 2.42% | 19.2% |
| 5 | -0.27 | 0.61 | -0.57% | 1.62% | 12.9% |
| 10 | -0.37 | 0.43 | -0.71% | 1.29% | 10.2% |
| 20 | 0.02 | 0.50 | 0.05% | 0.64% | 5.1% |
| 40 | 0.13 | 0.51 | 0.24% | 0.47% | 3.7% |
| 60 | 0.16 | 0.52 | 0.30% | 0.42% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.30 | 0.24 | 0.20 | 0.17 | 0.15 | 0.13 | 0.18 | 0.17 | 0.14 | 0.11 | 0.20 | 0.23 | 0.25 | 0.17 | 0.19 | 0.14 | 0.14 | 0.15 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.58 | 1.87 | -0.07 | 1.87 | -0.07 | 1.42 | 1.08 |
| 2013 | 0.11 | -0.64 | -2.65 | -0.64 | -2.65 | 0.44 | -0.06 |
| 2014 | 0.31 | 1.06 | -0.49 | 1.06 | -0.49 | 0.44 | -0.07 |
| 2015 | 0.50 | 2.82 | 1.51 | 2.82 | 1.51 | 1.89 | 1.51 |
| 2016 | 0.76 | 3.31 | 1.82 | 3.31 | 1.82 | -0.22 | -0.58 |
| 2017 | 0.56 | 1.49 | -0.13 | 1.49 | -0.13 | 1.05 | 0.69 |
| 2018 | 0.64 | 1.70 | 0.16 | 1.70 | 0.16 | 1.78 | 1.36 |
| 2019 | 0.21 | 0.20 | -1.25 | 0.20 | -1.25 | -1.43 | -1.85 |
| 2020 | 0.17 | 0.52 | -0.18 | 0.52 | -0.18 | -1.24 | -1.50 |
| 2021 | 0.23 | 1.02 | -0.10 | 1.02 | -0.10 | 2.30 | 1.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.21

- Top 1% of name-days: 40% of the gross P&L (28% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 1.26 (return a year 4.34% against 4.33%).
- Against the market: long side 2.73% a year (Sharpe 0.85), short side 1.58% (Sharpe 0.46; positive = its names lagged the market); long share 63%. Raw: long 8.27%, short -3.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 2.44% | 1.10 | 0.18 |
| mid | 14% | 0.59% | 0.25 | 0.21 |
| high | 30% | 1.30% | 0.52 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GMCR@2004-01-02 | GMCR | 0.260% | 6.0% | 140 |
| DDS@2004-01-02 | DDS | 0.229% | 5.3% | 368 |
| CONN@2004-01-02 | CONN | 0.217% | 5.0% | 226 |
| FRAN@2011-07-22 | FRAN | -0.216% | -5.0% | 196 |
| GIII@2004-01-02 | GIII | 0.198% | 4.6% | 324 |
| MARA@2014-07-28 | MARA | 0.184% | 4.2% | 40 |
| GCO@2004-01-02 | GCO | -0.174% | -4.0% | 301 |
| WDC@2004-01-02 | WDC | -0.166% | -3.8% | 368 |
| GES@2004-01-02 | GES | 0.165% | 3.8% | 345 |
| PETS@2004-01-23 | PETS | -0.156% | -3.6% | 314 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | PETS@2004-01-23 | PETS | -0.03818 | 58.4% | -2.2295% | -5.2% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.03078 | 71.9% | 2.2141% | 5.1% |  |
| 2016-09-21 | CONN@2004-01-02 | CONN | 0.08650 | 16.9% | 1.4644% | 3.4% |  |
| 2020-03-19 | BNFT@2013-09-18 | BNFT | -0.04042 | 34.6% | -1.3995% | -3.2% |  |
| 2014-12-02 | DGLY@2008-01-02 | DGLY | -0.03016 | 45.2% | -1.3639% | -3.2% |  |
| 2020-04-15 | LTD@2004-01-02 | LB | -0.12137 | -10.3% | 1.2508% | 2.9% |  |
| 2014-12-08 | LQDT@2006-02-23 | LQDT | -0.04365 | -27.0% | 1.1785% | 2.7% |  |
| 2020-03-24 | FIVE@2012-07-19 | FIVE | -0.04682 | 22.5% | -1.0516% | -2.4% |  |
| 2021-04-01 | SLTD@2015-03-04 | SUNW | 0.06491 | 15.8% | 1.0259% | 2.4% |  |
| 2020-03-24 | GPS@2004-01-02 | GPS | -0.03336 | 29.5% | -0.9828% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.45 | 0.33 | 0.45 |

## Trials

Trials in this window, every evaluation counted: **79,515**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
