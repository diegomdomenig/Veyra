# r2_pr2_lowrisk_short_leg_kink__smax_k90

Only the SMAX hinge, kink at 0.9.

Family PX-R, catalogue idea PR2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.00** |
| Sharpe, gross, unsmoothed | 0.90 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.88 / 0.59 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.03 / 1.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -24% / 17% / -6% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.12 |
| IC t-stat (Newey-West, 10 lags) | 0.39 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.46 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.93 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | -0.51 |
| annual return, net of 5 bps | 0.59% |
| daily turnover | 8.6% |
| cost-model cost a year | 2.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.76% / 1.19% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.00 | 0.78 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.90 | 0.76 |
| residual Sharpe after momentum and reversal | 0.88 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 1.03 | 0.82 |
| rank IC x 100 | 0.06 | 0.14 |
| IC t-stat | 0.39 | 1.09 |
| P&L t-stat, gross, unsmoothed | 2.46 | 2.29 |
| Sharpe, gross, best-net half-life | 0.93 | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.26 |
| best-net half-life | 10 | 10 |
| style R² | 0.36 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.00 | **0.88** | -0.11 | 0.22 | 0.21 |
| unsmoothed (h0) | 0.90 | 0.59 | -0.05 | 0.39 | 0.35 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.28 | 0.28 | 0.02 | -0.08 | 0.03 | 0.22 | -0.26 | -0.30 | 0.01 | -0.41 | 0.11 | 0.21 | 0.11 | 0.14 | -0.00 | 0.36 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.55 | 0.90 | -1.37% | 3.35% | 26.6% |
| 2 | 0.03 | 0.97 | 0.07% | 1.91% | 15.2% |
| 5 | 0.23 | 1.00 | 0.50% | 1.40% | 11.1% |
| 10 | 0.29 | 0.93 | 0.59% | 1.08% | 8.6% |
| 20 | 0.18 | 0.70 | 0.37% | 0.83% | 6.6% |
| 40 | -0.05 | 0.37 | -0.10% | 0.65% | 5.1% |
| 60 | -0.16 | 0.21 | -0.35% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | -0.12 | 0.04 | 0.10 | 0.12 | 0.05 | 0.06 | 0.01 | -0.00 | 0.04 | -0.03 | 0.06 | 0.05 | 0.05 | -0.06 | -0.08 | -0.08 | -0.09 | -0.09 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.41 | 1.45 | 0.47 | 1.46 | -0.81 | 1.36 | 0.58 |
| 2013 | 0.16 | 0.37 | -0.83 | -0.04 | -2.62 | 0.48 | -0.48 |
| 2014 | -0.14 | 1.54 | 0.31 | 1.03 | -1.34 | 1.18 | 0.22 |
| 2015 | 0.06 | -0.40 | -1.37 | -0.17 | -2.14 | -0.46 | -1.22 |
| 2016 | -0.94 | 1.98 | 1.05 | 0.91 | -1.02 | 1.79 | 1.03 |
| 2017 | 0.87 | 0.46 | -0.45 | 0.32 | -1.56 | 0.51 | -0.23 |
| 2018 | 0.63 | -0.41 | -1.33 | 0.21 | -1.80 | -0.52 | -1.25 |
| 2019 | -0.01 | 1.64 | 0.87 | 1.71 | -0.07 | 1.40 | 0.76 |
| 2020 | 0.60 | 2.10 | 1.67 | 2.17 | 1.44 | 2.13 | 1.74 |
| 2021 | -1.05 | 0.60 | -0.05 | 0.39 | -0.82 | 0.63 | 0.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.00

- Top 1% of name-days: -24% of the gross P&L (17% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 1.03 (return a year 2.19% against 2.15%).
- Against the market: long side 0.75% a year (Sharpe 0.69), short side 1.42% (Sharpe 0.60; positive = its names lagged the market); long share 35%. Raw: long 8.62%, short -6.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.88% | 0.81 | 0.33 |
| mid | 40% | 0.85% | 0.80 | 0.33 |
| high | 19% | 0.42% | 0.31 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.074% | -3.4% | 2285 |
| TDSC@2004-01-02 | DDD | -0.056% | -2.6% | 2434 |
| ZONA@2004-01-02 | RPRX | 0.052% | 2.4% | 674 |
| AVII@2004-01-02 | SRPT | 0.050% | 2.3% | 2282 |
| ARRY@2004-01-02 |  | -0.049% | -2.3% | 983 |
| ZGNX@2010-11-23 | ZGNX | -0.046% | -2.1% | 1528 |
| OSTK@2004-01-02 | OSTK | -0.043% | -2.0% | 2181 |
| QDEL@2004-01-02 | QDEL | -0.042% | -1.9% | 2517 |
| SRNE@2013-10-25 | SRNE | 0.041% | 1.9% | 839 |
| ECYT@2011-02-04 |  | 0.038% | 1.8% | 939 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00287 | 172.2% | -0.4940% | -2.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00230 | 193.5% | -0.4453% | -2.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00198 | 134.8% | -0.2672% | -1.2% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00388 | 64.4% | -0.2500% | -1.2% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | -0.00332 | 70.0% | -0.2324% | -1.1% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00365 | -62.9% | 0.2294% | 1.1% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00261 | 84.4% | -0.2201% | -1.0% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | -0.00310 | -68.8% | 0.2132% | 1.0% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00285 | 74.1% | -0.2113% | -1.0% |  |
| 2019-06-17 | ARRY@2004-01-02 | ARRY | -0.00365 | 56.9% | -0.2078% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.90

- Top 1% of name-days: -53% of the gross P&L (19% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 2.46% against 2.23%).
- Against the market: long side 0.52% a year (Sharpe 0.39), short side 1.73% (Sharpe 0.56; positive = its names lagged the market); long share 23%. Raw: long 8.38%, short -6.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.57% | 0.49 | 0.33 |
| mid | 53% | 1.18% | 0.95 | 0.33 |
| high | 21% | 0.48% | 0.34 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.090% | -4.0% | 2285 |
| TDSC@2004-01-02 | DDD | -0.069% | -3.1% | 2434 |
| ZGNX@2010-11-23 | ZGNX | -0.063% | -2.8% | 1528 |
| OSTK@2004-01-02 | OSTK | -0.061% | -2.7% | 2181 |
| ARRY@2004-01-02 |  | -0.056% | -2.5% | 983 |
| LL@2007-11-09 | LL | 0.047% | 2.1% | 2075 |
| ITCI@2014-01-31 | ITCI | -0.044% | -2.0% | 1549 |
| Z@2011-07-20 | Z | 0.044% | 2.0% | 2345 |
| CARA@2014-01-31 | CARA | 0.042% | 1.9% | 1336 |
| EPZM@2013-05-31 | EPZM | -0.042% | -1.9% | 1738 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00290 | 193.5% | -0.5619% | -2.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00295 | 172.2% | -0.5074% | -2.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00263 | 112.4% | -0.2954% | -1.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00219 | 134.8% | -0.2947% | -1.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00277 | 95.2% | -0.2641% | -1.2% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00308 | 85.3% | -0.2624% | -1.2% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00232 | 106.0% | -0.2457% | -1.1% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00246 | 95.1% | -0.2339% | -1.1% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00277 | -84.5% | 0.2338% | 1.1% | yes |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00241 | -89.9% | 0.2168% | 1.0% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | 0.09 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **8,738**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
