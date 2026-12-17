# r2_pr2_lowrisk_short_leg_kink__smax_k90

Only the SMAX hinge, kink at 0.9.

Family PX-R, catalogue idea PR2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.03** |
| Sharpe, gross, unsmoothed | 0.93 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.93 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.03 / 1.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -20% / 17% / -1% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.12 |
| IC t-stat (Newey-West, 10 lags) | 0.39 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.59 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.95 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.26 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | 0.63% |
| daily turnover | 8.6% |
| cost-model cost a year | 2.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.78% / 1.19% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.03 | 0.81 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.93 | 0.79 |
| residual Sharpe after momentum and reversal | 0.93 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 1.03 | 0.83 |
| rank IC x 100 | 0.06 | 0.18 |
| IC t-stat | 0.39 | 1.38 |
| P&L t-stat, gross, unsmoothed | 2.59 | 2.42 |
| Sharpe, gross, best-net half-life | 0.95 | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.28 |
| best-net half-life | 10 | 10 |
| style R² | 0.35 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.03 | **0.93** | -0.11 | 0.22 | 0.21 |
| unsmoothed (h0) | 0.93 | 0.65 | -0.05 | 0.38 | 0.35 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.29 | 0.03 | -0.09 | 0.03 | 0.20 | -0.27 | -0.29 | -0.01 | -0.40 | 0.11 | 0.20 | 0.11 | 0.06 | -0.02 | 0.35 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.53 | 0.93 | -1.31% | 3.36% | 26.6% |
| 2 | 0.06 | 1.00 | 0.13% | 1.91% | 15.2% |
| 5 | 0.26 | 1.03 | 0.55% | 1.40% | 11.1% |
| 10 | 0.30 | 0.95 | 0.63% | 1.09% | 8.6% |
| 20 | 0.19 | 0.72 | 0.40% | 0.83% | 6.6% |
| 40 | -0.03 | 0.39 | -0.07% | 0.65% | 5.1% |
| 60 | -0.13 | 0.24 | -0.30% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | -0.15 | 0.02 | 0.10 | 0.13 | 0.06 | 0.08 | 0.02 | 0.02 | 0.05 | -0.03 | 0.07 | 0.06 | 0.05 | -0.03 | -0.08 | -0.09 | -0.10 | -0.07 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | 1.65 | 0.65 | 1.90 | -0.35 | 1.46 | 0.67 |
| 2013 | 0.29 | 0.20 | -1.00 | -0.15 | -2.77 | 0.30 | -0.67 |
| 2014 | -0.19 | 1.60 | 0.39 | 1.08 | -1.25 | 1.28 | 0.33 |
| 2015 | 0.01 | -0.47 | -1.43 | -0.29 | -2.23 | -0.46 | -1.22 |
| 2016 | -0.97 | 1.94 | 1.01 | 0.75 | -1.18 | 1.81 | 1.05 |
| 2017 | 0.95 | 0.91 | -0.05 | 0.93 | -1.03 | 0.88 | 0.10 |
| 2018 | 0.54 | -0.41 | -1.32 | 0.32 | -1.67 | -0.53 | -1.26 |
| 2019 | -0.01 | 1.56 | 0.79 | 1.42 | -0.31 | 1.36 | 0.73 |
| 2020 | 0.60 | 2.19 | 1.76 | 2.12 | 1.39 | 2.19 | 1.80 |
| 2021 | -1.02 | 0.48 | -0.19 | 0.43 | -0.79 | 0.47 | -0.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.03

- Top 1% of name-days: -20% of the gross P&L (17% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.03 (return a year 2.20% against 2.20%).
- Against the market: long side 0.76% a year (Sharpe 0.69), short side 1.46% (Sharpe 0.61; positive = its names lagged the market); long share 34%. Raw: long 8.59%, short -6.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.92% | 0.85 | 0.32 |
| mid | 41% | 0.91% | 0.85 | 0.33 |
| high | 17% | 0.37% | 0.27 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.073% | -3.3% | 2285 |
| AVII@2004-01-02 | SRPT | 0.066% | 3.0% | 2328 |
| TDSC@2004-01-02 | DDD | -0.057% | -2.6% | 2434 |
| ZONA@2004-01-02 | RPRX | 0.052% | 2.4% | 628 |
| ARRY@2004-01-02 |  | -0.045% | -2.0% | 1026 |
| OSTK@2004-01-02 | OSTK | -0.043% | -2.0% | 2181 |
| QDEL@2004-01-02 | QDEL | -0.042% | -1.9% | 2517 |
| SRNE@2013-10-25 | SRNE | 0.042% | 1.9% | 839 |
| ECYT@2011-02-04 |  | 0.039% | 1.8% | 939 |
| NVAX@2004-01-02 | NVAX | 0.039% | 1.8% | 985 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00234 | 193.5% | -0.4528% | -2.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00198 | 134.8% | -0.2674% | -1.2% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00407 | 64.4% | -0.2621% | -1.2% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00372 | -62.9% | 0.2341% | 1.1% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | -0.00333 | 70.0% | -0.2333% | -1.1% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00259 | 84.4% | -0.2188% | -1.0% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | -0.00314 | -68.8% | 0.2162% | 1.0% |  |
| 2017-03-20 | ESPR@2004-01-02 | ESPR | -0.00286 | 74.1% | -0.2123% | -1.0% |  |
| 2019-06-17 | ARRY@2004-01-02 | ARRY | -0.00367 | 56.9% | -0.2088% | -0.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00182 | 103.9% | -0.1890% | -0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.93

- Top 1% of name-days: -44% of the gross P&L (19% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 2.48% against 2.29%).
- Against the market: long side 0.55% a year (Sharpe 0.41), short side 1.75% (Sharpe 0.57; positive = its names lagged the market); long share 24%. Raw: long 8.39%, short -6.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.69% | 0.59 | 0.32 |
| mid | 52% | 1.20% | 0.96 | 0.33 |
| high | 18% | 0.41% | 0.29 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.087% | -3.8% | 2285 |
| TDSC@2004-01-02 | DDD | -0.069% | -3.0% | 2434 |
| OSTK@2004-01-02 | OSTK | -0.061% | -2.6% | 2181 |
| ARRY@2004-01-02 |  | -0.053% | -2.3% | 1026 |
| CYTK@2004-04-29 | CYTK | 0.051% | 2.2% | 1275 |
| LL@2007-11-09 | LL | 0.048% | 2.1% | 2075 |
| Z@2011-07-20 | Z | 0.045% | 2.0% | 2345 |
| EPZM@2013-05-31 | EPZM | -0.044% | -1.9% | 1759 |
| ITCI@2014-01-31 | ITCI | -0.043% | -1.9% | 1549 |
| MED@2004-01-02 | MED | -0.041% | -1.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00295 | 193.5% | -0.5703% | -2.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00271 | 112.4% | -0.3041% | -1.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00220 | 134.8% | -0.2966% | -1.3% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00313 | 85.3% | -0.2670% | -1.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00280 | 95.2% | -0.2670% | -1.2% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00233 | 106.0% | -0.2473% | -1.1% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00287 | -84.5% | 0.2423% | 1.1% | yes |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00250 | 95.1% | -0.2372% | -1.0% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00341 | 64.4% | -0.2197% | -1.0% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | -0.00316 | -68.8% | 0.2175% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | 0.11 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **2,214**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
