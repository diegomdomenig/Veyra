# r2_ps56_rev_gate_ac_lag__1530_z3

Z_3 to 15:30 times clip(mean(rho_1, rho_2, rho_3))/0.3.

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.83** |
| Sharpe, gross, unsmoothed | 0.83 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.89 / 0.89 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.84 / 0.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 2% / 11% / 12% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 1.37 |
| IC t-stat (Newey-West, 10 lags) | 3.89 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 3.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.46 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.63 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.56 |
| Sharpe, net, traded one session later | -0.69 |
| Sharpe, net of the cost model ($100M) | -2.17 |
| annual return, net of 5 bps | -1.02% |
| daily turnover | 11.6% |
| cost-model cost a year | 4.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.46% / 0.24% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.83 | 0.60 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.83 | 0.60 |
| residual Sharpe after momentum and reversal | 0.89 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 0.84 | 0.63 |
| rank IC x 100 | 0.25 | 0.28 |
| IC t-stat | 3.89 | 3.72 |
| P&L t-stat, gross, unsmoothed | 2.46 | 1.96 |
| Sharpe, gross, best-net half-life | 0.42 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.63 | -0.73 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.83 | **0.89** | -0.02 | -0.02 | 0.01 |
| unsmoothed (h0) | 0.83 | 0.89 | -0.02 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | 0.02 | -0.06 | 0.01 | 0.03 | -0.01 | -0.40 | 0.01 | -0.13 | -0.10 | 0.15 | 0.12 | 0.07 | 0.05 | -0.09 | 0.18 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.56 | 0.83 | -8.32% | 9.32% | 73.9% |
| 2 | -3.64 | 0.49 | -5.50% | 6.00% | 47.6% |
| 5 | -2.66 | 0.39 | -3.95% | 4.29% | 34.0% |
| 10 | -1.87 | 0.47 | -2.75% | 3.19% | 25.3% |
| 20 | -1.20 | 0.54 | -1.78% | 2.33% | 18.5% |
| 40 | -0.77 | 0.49 | -1.20% | 1.72% | 13.7% |
| 60 | -0.63 | 0.42 | -1.02% | 1.46% | 11.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.06 | 0.04 | -0.10 | -0.12 | -0.11 | 0.02 | -0.05 | -0.09 | -0.03 | 0.07 | 0.07 | 0.05 | -0.02 | -0.01 | -0.11 | 0.02 | 0.02 | 0.05 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.51 | 3.06 | -7.43 | 3.06 | -7.43 | 1.39 | 0.29 |
| 2013 | 0.25 | 1.05 | -10.99 | 1.05 | -10.99 | 1.24 | -0.45 |
| 2014 | 0.47 | 1.25 | -8.72 | 1.25 | -8.72 | 0.06 | -0.95 |
| 2015 | -0.07 | -0.84 | -10.53 | -0.84 | -10.53 | -0.35 | -1.51 |
| 2016 | -0.11 | -0.10 | -8.34 | -0.10 | -8.34 | 1.21 | -0.18 |
| 2017 | 0.02 | -1.33 | -11.82 | -1.33 | -11.82 | -0.39 | -1.78 |
| 2018 | 0.37 | 3.15 | -6.93 | 3.15 | -6.93 | 0.71 | -0.58 |
| 2019 | 0.23 | 0.75 | -9.01 | 0.75 | -9.01 | 0.43 | -0.64 |
| 2020 | 0.74 | 1.53 | -1.24 | 1.53 | -1.24 | 0.75 | 0.07 |
| 2021 | 0.06 | 0.42 | -5.52 | 0.42 | -5.52 | -0.36 | -1.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.83

- Top 1% of name-days: 2% of the gross P&L (11% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 1.18% against 1.24%).
- Against the market: long side 0.35% a year (Sharpe 0.42), short side 0.89% (Sharpe 1.08; positive = its names lagged the market); long share 28%. Raw: long 8.23%, short -6.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 80% | 1.00% | 1.24 | 0.33 |
| mid | 3% | 0.03% | 0.04 | 0.33 |
| high | 17% | 0.21% | 0.30 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.051% | 4.1% | 2285 |
| CWEI@2004-01-02 |  | 0.033% | 2.6% | 1336 |
| LE@2014-04-07 | LE | 0.031% | 2.5% | 1701 |
| TSRA@2004-01-02 | XPER | 0.027% | 2.2% | 2517 |
| HOLI@2008-08-01 | HOLI | 0.027% | 2.2% | 2390 |
| PETD@2004-01-02 | PDCE | 0.027% | 2.2% | 2517 |
| PTLA@2013-05-22 |  | -0.027% | -2.1% | 1425 |
| VSTO@2015-02-10 | VSTO | 0.026% | 2.1% | 1491 |
| CLVS@2011-11-16 | CLVS | -0.026% | -2.1% | 1913 |
| CZR@2012-02-08 |  | -0.025% | -2.0% | 1818 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00141 | 134.8% | 0.1900% | 1.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00066 | 281.1% | 0.1861% | 1.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00100 | 145.0% | 0.1450% | 1.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00148 | 92.7% | 0.1376% | 1.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00103 | 130.4% | 0.1350% | 1.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00107 | 119.6% | -0.1280% | -1.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00098 | 130.0% | -0.1275% | -1.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00088 | 121.7% | 0.1069% | 0.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00033 | 295.4% | 0.0974% | 0.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00086 | 112.2% | 0.0961% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 0.12 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **66,663**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
