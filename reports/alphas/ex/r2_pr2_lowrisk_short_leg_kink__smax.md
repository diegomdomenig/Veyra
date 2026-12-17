# r2_pr2_lowrisk_short_leg_kink__smax

Only the SMAX hinge (kink at 0.8).

Family PX-R, catalogue idea PR2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.99** |
| Sharpe, gross, unsmoothed | 0.78 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.89 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.99 / 0.83 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -5% / 13% / -8% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.52 |
| IC t-stat (Newey-West, 10 lags) | 1.62 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 1.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.08 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.92 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | 0.18 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | 0.43% |
| daily turnover | 8.9% |
| cost-model cost a year | 2.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.91% / 0.92% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.99 | 0.70 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.78 | 0.62 |
| residual Sharpe after momentum and reversal | 0.89 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.99 | 0.70 |
| rank IC x 100 | 0.18 | 0.19 |
| IC t-stat | 1.62 | 1.84 |
| P&L t-stat, gross, unsmoothed | 2.08 | 1.85 |
| Sharpe, gross, best-net half-life | 0.92 | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.17 |
| best-net half-life | 10 | 10 |
| style R² | 0.35 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.99 | **0.89** | -0.11 | 0.22 | 0.25 |
| unsmoothed (h0) | 0.78 | 0.43 | -0.04 | 0.37 | 0.42 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.23 | -0.02 | -0.08 | 0.02 | 0.20 | -0.32 | -0.30 | -0.03 | -0.35 | 0.13 | 0.22 | 0.14 | 0.05 | -0.03 | 0.35 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.76 | 0.78 | -1.64% | 3.06% | 24.3% |
| 2 | -0.06 | 0.94 | -0.12% | 1.81% | 14.3% |
| 5 | 0.16 | 0.99 | 0.32% | 1.37% | 10.9% |
| 10 | 0.22 | 0.92 | 0.43% | 1.12% | 8.9% |
| 20 | 0.14 | 0.71 | 0.30% | 0.90% | 7.1% |
| 40 | -0.03 | 0.41 | -0.07% | 0.73% | 5.8% |
| 60 | -0.12 | 0.26 | -0.29% | 0.66% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.14 | 0.18 | 0.23 | 0.23 | 0.18 | 0.17 | 0.16 | 0.19 | 0.16 | 0.10 | 0.10 | 0.08 | 0.11 | 0.03 | 0.00 | -0.01 | -0.03 | -0.03 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.67 | 1.74 | 0.57 | 2.06 | -0.66 | 1.64 | 0.73 |
| 2013 | 0.30 | -0.12 | -1.49 | -0.80 | -3.98 | 0.02 | -1.07 |
| 2014 | -0.14 | 1.34 | 0.02 | 0.45 | -2.27 | 1.15 | 0.12 |
| 2015 | 0.10 | -0.48 | -1.54 | -0.45 | -2.62 | -0.37 | -1.21 |
| 2016 | -0.69 | 2.46 | 1.39 | 1.42 | -0.76 | 2.15 | 1.29 |
| 2017 | 0.66 | 0.20 | -0.84 | -0.37 | -2.61 | 0.23 | -0.61 |
| 2018 | 0.32 | -0.60 | -1.61 | -0.09 | -2.31 | -0.60 | -1.40 |
| 2019 | 0.03 | 1.24 | 0.34 | 0.97 | -1.09 | 0.99 | 0.25 |
| 2020 | 0.99 | 2.35 | 1.92 | 2.28 | 1.56 | 2.29 | 1.89 |
| 2021 | -0.44 | 0.67 | -0.13 | 0.28 | -1.19 | 0.71 | 0.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.99

- Top 1% of name-days: -5% of the gross P&L (13% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 1.94% against 1.95%).
- Against the market: long side 0.83% a year (Sharpe 1.01), short side 1.14% (Sharpe 0.60; positive = its names lagged the market); long share 42%. Raw: long 8.66%, short -6.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.76% | 0.78 | 0.32 |
| mid | 38% | 0.74% | 0.81 | 0.33 |
| high | 23% | 0.45% | 0.35 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TDSC@2004-01-02 | DDD | -0.052% | -2.7% | 2434 |
| AVII@2004-01-02 | SRPT | 0.050% | 2.6% | 2328 |
| GME@2004-01-02 | GME | -0.049% | -2.5% | 2285 |
| OSTK@2004-01-02 | OSTK | -0.043% | -2.2% | 2181 |
| RUBI@2014-04-02 | MGNI | -0.035% | -1.8% | 773 |
| SRNE@2013-10-25 | SRNE | 0.032% | 1.6% | 839 |
| ASF@2004-01-02 | NSP | -0.030% | -1.6% | 2517 |
| ECYT@2011-02-04 |  | 0.029% | 1.5% | 939 |
| MRTX@2013-07-15 | MRTX | -0.029% | -1.5% | 1045 |
| QDEL@2004-01-02 | QDEL | -0.029% | -1.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00161 | 193.5% | -0.3116% | -1.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00136 | 134.8% | -0.1836% | -0.9% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00271 | 64.4% | -0.1747% | -0.9% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00246 | -62.9% | 0.1550% | 0.8% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | -0.00211 | 70.0% | -0.1481% | -0.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00048 | 295.4% | 0.1420% | 0.7% |  |
| 2017-03-20 | ESPR@2004-01-02 | ESPR | -0.00190 | 74.1% | -0.1407% | -0.7% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00165 | -84.5% | 0.1394% | 0.7% | yes |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | -0.00197 | -68.8% | 0.1358% | 0.7% |  |
| 2019-06-17 | ARRY@2004-01-02 | ARRY | -0.00236 | 56.9% | -0.1345% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.78

- Top 1% of name-days: -72% of the gross P&L (13% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 1.78% against 1.67%).
- Against the market: long side 0.65% a year (Sharpe 0.69), short side 1.04% (Sharpe 0.43; positive = its names lagged the market); long share 39%. Raw: long 8.49%, short -6.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.54% | 0.58 | 0.32 |
| mid | 50% | 0.83% | 0.82 | 0.33 |
| high | 18% | 0.29% | 0.24 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TDSC@2004-01-02 | DDD | -0.051% | -3.0% | 2434 |
| OSTK@2004-01-02 | OSTK | -0.041% | -2.5% | 2181 |
| GME@2004-01-02 | GME | -0.041% | -2.4% | 2285 |
| CARA@2014-01-31 | CARA | 0.037% | 2.2% | 1336 |
| THC@2004-01-02 | THC | 0.034% | 2.0% | 2472 |
| NVAX@2004-01-02 | NVAX | 0.032% | 1.9% | 985 |
| ANGI@2011-11-17 | ANGI | -0.031% | -1.8% | 1948 |
| PCR@2004-01-02 | TPC | 0.030% | 1.8% | 2517 |
| MED@2004-01-02 | MED | -0.030% | -1.8% | 2517 |
| ARRY@2004-01-02 |  | -0.030% | -1.8% | 1026 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00169 | 193.5% | -0.3263% | -2.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00113 | 230.9% | -0.2620% | -1.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00147 | 112.4% | -0.1648% | -1.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00117 | 134.8% | -0.1580% | -0.9% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00156 | 95.1% | -0.1479% | -0.9% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00170 | 85.3% | -0.1449% | -0.9% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00171 | -84.5% | 0.1445% | 0.9% | yes |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00222 | 64.4% | -0.1432% | -0.9% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00255 | 55.7% | -0.1422% | -0.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00157 | 87.7% | -0.1375% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.21 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **1,906**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
