# r2_fc3_fund_breadth__xesue_small

__xesue in the less liquid half only (names outside at 0).

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.49 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.71 / 0.71 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -68% / 12% / 17% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.72 |
| IC t-stat (Newey-West, 10 lags) | 5.16 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0059 / 5.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.09 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -1.31 |
| annual return, net of 5 bps | 0.37% |
| daily turnover | 6.7% |
| cost-model cost a year | 4.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / 0.62% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.61 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.66 | 0.61 |
| residual Sharpe after momentum and reversal | 0.49 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.67 |
| rank IC x 100 | 0.32 | 0.34 |
| IC t-stat | 5.16 | 5.21 |
| P&L t-stat, gross, unsmoothed | 2.09 | 1.94 |
| Sharpe, gross, best-net half-life | 0.66 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.18 |
| best-net half-life | 0 | 60 |
| style R² | 0.32 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.66 | **0.49** | 0.26 | 0.03 | 0.28 |
| unsmoothed (h0) | 0.66 | 0.49 | 0.26 | 0.03 | 0.28 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.14 | 0.12 | -0.03 | 0.03 | 0.03 | 0.46 | -0.09 | 0.18 | 0.11 | -0.23 | -0.22 | -0.17 | -0.13 | 0.36 | 0.32 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.16 | 0.66 | 0.37% | 0.84% | 6.7% |
| 2 | 0.10 | 0.48 | 0.23% | 0.60% | 4.8% |
| 5 | 0.05 | 0.39 | 0.11% | 0.52% | 4.1% |
| 10 | 0.02 | 0.33 | 0.05% | 0.47% | 3.7% |
| 20 | 0.02 | 0.31 | 0.04% | 0.42% | 3.3% |
| 40 | 0.07 | 0.34 | 0.17% | 0.38% | 3.0% |
| 60 | 0.13 | 0.38 | 0.30% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.29 | 0.27 | 0.28 | 0.29 | 0.26 | 0.24 | 0.25 | 0.25 | 0.25 | 0.25 | 0.23 | 0.25 | 0.25 | 0.24 | 0.24 | 0.23 | 0.22 | 0.23 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | 1.58 | 1.02 | 1.58 | 1.02 | 1.58 | 1.02 |
| 2013 | 0.29 | 1.42 | 0.73 | 1.42 | 0.73 | 1.42 | 0.73 |
| 2014 | 0.28 | 0.67 | -0.03 | 0.67 | -0.03 | 0.67 | -0.03 |
| 2015 | 0.44 | 0.70 | 0.19 | 0.70 | 0.19 | 0.70 | 0.19 |
| 2016 | 0.10 | -1.63 | -2.10 | -1.63 | -2.10 | -1.63 | -2.10 |
| 2017 | 0.85 | 3.12 | 2.64 | 3.12 | 2.64 | 3.12 | 2.64 |
| 2018 | 0.24 | 0.12 | -0.43 | 0.12 | -0.43 | 0.12 | -0.43 |
| 2019 | 0.07 | 0.58 | 0.02 | 0.58 | 0.02 | 0.58 | 0.02 |
| 2020 | 0.22 | -0.22 | -0.54 | -0.22 | -0.54 | -0.22 | -0.54 |
| 2021 | 0.42 | 1.64 | 1.10 | 1.64 | 1.10 | 1.64 | 1.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.66

- Top 1% of name-days: -68% of the gross P&L (12% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 1.51% against 1.46%).
- Against the market: long side 0.82% a year (Sharpe 0.37), short side 0.62% (Sharpe 0.28; positive = its names lagged the market); long share 57%. Raw: long 8.71%, short -7.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 0.82% | 0.46 | 0.66 |
| mid | 44% | 0.64% | 0.56 | 0.34 |
| high | 0% | 0.00% | 0.40 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FIZ@2004-01-02 | FIZZ | 0.064% | 4.4% | 1231 |
| TROX@2012-06-18 | TROX | 0.062% | 4.2% | 1487 |
| ADPT@2014-06-25 | ADPT | 0.058% | 4.0% | 226 |
| ARVN@2018-09-27 | ARVN | -0.057% | -3.9% | 356 |
| SNCR@2006-06-15 | SNCR | 0.057% | 3.9% | 1482 |
| IMGN@2004-01-02 | IMGN | 0.056% | 3.9% | 1310 |
| SGMO@2004-01-02 | SGMO | 0.056% | 3.9% | 1674 |
| GNCMA@2004-01-02 | GLIBA | -0.056% | -3.8% | 958 |
| TTI@2004-01-02 | TTI | 0.054% | 3.7% | 1027 |
| YELL@2004-01-02 | YRCW | -0.048% | -3.3% | 1212 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00350 | 172.2% | 0.6036% | 4.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00152 | 230.9% | 0.3513% | 2.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00228 | 120.1% | 0.2735% | 1.9% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00287 | 95.1% | -0.2731% | -1.9% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00290 | 92.8% | -0.2693% | -1.8% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00294 | -82.8% | -0.2432% | -1.7% | yes |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | 0.00325 | 74.6% | 0.2427% | 1.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00215 | 112.4% | -0.2418% | -1.7% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00256 | 88.3% | 0.2260% | 1.5% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00266 | 84.2% | -0.2242% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.39 | 2.94 |

## Trials

Trials in this window, every evaluation counted: **21,184**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
