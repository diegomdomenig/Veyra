# r2_pr2_lowrisk_short_leg_kink__smax

Only the SMAX hinge (kink at 0.8).

Family PX-R, catalogue idea PR2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.98** |
| Sharpe, gross, unsmoothed | 0.75 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.85 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.99 / 0.83 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -10% / 13% / -12% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.55 |
| IC t-stat (Newey-West, 10 lags) | 1.70 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 1.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.99 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.92 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | 0.18 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | 0.43% |
| daily turnover | 8.9% |
| cost-model cost a year | 2.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / 0.95% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.98 | 0.69 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.75 | 0.60 |
| residual Sharpe after momentum and reversal | 0.85 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.99 | 0.71 |
| rank IC x 100 | 0.19 | 0.20 |
| IC t-stat | 1.70 | 1.99 |
| P&L t-stat, gross, unsmoothed | 1.99 | 1.77 |
| Sharpe, gross, best-net half-life | 0.92 | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.16 |
| best-net half-life | 10 | 10 |
| style R² | 0.36 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.98 | **0.85** | -0.11 | 0.22 | 0.25 |
| unsmoothed (h0) | 0.75 | 0.37 | -0.04 | 0.37 | 0.42 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.22 | -0.03 | -0.07 | 0.02 | 0.22 | -0.31 | -0.31 | -0.01 | -0.36 | 0.13 | 0.22 | 0.15 | 0.15 | -0.02 | 0.36 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.78 | 0.75 | -1.68% | 3.06% | 24.3% |
| 2 | -0.07 | 0.92 | -0.15% | 1.81% | 14.3% |
| 5 | 0.16 | 0.98 | 0.31% | 1.37% | 10.9% |
| 10 | 0.22 | 0.92 | 0.43% | 1.12% | 8.9% |
| 20 | 0.14 | 0.71 | 0.29% | 0.90% | 7.1% |
| 40 | -0.04 | 0.40 | -0.09% | 0.73% | 5.8% |
| 60 | -0.15 | 0.23 | -0.35% | 0.66% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.14 | 0.19 | 0.23 | 0.21 | 0.16 | 0.15 | 0.15 | 0.19 | 0.16 | 0.10 | 0.10 | 0.08 | 0.11 | 0.03 | -0.01 | -0.02 | -0.03 | -0.03 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.68 | 1.62 | 0.47 | 1.63 | -1.04 | 1.63 | 0.73 |
| 2013 | 0.24 | -0.04 | -1.39 | -0.78 | -3.87 | 0.12 | -0.96 |
| 2014 | -0.07 | 1.26 | -0.08 | 0.27 | -2.45 | 1.04 | 0.01 |
| 2015 | 0.18 | -0.32 | -1.39 | -0.19 | -2.39 | -0.27 | -1.11 |
| 2016 | -0.65 | 2.41 | 1.36 | 1.50 | -0.66 | 2.09 | 1.24 |
| 2017 | 0.64 | -0.10 | -1.11 | -0.65 | -2.81 | -0.03 | -0.84 |
| 2018 | 0.33 | -0.58 | -1.60 | -0.11 | -2.32 | -0.59 | -1.39 |
| 2019 | 0.11 | 1.41 | 0.49 | 1.24 | -0.86 | 1.10 | 0.35 |
| 2020 | 0.97 | 2.30 | 1.88 | 2.26 | 1.55 | 2.26 | 1.87 |
| 2021 | -0.53 | 0.70 | -0.08 | 0.17 | -1.31 | 0.78 | 0.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.98

- Top 1% of name-days: -10% of the gross P&L (13% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 1.96% against 1.93%).
- Against the market: long side 0.81% a year (Sharpe 0.99), short side 1.14% (Sharpe 0.60; positive = its names lagged the market); long share 42%. Raw: long 8.67%, short -6.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.78% | 0.81 | 0.33 |
| mid | 35% | 0.67% | 0.73 | 0.33 |
| high | 25% | 0.48% | 0.38 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TDSC@2004-01-02 | DDD | -0.051% | -2.6% | 2434 |
| GME@2004-01-02 | GME | -0.050% | -2.6% | 2285 |
| OSTK@2004-01-02 | OSTK | -0.042% | -2.2% | 2181 |
| AVII@2004-01-02 | SRPT | 0.039% | 2.0% | 2282 |
| RUBI@2014-04-02 | MGNI | -0.036% | -1.9% | 898 |
| ARRY@2004-01-02 |  | -0.032% | -1.7% | 983 |
| SRNE@2013-10-25 | SRNE | 0.032% | 1.7% | 839 |
| ZGNX@2010-11-23 | ZGNX | -0.030% | -1.5% | 1528 |
| ASF@2004-01-02 | NSP | -0.030% | -1.5% | 2517 |
| MRTX@2013-07-15 | MRTX | -0.029% | -1.5% | 1066 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00179 | 172.2% | -0.3075% | -1.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00159 | 193.5% | -0.3070% | -1.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00137 | 134.8% | -0.1846% | -1.0% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00261 | 64.4% | -0.1679% | -0.9% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00243 | -62.9% | 0.1526% | 0.8% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | -0.00209 | 70.0% | -0.1462% | -0.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00049 | 295.4% | 0.1449% | 0.8% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00190 | 74.1% | -0.1407% | -0.7% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00160 | -84.5% | 0.1351% | 0.7% | yes |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | -0.00196 | -68.8% | 0.1346% | 0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.75

- Top 1% of name-days: -77% of the gross P&L (13% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 1.78% against 1.62%).
- Against the market: long side 0.60% a year (Sharpe 0.64), short side 1.05% (Sharpe 0.43; positive = its names lagged the market); long share 36%. Raw: long 8.46%, short -6.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.52% | 0.55 | 0.33 |
| mid | 49% | 0.80% | 0.79 | 0.33 |
| high | 19% | 0.30% | 0.25 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TDSC@2004-01-02 | DDD | -0.049% | -3.0% | 2434 |
| ZGNX@2010-11-23 | ZGNX | -0.044% | -2.7% | 1528 |
| GME@2004-01-02 | GME | -0.041% | -2.6% | 2285 |
| OSTK@2004-01-02 | OSTK | -0.041% | -2.5% | 2181 |
| CARA@2014-01-31 | CARA | 0.036% | 2.2% | 1336 |
| THC@2004-01-02 | THC | 0.034% | 2.1% | 2472 |
| ARRY@2004-01-02 |  | -0.032% | -2.0% | 983 |
| MED@2004-01-02 | MED | -0.031% | -1.9% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.031% | 1.9% | 985 |
| PCR@2004-01-02 | TPC | 0.031% | 1.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00166 | 193.5% | -0.3213% | -2.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00186 | 172.2% | -0.3198% | -2.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00114 | 230.9% | -0.2640% | -1.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00147 | 112.4% | -0.1653% | -1.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00117 | 134.8% | -0.1582% | -1.0% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00152 | 95.1% | -0.1449% | -0.9% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00168 | 85.3% | -0.1436% | -0.9% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00165 | -84.5% | 0.1395% | 0.9% | yes |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00250 | 55.7% | -0.1394% | -0.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00159 | 87.7% | -0.1391% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.21 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **8,556**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
