# r2_fc1_growth_accel_sur__raw_small

Unscaled revenue acceleration in the less liquid half only (names outside at 0).

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.68** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.69 / 0.69 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.65 / 0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -34% / 12% / -12% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 1.23 |
| IC t-stat (Newey-West, 10 lags) | 3.42 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0033 / 3.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.14 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | 0.37% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.83% / 0.22% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.68 | 0.60 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.68 | 0.60 |
| residual Sharpe after momentum and reversal | 0.69 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.59 |
| rank IC x 100 | 0.20 | 0.24 |
| IC t-stat | 3.42 | 3.66 |
| P&L t-stat, gross, unsmoothed | 2.14 | 1.87 |
| Sharpe, gross, best-net half-life | 0.46 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.05 |
| best-net half-life | 60 | 40 |
| style R² | 0.23 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.68 | **0.69** | 0.08 | -0.04 | 0.04 |
| unsmoothed (h0) | 0.68 | 0.69 | 0.08 | -0.04 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.10 | 0.01 | -0.02 | 0.02 | -0.07 | 0.42 | 0.05 | 0.04 | 0.15 | -0.13 | -0.19 | -0.12 | -0.09 | 0.10 | 0.23 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.68 | -0.17% | 1.18% | 9.4% |
| 2 | -0.05 | 0.53 | -0.09% | 0.81% | 6.4% |
| 5 | -0.00 | 0.48 | -0.00% | 0.66% | 5.3% |
| 10 | 0.03 | 0.45 | 0.05% | 0.57% | 4.5% |
| 20 | 0.08 | 0.45 | 0.17% | 0.51% | 4.0% |
| 40 | 0.15 | 0.47 | 0.33% | 0.46% | 3.6% |
| 60 | 0.16 | 0.46 | 0.37% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.18 | 0.18 | 0.17 | 0.17 | 0.19 | 0.17 | 0.15 | 0.15 | 0.14 | 0.14 | 0.14 | 0.15 | 0.14 | 0.15 | 0.14 | 0.13 | 0.15 | 0.15 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 0.77 | -0.07 | 0.77 | -0.07 | 2.38 | 2.01 |
| 2013 | 0.31 | 0.70 | -0.19 | 0.70 | -0.19 | 1.10 | 0.69 |
| 2014 | -0.10 | 0.48 | -0.42 | 0.48 | -0.42 | 0.34 | -0.01 |
| 2015 | 0.49 | 1.46 | 0.69 | 1.46 | 0.69 | 0.67 | 0.38 |
| 2016 | 0.14 | 0.14 | -0.67 | 0.14 | -0.67 | -0.37 | -0.69 |
| 2017 | 0.11 | 0.86 | 0.05 | 0.86 | 0.05 | 0.38 | 0.05 |
| 2018 | 0.04 | -1.13 | -1.98 | -1.13 | -1.98 | -1.83 | -2.19 |
| 2019 | 0.17 | 1.78 | 0.97 | 1.78 | 0.97 | 0.01 | -0.30 |
| 2020 | 0.42 | 0.86 | 0.31 | 0.86 | 0.31 | 0.33 | 0.13 |
| 2021 | 0.41 | 0.85 | 0.01 | 0.85 | 0.01 | 1.95 | 1.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.68

- Top 1% of name-days: -34% of the gross P&L (12% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 1.12% against 1.27%).
- Against the market: long side 1.07% a year (Sharpe 0.49), short side 0.21% (Sharpe 0.10; positive = its names lagged the market); long share 84%. Raw: long 8.94%, short -7.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 92% | 1.16% | 0.73 | 0.67 |
| mid | 8% | 0.11% | 0.09 | 0.33 |
| high | -0% | -0.00% | -0.31 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CCXI@2012-02-08 | CCXI | -0.088% | -7.0% | 234 |
| INSY@2013-05-02 | INSY | -0.079% | -6.3% | 956 |
| ONCE@2015-01-30 | ONCE | -0.077% | -6.1% | 357 |
| MGNX@2013-10-10 | MGNX | 0.073% | 5.8% | 1474 |
| CWEI@2004-01-02 | CWEI | 0.066% | 5.2% | 1041 |
| ITMN@2004-01-02 | ITMN | 0.065% | 5.1% | 375 |
| KNDI@2008-03-18 | KNDI | 0.063% | 5.0% | 684 |
| ATRO@2004-01-02 | ATRO | -0.060% | -4.7% | 1748 |
| UNXLD@2010-12-10 | UNXL | -0.060% | -4.7% | 312 |
| AIR@2004-01-02 | AIR | -0.059% | -4.7% | 2280 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00297 | 230.9% | 0.6852% | 5.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00342 | 170.8% | 0.5845% | 4.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00390 | 120.1% | -0.4682% | -3.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00238 | 168.1% | -0.4003% | -3.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00254 | 151.2% | 0.3836% | 3.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00290 | 114.4% | 0.3314% | 2.6% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | 0.00843 | 38.4% | 0.3242% | 2.6% |  |
| 2016-11-02 | CEMP@2012-02-03 | CEMP | 0.00511 | -60.9% | -0.3112% | -2.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00233 | 130.0% | -0.3026% | -2.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00308 | 95.1% | -0.2924% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.28 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **12,350**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
