# r2_fc3_fund_breadth__small

The main score in the less liquid half (63-session dollar volume, previous session) only.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.65** |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.49 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.68 / 0.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -80% / 12% / 20% |
| rank IC (1 session ahead), mean | 0.0048 |
| IC information ratio, annualised | 2.20 |
| IC t-stat (Newey-West, 10 lags) | 6.57 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 9% |
| event IC (scored names only), mean / t-stat | 0.0079 / 6.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.08 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -0.76 |
| annual return, net of 5 bps | 0.74% |
| daily turnover | 5.5% |
| cost-model cost a year | 3.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.08% / 0.59% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.65 | 0.58 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.65 | 0.58 |
| residual Sharpe after momentum and reversal | 0.49 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.62 |
| rank IC x 100 | 0.48 | 0.55 |
| IC t-stat | 6.57 | 6.87 |
| P&L t-stat, gross, unsmoothed | 2.08 | 1.80 |
| Sharpe, gross, best-net half-life | 0.65 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.27 |
| best-net half-life | 0 | 0 |
| style R² | 0.43 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.65 | **0.49** | 0.36 | 0.04 | 0.41 |
| unsmoothed (h0) | 0.65 | 0.49 | 0.36 | 0.04 | 0.41 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.17 | 0.08 | -0.04 | 0.03 | 0.00 | 0.56 | -0.08 | 0.18 | 0.18 | -0.24 | -0.25 | -0.13 | -0.13 | 0.36 | 0.43 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.29 | 0.65 | 0.74% | 0.70% | 5.5% |
| 2 | 0.18 | 0.48 | 0.46% | 0.54% | 4.3% |
| 5 | 0.11 | 0.40 | 0.30% | 0.48% | 3.8% |
| 10 | 0.08 | 0.34 | 0.20% | 0.44% | 3.5% |
| 20 | 0.07 | 0.32 | 0.17% | 0.40% | 3.2% |
| 40 | 0.09 | 0.32 | 0.23% | 0.36% | 2.9% |
| 60 | 0.12 | 0.35 | 0.32% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.48 | 0.45 | 0.43 | 0.44 | 0.43 | 0.41 | 0.40 | 0.41 | 0.42 | 0.41 | 0.42 | 0.41 | 0.41 | 0.40 | 0.40 | 0.39 | 0.38 | 0.38 | 0.37 | 0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.58 | 1.64 | 1.17 | 1.64 | 1.17 | 1.64 | 1.17 |
| 2013 | 0.72 | 2.47 | 1.94 | 2.47 | 1.94 | 2.47 | 1.94 |
| 2014 | 0.38 | 0.73 | 0.16 | 0.73 | 0.16 | 0.73 | 0.16 |
| 2015 | 0.87 | 1.25 | 0.88 | 1.25 | 0.88 | 1.25 | 0.88 |
| 2016 | 0.27 | -1.35 | -1.71 | -1.35 | -1.71 | -1.35 | -1.71 |
| 2017 | 1.04 | 3.12 | 2.73 | 3.12 | 2.73 | 3.12 | 2.73 |
| 2018 | 0.15 | -0.56 | -1.03 | -0.56 | -1.03 | -0.56 | -1.03 |
| 2019 | -0.16 | -0.45 | -0.89 | -0.45 | -0.89 | -0.45 | -0.89 |
| 2020 | 0.29 | -0.50 | -0.72 | -0.50 | -0.72 | -0.50 | -0.72 |
| 2021 | 0.66 | 2.41 | 2.02 | 2.41 | 2.02 | 2.41 | 2.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.65

- Top 1% of name-days: -80% of the gross P&L (12% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.70% against 1.69%).
- Against the market: long side 1.08% a year (Sharpe 0.47), short side 0.59% (Sharpe 0.25; positive = its names lagged the market); long share 65%. Raw: long 8.97%, short -7.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 0.94% | 0.47 | 0.66 |
| mid | 44% | 0.75% | 0.61 | 0.34 |
| high | 0% | 0.00% | 0.45 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMGN@2004-01-02 | IMGN | 0.069% | 4.1% | 1310 |
| WTW@2004-01-02 | WW | 0.055% | 3.3% | 734 |
| TTI@2004-01-02 | TTI | 0.054% | 3.2% | 1027 |
| GTN@2004-01-02 | GTN | 0.054% | 3.2% | 2013 |
| ARVN@2018-09-27 | ARVN | -0.053% | -3.1% | 356 |
| LE@2014-04-07 | LE | 0.052% | 3.1% | 1700 |
| NLS@2004-01-02 | NLS | 0.049% | 2.9% | 1022 |
| GNCMA@2004-01-02 | GLIBA | -0.049% | -2.9% | 958 |
| ZGNX@2010-11-23 | ZGNX | 0.049% | 2.9% | 938 |
| SGMO@2004-01-02 | SGMO | 0.048% | 2.9% | 1674 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00357 | 172.2% | 0.6143% | 3.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00181 | 230.9% | 0.4174% | 2.5% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00323 | 88.3% | 0.2853% | 1.7% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | 0.00368 | 74.6% | 0.2748% | 1.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00201 | 124.5% | 0.2498% | 1.5% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00299 | -82.8% | -0.2479% | -1.5% | yes |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00261 | 95.1% | -0.2477% | -1.5% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00267 | 92.5% | 0.2469% | 1.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00197 | 120.1% | 0.2363% | 1.4% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00250 | 92.8% | -0.2317% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.59 | 0.63 | 1.84 |

## Trials

Trials in this window, every evaluation counted: **59,642**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
