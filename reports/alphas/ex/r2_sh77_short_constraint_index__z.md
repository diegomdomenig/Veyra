# r2_sh77_short_constraint_index__z

SH77: a short-constraint index CI = mean of the available xz components (fd_42(0.05%) persistent fails; ln(fm_126 + 0.001%) fails level; 1(frun_42 >= 5) rebuilt threshold status; max(-M_21(a), 0) * 1(fd_42 > 0) shorting fell while fails present; a young-stock flag (< 252 sessions since the first bar); from 2018 ln(sir + 0.001)); raw = -CI; SEC fails files and FINRA short interest used from their known session; the catalogue's index, z transform (the most constrained weigh more).

Family SH, catalogue idea SH77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.63 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.60 / 0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -109% / 15% / -27% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.19 |
| IC t-stat (Newey-West, 10 lags) | 0.61 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.05 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.34 |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | 0.08 |
| annual return, net of 5 bps | 0.93% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.81% / 0.70% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.25 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.36 | 0.16 |
| residual Sharpe after momentum and reversal | 0.63 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.35 |
| rank IC x 100 | 0.06 | 0.54 |
| IC t-stat | 0.61 | 3.31 |
| P&L t-stat, gross, unsmoothed | 1.05 | 0.44 |
| Sharpe, gross, best-net half-life | 0.56 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.63 | 0.82 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.56 | **0.63** | -0.07 | -0.02 | 0.02 |
| unsmoothed (h0) | 0.36 | 0.36 | -0.06 | 0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | -0.02 | -0.42 | -0.04 | 0.19 | -0.68 | -0.12 | -0.04 | -0.03 | 0.15 | 0.12 | 0.18 | 0.31 | 0.14 | -0.22 | 0.63 | 0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.10 | 0.36 | -0.26% | 0.99% | 7.8% |
| 2 | 0.03 | 0.37 | 0.09% | 0.66% | 5.2% |
| 5 | 0.10 | 0.39 | 0.27% | 0.53% | 4.2% |
| 10 | 0.17 | 0.43 | 0.46% | 0.45% | 3.6% |
| 20 | 0.26 | 0.49 | 0.69% | 0.39% | 3.1% |
| 40 | 0.32 | 0.54 | 0.86% | 0.36% | 2.8% |
| 60 | 0.34 | 0.56 | 0.93% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.06 | 0.05 | 0.05 | 0.04 | 0.05 | 0.05 | 0.06 | 0.07 | 0.07 | 0.08 | 0.06 | 0.05 | 0.06 | 0.05 | 0.05 | 0.05 | 0.06 | 0.06 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 1.50 | 1.23 | 1.89 | 1.29 | 1.50 | 1.23 |
| 2013 | -0.19 | -0.28 | -0.57 | -0.47 | -1.15 | -0.28 | -0.57 |
| 2014 | -0.07 | 2.56 | 2.26 | 2.24 | 1.50 | 2.56 | 2.26 |
| 2015 | -0.23 | 2.05 | 1.75 | 1.42 | 0.74 | 2.05 | 1.75 |
| 2016 | 0.84 | 2.62 | 2.36 | 2.21 | 1.63 | 2.62 | 2.36 |
| 2017 | -0.04 | 0.16 | -0.12 | -0.09 | -0.66 | 0.16 | -0.12 |
| 2018 | -0.14 | -0.31 | -0.59 | 0.42 | -0.15 | -0.31 | -0.59 |
| 2019 | 0.20 | 0.93 | 0.63 | 1.28 | 0.69 | 0.93 | 0.63 |
| 2020 | -0.83 | -2.03 | -2.20 | -2.28 | -2.58 | -2.03 | -2.20 |
| 2021 | 0.76 | 1.17 | 1.03 | 0.53 | 0.25 | 1.17 | 1.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.56

- Top 1% of name-days: -109% of the gross P&L (15% of the absolute contributions); top 10 names: -27%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.61% against 1.53%).
- Against the market: long side 0.81% a year (Sharpe 0.67), short side 0.70% (Sharpe 0.32; positive = its names lagged the market); long share 54%. Raw: long 8.68%, short -7.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 206% | 3.16% | 0.94 | 0.37 |
| mid | -37% | -0.56% | -0.30 | 0.34 |
| high | -70% | -1.07% | -0.65 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.137% | -8.9% | 2517 |
| AVII@2004-01-02 | SRPT | -0.061% | -4.0% | 2328 |
| STRP@2013-08-01 |  | -0.058% | -3.8% | 565 |
| PRTA@2012-12-21 | PRTA | 0.056% | 3.7% | 1911 |
| X@2004-01-02 | X | -0.055% | -3.6% | 2517 |
| SZI@2004-05-12 | XPO | -0.054% | -3.5% | 2370 |
| Z@2011-07-20 | Z | -0.054% | -3.5% | 2391 |
| LCC@2005-09-27 | AAL | -0.052% | -3.4% | 2516 |
| TDOC@2015-07-01 | TDOC | -0.050% | -3.3% | 1342 |
| GPRO@2014-06-26 | GPRO | 0.050% | 3.2% | 1244 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00138 | 281.1% | 0.3865% | 2.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00187 | 171.6% | -0.3206% | -2.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00141 | 168.1% | -0.2367% | -1.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00166 | 140.1% | 0.2323% | 1.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00151 | 151.2% | -0.2276% | -1.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00109 | 199.7% | -0.2181% | -1.4% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00240 | 86.9% | -0.2088% | -1.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00133 | 130.0% | -0.1731% | -1.1% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00151 | 110.5% | -0.1674% | -1.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00140 | 112.4% | -0.1577% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.36

- Top 1% of name-days: -214% of the gross P&L (15% of the absolute contributions); top 10 names: -42%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 1.06% against 0.97%).
- Against the market: long side 0.60% a year (Sharpe 0.50), short side 0.33% (Sharpe 0.15; positive = its names lagged the market); long share 64%. Raw: long 8.47%, short -7.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 313% | 3.05% | 0.94 | 0.36 |
| mid | -88% | -0.86% | -0.51 | 0.34 |
| high | -125% | -1.22% | -0.69 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.118% | -12.1% | 2517 |
| AVII@2004-01-02 | SRPT | -0.074% | -7.7% | 2328 |
| STRP@2013-08-01 |  | -0.060% | -6.2% | 565 |
| SPWRA@2008-09-30 | SPWR | -0.058% | -5.9% | 2331 |
| W@2014-10-02 | W | -0.054% | -5.5% | 1574 |
| ITCI@2014-01-31 | ITCI | -0.046% | -4.8% | 1595 |
| ESPR@2013-06-26 | ESPR | 0.045% | 4.7% | 1762 |
| SEDG@2015-03-26 | SEDG | -0.043% | -4.4% | 1449 |
| X@2004-01-02 | X | -0.042% | -4.4% | 2517 |
| GPRO@2014-06-26 | GPRO | 0.041% | 4.2% | 1244 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00096 | 281.1% | 0.2692% | 2.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00146 | 171.6% | -0.2501% | -2.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00159 | 151.2% | -0.2404% | -2.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00142 | 168.1% | -0.2386% | -2.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00110 | 199.7% | -0.2192% | -2.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00085 | 230.9% | 0.1959% | 2.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00065 | 295.4% | 0.1906% | 2.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00182 | 97.6% | -0.1772% | -1.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00124 | 140.1% | 0.1738% | 1.8% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00211 | 82.2% | -0.1734% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.17 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **76,358**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
