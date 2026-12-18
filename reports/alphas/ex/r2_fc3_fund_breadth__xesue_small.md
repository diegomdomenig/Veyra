# r2_fc3_fund_breadth__xesue_small

__xesue in the less liquid half only (names outside at 0).

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.68** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.51 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.73 / 0.73 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -66% / 12% / 16% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 1.74 |
| IC t-stat (Newey-West, 10 lags) | 5.27 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0060 / 5.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.15 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -1.29 |
| annual return, net of 5 bps | 0.42% |
| daily turnover | 6.7% |
| cost-model cost a year | 4.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.86% / 0.64% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.68 | 0.63 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.68 | 0.63 |
| residual Sharpe after momentum and reversal | 0.51 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.73 | 0.68 |
| rank IC x 100 | 0.33 | 0.35 |
| IC t-stat | 5.27 | 5.31 |
| P&L t-stat, gross, unsmoothed | 2.15 | 1.98 |
| Sharpe, gross, best-net half-life | 0.68 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.21 |
| best-net half-life | 0 | 60 |
| style R² | 0.33 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.68 | **0.51** | 0.26 | 0.03 | 0.28 |
| unsmoothed (h0) | 0.68 | 0.51 | 0.26 | 0.03 | 0.28 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.13 | 0.13 | -0.04 | 0.03 | 0.04 | 0.46 | -0.09 | 0.18 | 0.11 | -0.23 | -0.22 | -0.16 | -0.13 | 0.36 | 0.33 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.19 | 0.68 | 0.42% | 0.84% | 6.7% |
| 2 | 0.13 | 0.51 | 0.28% | 0.60% | 4.8% |
| 5 | 0.07 | 0.41 | 0.17% | 0.52% | 4.1% |
| 10 | 0.05 | 0.36 | 0.11% | 0.47% | 3.7% |
| 20 | 0.05 | 0.34 | 0.12% | 0.42% | 3.3% |
| 40 | 0.10 | 0.37 | 0.24% | 0.38% | 3.0% |
| 60 | 0.16 | 0.41 | 0.38% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.29 | 0.28 | 0.28 | 0.28 | 0.26 | 0.24 | 0.25 | 0.26 | 0.25 | 0.25 | 0.23 | 0.24 | 0.24 | 0.24 | 0.24 | 0.22 | 0.22 | 0.23 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 1.68 | 1.12 | 1.68 | 1.12 | 1.68 | 1.12 |
| 2013 | 0.30 | 1.49 | 0.80 | 1.49 | 0.80 | 1.49 | 0.80 |
| 2014 | 0.30 | 0.60 | -0.09 | 0.60 | -0.09 | 0.60 | -0.09 |
| 2015 | 0.43 | 0.73 | 0.22 | 0.73 | 0.22 | 0.73 | 0.22 |
| 2016 | 0.12 | -1.60 | -2.07 | -1.60 | -2.07 | -1.60 | -2.07 |
| 2017 | 0.82 | 3.15 | 2.67 | 3.15 | 2.67 | 3.15 | 2.67 |
| 2018 | 0.24 | 0.12 | -0.43 | 0.12 | -0.43 | 0.12 | -0.43 |
| 2019 | 0.05 | 0.57 | -0.00 | 0.57 | -0.00 | 0.57 | -0.00 |
| 2020 | 0.23 | -0.21 | -0.53 | -0.21 | -0.53 | -0.21 | -0.53 |
| 2021 | 0.43 | 1.71 | 1.17 | 1.71 | 1.17 | 1.71 | 1.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.68

- Top 1% of name-days: -66% of the gross P&L (12% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 1.56% against 1.51%).
- Against the market: long side 0.86% a year (Sharpe 0.39), short side 0.64% (Sharpe 0.29; positive = its names lagged the market); long share 58%. Raw: long 8.75%, short -7.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 0.85% | 0.47 | 0.66 |
| mid | 44% | 0.66% | 0.58 | 0.34 |
| high | 0% | 0.00% | 0.39 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FIZ@2004-01-02 | FIZZ | 0.063% | 4.2% | 1231 |
| TROX@2012-06-18 | TROX | 0.061% | 4.1% | 1487 |
| ADPT@2014-06-25 | ADPT | 0.058% | 3.8% | 226 |
| SGMO@2004-01-02 | SGMO | 0.057% | 3.8% | 1674 |
| SNCR@2006-06-15 | SNCR | 0.057% | 3.8% | 1482 |
| ARVN@2018-09-27 | ARVN | -0.057% | -3.7% | 356 |
| IMGN@2004-01-02 | IMGN | 0.056% | 3.7% | 1310 |
| GNCMA@2004-01-02 | GLIBA | -0.056% | -3.7% | 958 |
| TTI@2004-01-02 | TTI | 0.053% | 3.5% | 1027 |
| YELL@2004-01-02 | YRCW | -0.048% | -3.1% | 1212 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00352 | 172.2% | 0.6055% | 4.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00146 | 230.9% | 0.3371% | 2.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00228 | 120.1% | 0.2742% | 1.8% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00286 | 95.1% | -0.2715% | -1.8% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00291 | 92.8% | -0.2696% | -1.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00218 | 112.4% | -0.2454% | -1.6% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00295 | -82.8% | -0.2439% | -1.6% | yes |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | 0.00325 | 74.6% | 0.2426% | 1.6% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00255 | 88.3% | 0.2256% | 1.5% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00266 | 84.2% | -0.2238% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.46 | 0.38 | 2.94 |

## Trials

Trials in this window, every evaluation counted: **60,272**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
