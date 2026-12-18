# r2_ow38_cost_basis_overhang__ma_ctrl

Control for OW38: z of 1 - the 756-session mean total-return index / its value at t-1 (price-only 3-year cost basis).

Family OW, catalogue idea OW38; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.28** |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.12 / -0.56 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.31 / -0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -198% / 17% / 26% |
| rank IC (1 session ahead), mean | 0.0072 |
| IC information ratio, annualised | 1.10 |
| IC t-stat (Newey-West, 10 lags) | 3.55 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0072 / 3.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.18 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.17 |
| Sharpe, net, traded one session later | 0.18 |
| Sharpe, net of the cost model ($100M) | 0.01 |
| annual return, net of 5 bps | 0.84% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.81% / 0.60% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.28 | 0.02 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.06 | -0.20 |
| residual Sharpe after momentum and reversal | -0.12 | -0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.06 |
| rank IC x 100 | 0.72 | 0.91 |
| IC t-stat | 3.55 | 3.30 |
| P&L t-stat, gross, unsmoothed | -0.18 | -0.61 |
| Sharpe, gross, best-net half-life | 0.28 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | -0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.92 | 0.87 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.28 | **-0.12** | 0.99 | -0.01 | 0.82 |
| unsmoothed (h0) | -0.06 | -0.56 | 1.10 | -0.35 | 0.86 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.18 | 0.16 | 0.03 | -0.02 | -0.01 | 0.88 | -0.00 | 0.60 | 0.11 | -0.38 | -0.43 | -0.27 | -0.37 | 0.33 | 0.92 | -0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.26 | -0.06 | -1.44% | 0.86% | 6.8% |
| 2 | -0.11 | 0.02 | -0.61% | 0.49% | 3.9% |
| 5 | -0.03 | 0.09 | -0.18% | 0.40% | 3.2% |
| 10 | 0.03 | 0.14 | 0.15% | 0.36% | 2.9% |
| 20 | 0.09 | 0.20 | 0.46% | 0.34% | 2.7% |
| 40 | 0.14 | 0.25 | 0.69% | 0.33% | 2.6% |
| 60 | 0.17 | 0.28 | 0.84% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.72 | 0.73 | 0.74 | 0.77 | 0.78 | 0.79 | 0.81 | 0.81 | 0.80 | 0.79 | 0.79 | 0.81 | 0.82 | 0.83 | 0.82 | 0.83 | 0.84 | 0.85 | 0.86 | 0.87 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.41 | 0.31 | 0.15 | -0.39 | -0.66 | 0.31 | 0.15 |
| 2013 | 0.55 | 0.37 | 0.20 | 0.62 | 0.34 | 0.37 | 0.20 |
| 2014 | 0.37 | 0.55 | 0.38 | 0.83 | 0.53 | 0.55 | 0.38 |
| 2015 | 1.87 | 1.52 | 1.42 | 1.23 | 1.06 | 1.52 | 1.42 |
| 2016 | -0.22 | -1.60 | -1.72 | -1.57 | -1.80 | -1.60 | -1.72 |
| 2017 | 0.91 | 1.02 | 0.87 | 0.58 | 0.33 | 1.02 | 0.87 |
| 2018 | 1.00 | 0.38 | 0.25 | 0.29 | 0.04 | 0.38 | 0.25 |
| 2019 | 0.46 | 0.02 | -0.09 | -0.22 | -0.42 | 0.02 | -0.09 |
| 2020 | 1.02 | 0.42 | 0.33 | -0.83 | -0.96 | 0.42 | 0.33 |
| 2021 | 0.79 | 0.21 | 0.10 | -0.08 | -0.29 | 0.21 | 0.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.28

- Top 1% of name-days: -198% of the gross P&L (17% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 1.50% against 1.41%).
- Against the market: long side 0.81% a year (Sharpe 0.30), short side 0.60% (Sharpe 0.19; positive = its names lagged the market); long share 57%. Raw: long 8.67%, short -7.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -11% | -0.15% | -0.08 | 0.36 |
| mid | 78% | 1.11% | 0.50 | 0.34 |
| high | 32% | 0.45% | 0.22 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SDRL@2010-04-15 | SDRL | 0.070% | 5.0% | 1080 |
| STRP@2013-08-01 |  | 0.068% | 4.8% | 565 |
| IMMU@2004-01-02 |  | 0.066% | 4.7% | 926 |
| ITMN@2004-01-02 |  | -0.065% | -4.6% | 691 |
| TREE@2008-08-21 | TREE | 0.060% | 4.2% | 1742 |
| MGNX@2013-10-10 | MGNX | -0.059% | -4.2% | 1567 |
| ENPH@2012-03-30 | ENPH | 0.058% | 4.1% | 989 |
| AEGR@2010-10-22 | AEGR | 0.057% | 4.0% | 817 |
| FLGT@2016-09-29 | FLGT | 0.054% | 3.8% | 442 |
| PCYC@2004-01-02 |  | 0.054% | 3.8% | 857 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00283 | 170.8% | -0.4833% | -3.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00171 | 230.9% | -0.3938% | -2.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00265 | 140.1% | 0.3715% | 2.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00156 | 199.7% | 0.3107% | 2.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00194 | 145.0% | 0.2809% | 2.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00209 | 130.0% | -0.2721% | -1.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00174 | 151.2% | 0.2634% | 1.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00130 | 193.5% | -0.2521% | -1.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00223 | 112.4% | -0.2508% | -1.8% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00261 | 87.7% | -0.2286% | -1.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.06

- Top 1% of name-days: 1395% of the gross P&L (17% of the absolute contributions); top 10 names: -34%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.21% against -0.34%).
- Against the market: long side 0.19% a year (Sharpe 0.08), short side -0.54% (Sharpe -0.14; positive = its names lagged the market); long share -57%. Raw: long 8.08%, short -8.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 188% | -0.63% | -0.31 | 0.36 |
| mid | -106% | 0.36% | 0.15 | 0.34 |
| high | 18% | -0.06% | -0.03 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SDRL@2010-04-15 | SDRL | 0.075% | -22.4% | 1080 |
| MGNX@2013-10-10 | MGNX | -0.068% | 20.3% | 1567 |
| IMMU@2004-01-02 |  | 0.063% | -18.8% | 921 |
| GLNG@2004-01-02 | GLNG | -0.062% | 18.4% | 2517 |
| STRP@2013-08-01 |  | 0.060% | -17.9% | 565 |
| TGI@2004-01-02 | TGI | -0.060% | 17.8% | 2517 |
| PCR@2004-01-02 | TPC | -0.057% | 16.9% | 2517 |
| PCYC@2004-01-02 |  | 0.055% | -16.5% | 854 |
| TREE@2008-08-21 | TREE | 0.055% | -16.3% | 1742 |
| AEGR@2010-10-22 | AEGR | 0.054% | -16.0% | 817 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00249 | 170.8% | -0.4257% | 12.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00267 | 130.0% | -0.3466% | 10.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00234 | 140.1% | 0.3275% | -9.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00188 | 171.6% | -0.3226% | 9.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00153 | 199.7% | 0.3049% | -9.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00125 | 230.9% | -0.2890% | 8.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00219 | 130.4% | -0.2856% | 8.5% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00306 | 83.0% | -0.2537% | 7.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00173 | 145.0% | 0.2512% | -7.5% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00247 | 92.8% | -0.2293% | 6.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.69 | 0.74 | 0.94 |

## Trials

Trials in this window, every evaluation counted: **36,164**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
