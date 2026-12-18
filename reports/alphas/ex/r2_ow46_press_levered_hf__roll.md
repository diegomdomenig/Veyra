# r2_ow46_press_levered_hf__roll

Holder pressure from levered hedge funds: 13F holders' leave-one-out book returns weighted by Own x the percentile of LEV = ADV RAUM / 13F value, ORTH on own and industry returns; ROLL clock: from each filer's own 13F known date.

Family OW, catalogue idea OW46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.09** |
| Sharpe, gross, unsmoothed | 1.09 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.30 / 1.30 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.18 / 1.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 45% / 16% / 12% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 1.04 |
| IC t-stat (Newey-West, 10 lags) | 3.01 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0023 / 3.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.20 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.56 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | 0.20% |
| daily turnover | 6.0% |
| cost-model cost a year | 2.47% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.86% / 0.35% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.09 | 0.97 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.09 | 0.97 |
| residual Sharpe after momentum and reversal | 1.30 | 1.38 |
| Sharpe, gross, returns clipped at ±30% | 1.18 | 1.03 |
| rank IC x 100 | 0.23 | 0.30 |
| IC t-stat | 3.01 | 3.21 |
| P&L t-stat, gross, unsmoothed | 3.20 | 3.03 |
| Sharpe, gross, best-net half-life | 0.54 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | -0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.09 | **1.30** | -0.00 | -0.13 | 0.05 |
| unsmoothed (h0) | 1.09 | 1.30 | -0.00 | -0.13 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.11 | 0.08 | 0.04 | -0.04 | 0.02 | 0.35 | 0.09 | 0.18 | 0.08 | -0.19 | -0.20 | -0.22 | -0.21 | 0.14 | 0.18 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.56 | 1.09 | -3.46% | 5.63% | 44.7% |
| 2 | -0.65 | 0.75 | -1.40% | 2.77% | 22.0% |
| 5 | -0.46 | 0.58 | -0.99% | 1.98% | 15.7% |
| 10 | -0.31 | 0.51 | -0.67% | 1.50% | 11.9% |
| 20 | -0.12 | 0.52 | -0.26% | 1.13% | 9.0% |
| 40 | 0.02 | 0.53 | 0.05% | 0.86% | 6.9% |
| 60 | 0.09 | 0.54 | 0.20% | 0.76% | 6.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.13 | 0.11 | 0.11 | 0.08 | 0.07 | 0.04 | 0.02 | 0.06 | 0.07 | 0.16 | 0.14 | 0.13 | 0.15 | 0.06 | 0.06 | 0.05 | 0.07 | 0.03 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | 2.18 | -2.09 | 2.18 | -2.09 | 0.01 | -0.73 |
| 2013 | -0.20 | -1.67 | -6.94 | -1.67 | -6.94 | -0.89 | -1.67 |
| 2014 | 0.32 | 2.06 | -1.08 | 2.06 | -1.08 | 1.99 | 1.41 |
| 2015 | 0.78 | 2.11 | -0.25 | 2.11 | -0.25 | 1.18 | 0.82 |
| 2016 | 0.22 | 1.50 | -0.60 | 1.50 | -0.60 | -0.00 | -0.52 |
| 2017 | -0.05 | 0.78 | -2.25 | 0.78 | -2.25 | 0.12 | -0.43 |
| 2018 | 0.34 | 0.68 | -2.42 | 0.68 | -2.42 | 1.02 | 0.53 |
| 2019 | 0.64 | 1.65 | -1.02 | 1.65 | -1.02 | -0.48 | -1.02 |
| 2020 | 0.27 | 0.23 | -1.70 | 0.23 | -1.70 | 1.18 | 0.89 |
| 2021 | -0.03 | 1.14 | -1.16 | 1.14 | -1.16 | 0.28 | -0.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.09

- Top 1% of name-days: 45% of the gross P&L (16% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 1.18 (return a year 2.50% against 2.42%).
- Against the market: long side 1.51% a year (Sharpe 0.94), short side 0.91% (Sharpe 0.49; positive = its names lagged the market); long share 62%. Raw: long 9.40%, short -6.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.84% | 0.65 | 0.37 |
| mid | 34% | 0.81% | 0.65 | 0.33 |
| high | 32% | 0.77% | 0.81 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.076% | -3.1% | 1946 |
| ZGNX@2010-11-23 | ZGNX | 0.074% | 3.1% | 1569 |
| AXSM@2015-11-19 | AXSM | 0.057% | 2.4% | 690 |
| AXK@2004-01-02 | AXDX | 0.050% | 2.1% | 1297 |
| XON@2013-08-08 |  | 0.050% | 2.1% | 1338 |
| NVRO@2014-11-06 | NVRO | 0.049% | 2.0% | 1547 |
| TRGP@2010-12-07 | TRGP | 0.047% | 1.9% | 2517 |
| PRTA@2012-12-21 | PRTA | -0.043% | -1.8% | 1906 |
| OCGN@2019-09-30 | OCGN | 0.042% | 1.7% | 208 |
| EGHT@2004-01-02 | EGHT | 0.041% | 1.7% | 2302 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00182 | 295.4% | -0.5370% | -2.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00231 | 172.2% | 0.3974% | 1.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00251 | 151.2% | 0.3792% | 1.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00215 | 120.1% | -0.2580% | -1.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00215 | 114.4% | -0.2453% | -1.0% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00226 | 106.0% | 0.2396% | 1.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00209 | 112.2% | -0.2340% | -1.0% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00218 | 103.9% | 0.2268% | 0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00182 | 121.7% | -0.2210% | -0.9% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00247 | 85.3% | -0.2106% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.27 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **40,840**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
