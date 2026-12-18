# r2_fc3_fund_breadth__small

The main score in the less liquid half (63-session dollar volume, previous session) only.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.47 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.67 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -81% / 12% / 20% |
| rank IC (1 session ahead), mean | 0.0047 |
| IC information ratio, annualised | 2.18 |
| IC t-stat (Newey-West, 10 lags) | 6.51 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 9% |
| event IC (scored names only), mean / t-stat | 0.0079 / 6.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.04 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.78 |
| annual return, net of 5 bps | 0.70% |
| daily turnover | 5.5% |
| cost-model cost a year | 3.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.06% / 0.57% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.57 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.64 | 0.57 |
| residual Sharpe after momentum and reversal | 0.47 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.67 | 0.61 |
| rank IC x 100 | 0.47 | 0.54 |
| IC t-stat | 6.51 | 6.79 |
| P&L t-stat, gross, unsmoothed | 2.04 | 1.78 |
| Sharpe, gross, best-net half-life | 0.64 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.26 |
| best-net half-life | 0 | 0 |
| style R² | 0.43 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.64 | **0.47** | 0.36 | 0.03 | 0.40 |
| unsmoothed (h0) | 0.64 | 0.47 | 0.36 | 0.03 | 0.40 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.17 | 0.08 | -0.03 | 0.03 | -0.00 | 0.55 | -0.08 | 0.18 | 0.18 | -0.24 | -0.25 | -0.13 | -0.13 | 0.36 | 0.43 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.27 | 0.64 | 0.70% | 0.70% | 5.5% |
| 2 | 0.16 | 0.47 | 0.42% | 0.54% | 4.3% |
| 5 | 0.10 | 0.38 | 0.26% | 0.48% | 3.8% |
| 10 | 0.06 | 0.33 | 0.16% | 0.44% | 3.5% |
| 20 | 0.05 | 0.30 | 0.12% | 0.40% | 3.2% |
| 40 | 0.07 | 0.30 | 0.18% | 0.36% | 2.9% |
| 60 | 0.10 | 0.33 | 0.27% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.47 | 0.44 | 0.43 | 0.42 | 0.42 | 0.40 | 0.40 | 0.40 | 0.41 | 0.41 | 0.41 | 0.40 | 0.41 | 0.39 | 0.39 | 0.38 | 0.37 | 0.37 | 0.37 | 0.35 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.55 | 1.59 | 1.11 | 1.59 | 1.11 | 1.59 | 1.11 |
| 2013 | 0.69 | 2.43 | 1.90 | 2.43 | 1.90 | 2.43 | 1.90 |
| 2014 | 0.37 | 0.77 | 0.20 | 0.77 | 0.20 | 0.77 | 0.20 |
| 2015 | 0.88 | 1.22 | 0.85 | 1.22 | 0.85 | 1.22 | 0.85 |
| 2016 | 0.27 | -1.38 | -1.73 | -1.38 | -1.73 | -1.38 | -1.73 |
| 2017 | 1.03 | 3.10 | 2.71 | 3.10 | 2.71 | 3.10 | 2.71 |
| 2018 | 0.18 | -0.55 | -1.01 | -0.55 | -1.01 | -0.55 | -1.01 |
| 2019 | -0.15 | -0.42 | -0.87 | -0.42 | -0.87 | -0.42 | -0.87 |
| 2020 | 0.27 | -0.52 | -0.75 | -0.52 | -0.75 | -0.52 | -0.75 |
| 2021 | 0.67 | 2.38 | 1.99 | 2.38 | 1.99 | 2.38 | 1.99 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.64

- Top 1% of name-days: -81% of the gross P&L (12% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 1.66% against 1.65%).
- Against the market: long side 1.06% a year (Sharpe 0.46), short side 0.57% (Sharpe 0.25; positive = its names lagged the market); long share 65%. Raw: long 8.94%, short -7.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 0.92% | 0.46 | 0.66 |
| mid | 44% | 0.73% | 0.59 | 0.34 |
| high | 0% | 0.00% | 0.45 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMGN@2004-01-02 | IMGN | 0.070% | 4.2% | 1310 |
| WTW@2004-01-02 | WW | 0.055% | 3.4% | 734 |
| TTI@2004-01-02 | TTI | 0.054% | 3.3% | 1027 |
| GTN@2004-01-02 | GTN | 0.054% | 3.3% | 2013 |
| ARVN@2018-09-27 | ARVN | -0.053% | -3.2% | 356 |
| NLS@2004-01-02 | NLS | 0.050% | 3.0% | 1022 |
| GNCMA@2004-01-02 | GLIBA | -0.049% | -3.0% | 958 |
| ZGNX@2010-11-23 | ZGNX | 0.049% | 3.0% | 938 |
| LE@2014-04-07 | LE | 0.048% | 2.9% | 1695 |
| SGMO@2004-01-02 | SGMO | 0.048% | 2.9% | 1674 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00354 | 172.2% | 0.6104% | 3.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00185 | 230.9% | 0.4272% | 2.6% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00323 | 88.3% | 0.2854% | 1.7% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | 0.00368 | 74.6% | 0.2748% | 1.7% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00272 | 92.5% | 0.2518% | 1.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00263 | 95.1% | -0.2497% | -1.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00200 | 124.5% | 0.2490% | 1.5% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00298 | -82.8% | -0.2466% | -1.5% | yes |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00197 | 120.1% | 0.2364% | 1.4% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00250 | 92.8% | -0.2316% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.58 | 0.62 | 1.84 |

## Trials

Trials in this window, every evaluation counted: **20,456**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
